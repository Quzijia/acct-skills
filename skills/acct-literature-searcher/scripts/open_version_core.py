"""Resolver behind open_version.py: normalization, provider parsers, grouping.

Each provider response is parsed inside its own error boundary and each
child record inside another, so one malformed record or provider cannot stop
the rest. Records are grouped into works by shared identifiers, explicit
identifier links, or an equal normalized title with at least one matching
author surname. Anything weaker stays a separate, unconfirmed lead.

A work's identity does not depend on which of its versions was asked for:
`work_id` and `canonical_title` come from the published DOI when one is
linked (see canonical_id), and `ids` lists every identifier found. Two saved
identifier sets are compared with same_work().

The resolver reports where copies are listed. It does not download or read
a paper, and it never produces a reading verdict or an idea score.
"""
import difflib
import html
import os
import re
import sys
import unicodedata
import urllib.parse
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import open_version_net as net  # noqa: E402

SCHEMA = "acct.paper-access/1"
MAX_FOLLOW = 3            # identifiers followed per kind (SSRN, arXiv)
SIMILAR = 0.85            # title similarity for an unconfirmed lead
OA_FIELDS = ("id,doi,title,display_name,publication_year,publication_date,ids,type,"
             "authorships,open_access,locations,abstract_inverted_index")
VERSION_RELATIONS = frozenset([
    "has-preprint", "is-preprint-of", "has-version", "is-version-of", "is-identical-to",
    "has-manuscript", "is-manuscript-of", "is-same-as",
])
PROVIDER_RANK = {"crossref": 0, "openalex": 1, "openaire": 2, "datacite": 3, "arxiv": 4}
# DOI registrants that issue working papers, preprints or repository deposits,
# never the published article: SSRN, NBER, arXiv, OSF servers, Research
# Square, bioRxiv/medRxiv, Preprints.org, Zenodo.
PREPRINT_DOI_PREFIXES = ("10.2139/", "10.3386/", "10.48550/", "10.31219/", "10.31234/", "10.31235/",
                         "10.21203/", "10.1101/", "10.20944/", "10.5281/")
PREPRINT_WORDS = ("preprint", "posted content", "working paper", "submittedversion")


class InvalidEnvelope(ValueError):
    pass


class NotMatching(ValueError):
    """A well-formed record that does not answer the query (not malformed)."""


# ---------------------------------------------------------------- type guards

def _d(x):
    return x if isinstance(x, dict) else {}


def _l(x):
    return x if isinstance(x, list) else []


def _s(x):
    if isinstance(x, str):
        return x.strip() or None
    if isinstance(x, (int, float)) and not isinstance(x, bool):
        return str(x)
    return None


def _first(x):
    """First non-empty string of a string or a list of strings."""
    if isinstance(x, list):
        for v in x:
            s = _s(v)
            if s:
                return s
        return None
    return _s(x)


# ---------------------------------------------------------------- text

TAG = re.compile(r"</?[A-Za-z][^<>]*>")


def decode_entities(s):
    """HTML entities decoded up to twice, so '&amp;nbsp;' becomes a space."""
    for _ in range(2):
        d = html.unescape(s)
        if d == s:
            break
        s = d
    return s


def clean_text(s):
    """Display form: entities decoded, markup removed, whitespace collapsed."""
    s = _s(s)
    if not s:
        return None
    s = TAG.sub(" ", decode_entities(s))
    s = " ".join(unicodedata.normalize("NFKC", s).split())
    return s or None


def norm_title(s):
    """Comparison form: NFKC, casefold, letters/digits/marks of any script."""
    s = clean_text(s)
    if not s:
        return ""
    s = s.casefold()
    s = "".join(ch if unicodedata.category(ch)[0] in "LNM" else " " for ch in s)
    return " ".join(s.split())


def titles_match(a, b):
    na, nb = norm_title(a), norm_title(b)
    return bool(na) and bool(nb) and na == nb


def title_similarity(na, nb):
    if not na or not nb:
        return 0.0
    return difflib.SequenceMatcher(None, na, nb).ratio()


def surname_key(name):
    name = _s(name)
    if not name:
        return None
    if "," in name:
        name = name.split(",")[0]
    n = norm_title(name)
    return n.split()[-1] if n else None


# ---------------------------------------------------------------- identifiers

DOI_SHAPE = re.compile(r"^10\.\d{4,9}/\S+$")
ARXIV_ID = re.compile(r"^(\d{4}\.\d{4,5}|[a-z][a-z.-]*/\d{7})(v\d+)?$", re.I)


def clean_doi(raw):
    """DOI without wrappers (https://doi.org/, doi:), or None if not DOI-shaped."""
    s = _s(raw)
    if not s:
        return None
    s = re.sub(r"^(?:https?://)?(?:dx\.)?doi\.org/", "", s, flags=re.I)
    s = re.sub(r"^doi:\s*", "", s, flags=re.I)
    s = urllib.parse.unquote(s).strip().rstrip(".,;")
    return s if DOI_SHAPE.match(s) else None


def arxiv_split(s):
    m = ARXIV_ID.match(_s(s) or "")
    return (m.group(1).lower(), m.group(2)) if m else (None, None)


def canonical_doi_id(doi):
    k = doi.lower()
    if k.startswith("10.48550/arxiv."):
        base, _ = arxiv_split(k[len("10.48550/arxiv."):])
        if base:
            return "arxiv:" + base
    return "doi:" + k


def ssrn_number(vid):
    m = re.match(r"^doi:10\.2139/ssrn\.(\d+)$", vid or "")
    return m.group(1) if m else None


def ssrn_landing(n):
    return "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=%s" % n


def id_from_url(url):
    """Identifier carried by a DOI, arXiv or SSRN URL, else None."""
    url = _s(url)
    if not url:
        return None
    try:
        p = urllib.parse.urlsplit(url)
    except ValueError:
        return None
    host = (p.hostname or "").lower()
    if host == "doi.org" or host.endswith(".doi.org"):
        doi = clean_doi(p.path.lstrip("/"))
        return canonical_doi_id(doi) if doi else None
    if host == "arxiv.org" or host.endswith(".arxiv.org"):
        m = re.search(r"/(?:abs|pdf)/(.+?)(?:\.pdf)?$", p.path)
        base = arxiv_split(m.group(1))[0] if m else None
        return "arxiv:" + base if base else None
    if host == "ssrn.com" or host.endswith(".ssrn.com"):
        m = re.search(r"abstract(?:_id)?=(\d+)", p.query + "&" + p.path)
        return "doi:10.2139/ssrn." + m.group(1) if m else None
    return None


def version_key_from_url(url):
    """Version key: like id_from_url, but an arXiv URL keeps its revision
    (arxiv:2512.19705v2). A revision-less arXiv URL keeps the bare id, which
    as a version key means 'revision unspecified' and never merges with a
    specific revision."""
    vid = id_from_url(url)
    if vid and vid.startswith("arxiv:"):
        m = re.search(r"/(?:abs|pdf)/(.+?)(?:\.pdf)?$", urllib.parse.urlsplit(url).path)
        base, ver = arxiv_split(m.group(1)) if m else (None, None)
        if base and ver:
            return "arxiv:%s%s" % (base, ver.lower())
    return vid


def work_key(vid):
    """Work-level identifier of a version key: arxiv:XvN -> arxiv:X; others unchanged."""
    if vid and vid.startswith("arxiv:"):
        return re.sub(r"v\d+$", "", vid)
    return vid


def arxiv_kind(vid):
    return "arXiv preprint" if re.search(r"v\d+$", vid) else "arXiv preprint (revision unspecified)"


def is_published_doi(i, hints=()):
    """True for a DOI that is not an SSRN, arXiv, working-paper or preprint DOI.

    hints: kind or version labels the indexes gave for this identifier
    (for example Crossref 'posted content'); any preprint word rules it out.
    """
    if not i or not i.startswith("doi:") or i[4:].startswith(PREPRINT_DOI_PREFIXES):
        return False
    for h in hints or ():
        if h and any(w in h.lower() for w in PREPRINT_WORDS):
            return False
    return True


def canonical_id(ids, hints=None):
    """Work-level id of an identifier set, whatever version the lookup began from:
    the published DOI when one is present (the lowest-sorting of several),
    else the lowest-sorting identifier. hints maps an identifier to labels."""
    ids = sorted(set(i for i in ids if i))
    hints = hints or {}
    pub = [i for i in ids if is_published_doi(i, hints.get(i, ()))]
    return pub[0] if pub else (ids[0] if ids else None)


def normalize_id(x):
    """One identifier in the form used in `ids`: doi:10.x/y (lower case),
    arxiv:<id> without revision, openalex:W..., or the stripped lower-case
    text for anything else. Accepts bare DOIs, DOI/arXiv/SSRN/OpenAlex URLs,
    'ssrn:<number>' and bare arXiv ids. None when empty."""
    s = _s(x)
    if not s:
        return None
    low = s.lower()
    if low.startswith("openalex:") or re.match(r"^(?:https?://)?openalex\.org/", low):
        tail = s.rstrip("/").replace(":", "/").split("/")[-1]
        return "openalex:" + tail.upper() if tail else None
    if re.match(r"^w\d+$", low):
        return "openalex:" + s.upper()
    if low.startswith("arxiv:"):
        base = arxiv_split(s[6:].strip())[0]
        return "arxiv:" + base if base else low
    m = re.match(r"^ssrn[:\s]\s*(\d+)$", low)
    if m:
        return "doi:10.2139/ssrn." + m.group(1)
    doi = clean_doi(s)
    if doi:
        return canonical_doi_id(doi)
    if "://" in s:
        i = id_from_url(s)
        if i:
            return i
    base = arxiv_split(s)[0]
    if base:
        return "arxiv:" + base
    return low


def same_work(ids_a, ids_b):
    """True when two identifier sets share at least one normalized identifier.

    Pure; no request. Each argument is an iterable of identifiers (or one
    string). An intersection is the identifier test for 'the same work':
    confirm it with the authors before merging two ledger rows. Disjoint
    sets prove nothing either way; a title match alone is only a candidate.
    """
    def norm(ids):
        if isinstance(ids, str):
            ids = [ids]
        return set(n for n in (normalize_id(i) for i in (ids or ())) if n)
    return bool(norm(ids_a) & norm(ids_b))


def id_from_pid(scheme, value):
    scheme = (_s(scheme) or "").lower()
    if scheme == "doi":
        doi = clean_doi(value)
        return canonical_doi_id(doi) if doi else None
    if scheme == "arxiv":
        base = arxiv_split(value)[0]
        return "arxiv:" + base if base else None
    return None


def https(url):
    url = _s(url)
    if url and url.startswith("http://") and ("arxiv.org" in url[:30]):
        return "https://" + url[7:]
    return url


# ---------------------------------------------------------------- records

def cr_date(obj):
    """Crossref date-parts as YYYY[-MM[-DD]], or None."""
    parts = _l(_d(obj).get("date-parts"))
    first = _l(parts[0]) if parts else []
    vals = []
    for v in first[:3]:
        if isinstance(v, str) and v.isdigit():
            v = int(v)
        if not isinstance(v, int) or isinstance(v, bool):
            break
        vals.append(v)
    if not vals or not 1000 <= vals[0] <= 2999:
        return None
    return "-".join(["%04d" % vals[0]] + ["%02d" % v for v in vals[1:]])


def iso_date(s):
    s = _s(s)
    m = re.match(r"^(\d{4}(?:-\d{2}(?:-\d{2})?)?)", s or "")
    return m.group(1) if m else None


def make_version(vid, provider, kind=None, title=None, authors=None, landing=None, pdf=None,
                 access="unknown", label=None, license=None, source=None, dates=None,
                 abstract=None, basis=None):
    return {
        "version_id": vid,
        "kind": kind,
        "title": title,
        "authors": list(authors or [])[:12],
        "landing_url": landing,
        "pdf_url": pdf,
        "other_urls": [],
        "access": access,
        "access_by_provider": {provider: access},
        "access_verified": False,
        "version_label": label,
        "license": license,
        "source": source,
        "providers": [provider],
        "dates": {provider: dates} if dates else {},
        "match_basis": [],
        "_basis": list(basis or []),
        "_abstracts": {provider: abstract} if abstract else {},
    }


class Record(object):
    """One work record as one provider returned it."""

    def __init__(self, provider, title, authors, surnames, ids, links=(), versions=(), year=None):
        self.provider = provider
        self.title = title
        self.ntitle = norm_title(title)
        self.authors = authors
        self.surnames = set(x for x in surnames if x)
        self.ids = set(ids)
        self.links = set(links) - self.ids
        self.versions = list(versions)
        self.year = year
        self.basis = []
        # provider -> (text, scope) for an abstract the provider does not tie to one version
        self.work_abstracts = {}


def crossref_record(it):
    it = _d(it)
    doi = clean_doi(it.get("DOI"))
    if not doi:
        raise ValueError("Crossref item without a DOI")
    cid = canonical_doi_id(doi)
    title = clean_text(_first(it.get("title")))
    authors, surnames = [], []
    for a in _l(it.get("author")):
        a = _d(a)
        fam, giv, nm = _s(a.get("family")), _s(a.get("given")), _s(a.get("name"))
        disp = clean_text(" ".join(x for x in (giv, fam) if x) or nm)
        if disp:
            authors.append(disp)
            surnames.append(surname_key(fam or nm))
    links = set()
    for key, vals in _d(it.get("relation")).items():
        if key not in VERSION_RELATIONS:
            continue
        for v in _l(vals):
            v = _d(v)
            i = id_from_pid(v.get("id-type"), v.get("id"))
            if i:
                links.add(i)
    n = ssrn_number(cid)
    typ = _s(it.get("type"))
    if n:
        kind, landing = "SSRN working paper", ssrn_landing(n)
    else:
        kind = {"journal-article": "journal article", "posted-content": "posted content",
                "proceedings-article": "conference paper"}.get(typ, typ)
        landing = "https://doi.org/" + doi
    dates = {
        "issued": cr_date(it.get("published")) or cr_date(it.get("issued")),
        "posted": cr_date(it.get("posted")),
        "record_created": cr_date(it.get("created")),  # deposit date, never a posting date
    }
    lic = _s(_d(_l(it.get("license"))[0] if _l(it.get("license")) else {}).get("URL"))
    source = clean_text(_first(it.get("container-title"))) or ("SSRN" if n else None)
    v = make_version(cid, "crossref", kind, title, authors, landing, None, "unknown", None, lic,
                     source, dates, clean_text(it.get("abstract")))
    year = (dates["issued"] or dates["posted"] or "")[:4] or None
    return Record("crossref", title, authors, surnames, [cid], links, [v], year)


def parse_crossref_work(data):
    data = _d(data)
    msg = data.get("message")
    if not isinstance(msg, dict) or data.get("status") not in (None, "ok"):
        raise InvalidEnvelope("Crossref envelope without a work message")
    return [crossref_record(msg)], 0


def parse_crossref_list(data):
    msg = _d(data).get("message")
    items = _d(msg).get("items")
    if not isinstance(items, list):
        raise InvalidEnvelope("Crossref envelope without an items list")
    recs, rejected = [], 0
    for it in items:
        try:
            if not isinstance(it, dict):
                raise ValueError("item is not an object")
            recs.append(crossref_record(it))
        except Exception:
            rejected += 1
    return recs, rejected


def inverted_to_text(inv):
    if not isinstance(inv, dict):
        return None
    pairs = []
    for w, ps in inv.items():
        for p in _l(ps):
            if isinstance(p, int) and not isinstance(p, bool):
                pairs.append((p, str(w)))
    pairs.sort(key=lambda x: x[0])
    return " ".join(w for _, w in pairs) or None


def openalex_record(w):
    if not isinstance(w, dict):
        raise ValueError("OpenAlex work is not an object")
    oid = _s(w.get("id"))
    doi = clean_doi(w.get("doi")) or clean_doi(_d(w.get("ids")).get("doi"))
    title = clean_text(_s(w.get("title")) or _s(w.get("display_name")))
    if not oid and not doi:
        raise ValueError("OpenAlex work without id or DOI")
    authors, surnames = [], []
    for au in _l(w.get("authorships")):
        au = _d(au)
        nm = clean_text(_s(_d(au.get("author")).get("display_name")) or _s(au.get("raw_author_name")))
        if nm:
            authors.append(nm)
            surnames.append(surname_key(nm))
    ids = set()
    if oid:
        ids.add("openalex:" + oid.rstrip("/").split("/")[-1])
    cid = canonical_doi_id(doi) if doi else None
    if cid:
        ids.add(cid)
    year = _s(w.get("publication_year"))
    pub = iso_date(w.get("publication_date"))
    abstract = inverted_to_text(w.get("abstract_inverted_index"))
    versions, links = [], set()
    for loc in _l(w.get("locations")):
        if not isinstance(loc, dict):
            continue
        landing, pdf = _s(loc.get("landing_page_url")), _s(loc.get("pdf_url"))
        if not (landing or pdf):
            continue
        vid = version_key_from_url(landing) or version_key_from_url(pdf) or "url:" + (landing or pdf)
        parts = [(vid, landing, pdf)]
        kl, kp = version_key_from_url(landing), version_key_from_url(pdf)
        if vid.startswith("arxiv:") and kl and kp and kl != kp:
            # landing and PDF name different arXiv revisions: two versions, not one
            parts = [(kl, landing, None), (kp, None, pdf)]
        is_oa = loc.get("is_oa")
        access = "open" if is_oa is True else "closed" if is_oa is False else "unknown"
        for vid, land, pd in parts:
            n = ssrn_number(vid)
            if n:
                kind = "SSRN working paper"
            elif vid.startswith("arxiv:"):
                kind = arxiv_kind(vid)
            elif vid == cid:
                kind = "work DOI location"
            else:
                kind = "repository or other location"
            own = vid == cid
            v = make_version(vid, "openalex", kind, title if own else None, authors if own else None,
                             https(land), https(pd), access, _s(loc.get("version")),
                             _s(loc.get("license")), clean_text(_d(loc.get("source")).get("display_name")),
                             {"publication_date": pub} if own else None,
                             None, ["location listed in the OpenAlex record"])
            versions.append(v)
            if not vid.startswith("url:"):
                links.add(work_key(vid))
    if cid and cid not in [v["version_id"] for v in versions]:
        versions.insert(0, make_version(cid, "openalex", "work DOI location", title, authors,
                                        "https://doi.org/" + doi, None, "unknown", None, None, None,
                                        {"publication_date": pub}, None))
    rec = Record("openalex", title, authors, surnames, ids, links, versions, year)
    if abstract:  # OpenAlex does not say which location the abstract describes
        rec.work_abstracts["openalex"] = (abstract, "work level, version not identified")
    return rec


def parse_openalex_work(data):
    if not isinstance(data, dict):
        raise InvalidEnvelope("expected one OpenAlex work object, got %s" % type(data).__name__)
    if "error" in data and "id" not in data:
        raise InvalidEnvelope("OpenAlex error object")
    return [openalex_record(data)], 0


def parse_openalex_list(data):
    results = _d(data).get("results")
    if not isinstance(results, list):
        raise InvalidEnvelope("OpenAlex envelope without a results list")
    recs, rejected = [], 0
    for w in results:
        try:
            recs.append(openalex_record(w))
        except Exception:
            rejected += 1
    return recs, rejected


def openaire_record(r, target_cid):
    r = _d(r)
    pid_ids = set(id_from_pid(_d(p).get("scheme"), _d(p).get("value")) for p in _l(r.get("pids")))
    inst_ids, versions = set(), []
    title = clean_text(_s(r.get("mainTitle")) or _first(r.get("titles")))
    authors, surnames = [], []
    for a in _l(r.get("authors")):
        a = _d(a)
        nm = clean_text(_s(a.get("fullName")) or " ".join(
            x for x in (_s(a.get("name")), _s(a.get("surname"))) if x))
        if nm:
            authors.append(nm)
            surnames.append(surname_key(_s(a.get("surname")) or nm))
    for inst in _l(r.get("instances")):
        inst = _d(inst)
        ipids = [id_from_pid(_d(p).get("scheme"), _d(p).get("value"))
                 for p in _l(inst.get("pids")) + _l(inst.get("alternateIdentifiers"))]
        ipids = [i for i in ipids if i]
        inst_ids.update(ipids)
        right = _d(inst.get("accessRight"))
        label = (_s(right.get("label")) or _s(right.get("code")) or "").upper()
        access = {"OPEN": "open", "OPEN ACCESS": "open", "CLOSED": "closed", "RESTRICTED": "restricted",
                  "EMBARGO": "embargo"}.get(label, "unknown")
        host = clean_text(_d(inst.get("hostedBy")).get("value"))
        for u in _l(inst.get("urls")):
            u = _s(u)
            if not u:
                continue
            vid = version_key_from_url(u) or (ipids[0] if len(ipids) == 1 else None) or "url:" + u
            is_pdf = u.lower().split("?")[0].endswith(".pdf")
            n = ssrn_number(vid)
            kind = ("SSRN working paper" if n else arxiv_kind(vid) if vid.startswith("arxiv:")
                    else _s(inst.get("type")))
            versions.append(make_version(
                vid, "openaire", kind, None, None, None if is_pdf else https(u), https(u) if is_pdf else None,
                access, None, None, host, {"publication_date": iso_date(inst.get("publicationDate"))},
                None, ["instance listed in the OpenAIRE record"]))
            if not vid.startswith("url:"):
                inst_ids.add(work_key(vid))
    if target_cid not in pid_ids and target_cid not in inst_ids:
        raise NotMatching("OpenAIRE product without a DOI pid equal to the query")
    oid = _s(r.get("id"))
    ids = {target_cid} | ({"openaire:" + oid} if oid else set())
    year = (iso_date(r.get("publicationDate")) or "")[:4] or None
    rec = Record("openaire", title, authors, surnames, ids, (pid_ids | inst_ids) - {None}, versions, year)
    desc = clean_text(_first(r.get("descriptions")))
    if desc:  # descriptions belong to the research product, not to any one instance
        rec.work_abstracts["openaire"] = (desc, "product level, version not identified")
    return rec


def parse_openaire(data, target_cid):
    results = _d(data).get("results")
    if not isinstance(results, list):
        raise InvalidEnvelope("OpenAIRE envelope without a results list")
    recs, rejected, unmatched = [], 0, 0
    for r in results:
        try:
            if not isinstance(r, dict):
                raise ValueError("result is not an object")
            recs.append(openaire_record(r, target_cid))
        except NotMatching:
            unmatched += 1
        except Exception:
            rejected += 1
    return recs, rejected, unmatched


def parse_datacite(data):
    d = _d(_d(data).get("data"))
    at = d.get("attributes")
    if not isinstance(at, dict):
        raise InvalidEnvelope("DataCite envelope without attributes")
    doi = clean_doi(at.get("doi") or d.get("id"))
    if not doi:
        raise InvalidEnvelope("DataCite record without a DOI")
    cid = canonical_doi_id(doi)
    title = clean_text(_s(_d(_first_dict(at.get("titles"))).get("title")))
    authors, surnames = [], []
    for c in _l(at.get("creators")):
        c = _d(c)
        nm = clean_text(_s(c.get("name")))
        if nm:
            authors.append(nm)
            surnames.append(surname_key(_s(c.get("familyName")) or nm))
    links = set()
    for rel in _l(at.get("relatedIdentifiers")):
        rel = _d(rel)
        i = id_from_pid(rel.get("relatedIdentifierType"), rel.get("relatedIdentifier"))
        if i and (_s(rel.get("relationType")) or "") in ("IsVersionOf", "HasVersion", "IsIdenticalTo",
                                                          "IsPreviousVersionOf", "IsNewVersionOf"):
            links.add(i)
    dates = {"issued": None, "submitted": None}
    for dt in _l(at.get("dates")):
        dt = _d(dt)
        key = (_s(dt.get("dateType")) or "").lower()
        if key in dates and not dates[key]:
            dates[key] = iso_date(dt.get("date"))
    abstract = None
    for ds in _l(at.get("descriptions")):
        if (_s(_d(ds).get("descriptionType")) or "") == "Abstract":
            abstract = clean_text(_d(ds).get("description"))
            break
    kind = "arXiv preprint" if cid.startswith("arxiv:") else _s(_d(at.get("types")).get("resourceTypeGeneral"))
    v = make_version(cid, "datacite", kind, title, authors, https(at.get("url")), None, "unknown",
                     _s(at.get("version")), None, clean_text(at.get("publisher")) if isinstance(
                         at.get("publisher"), str) else None, dates, abstract)
    year = _s(at.get("publicationYear"))
    return [Record("datacite", title, authors, surnames, [cid, "doi:" + doi.lower()], links, [v], year)], 0


def _first_dict(x):
    for v in _l(x):
        if isinstance(v, dict):
            return v
    return {}


ATOM = "{http://www.w3.org/2005/Atom}"
ARXNS = "{http://arxiv.org/schemas/atom}"


def parse_arxiv(body):
    if not isinstance(body, bytes):
        raise InvalidEnvelope("arXiv response is not bytes")
    if b"<!DOCTYPE" in body.upper() or b"<!ENTITY" in body.upper():
        raise InvalidEnvelope("arXiv response declares a DOCTYPE or entities")
    try:
        root = ET.fromstring(body)
    except ET.ParseError as e:
        raise InvalidEnvelope("arXiv response is not XML: %s" % e)
    if root.tag != ATOM + "feed":
        raise InvalidEnvelope("arXiv response is not an Atom feed")
    recs, rejected, unmatched = [], 0, 0
    for e in root.findall(ATOM + "entry"):
        try:
            eid = e.findtext(ATOM + "id") or ""
            if "arxiv.org/api/errors" in eid:
                raise NotMatching("arXiv error entry (identifier not found)")
            m = re.search(r"arxiv\.org/abs/(.+)$", eid)
            base, ver = arxiv_split(m.group(1)) if m else (None, None)
            if not base:
                raise ValueError("entry without an arXiv id")
            title = clean_text(e.findtext(ATOM + "title"))
            authors = [clean_text(a.findtext(ATOM + "name")) for a in e.findall(ATOM + "author")]
            authors = [a for a in authors if a]
            landing = pdf = None
            for ln in e.findall(ATOM + "link"):
                if ln.get("title") == "pdf":
                    pdf = https(ln.get("href"))
                elif ln.get("rel") == "alternate":
                    landing = https(ln.get("href"))
            links = set()
            jdoi = clean_doi(e.findtext(ARXNS + "doi"))
            if jdoi:
                links.add(canonical_doi_id(jdoi))
            dates = {"first_submitted": iso_date(e.findtext(ATOM + "published")),
                     "this_version": iso_date(e.findtext(ATOM + "updated"))}
            wid = "arxiv:" + base                      # work-level identifier
            vid = wid + (ver.lower() if ver else "")   # revision-aware version key
            v = make_version(vid, "arxiv", arxiv_kind(vid), title, authors,
                             landing or "https://arxiv.org/abs/%s%s" % (base, ver or ""), pdf, "open",
                             ver, None, "arXiv", dates, clean_text(e.findtext(ATOM + "summary")))
            recs.append(Record("arxiv", title, authors, [surname_key(a) for a in authors],
                               [wid], links, [v], (dates["first_submitted"] or "")[:4] or None))
        except NotMatching:
            unmatched += 1
        except Exception:
            rejected += 1
    return recs, rejected, unmatched


# ---------------------------------------------------------------- resolver

class Resolver(object):
    def __init__(self, client, want_abstract=False):
        self.client = client
        self.want_abstract = want_abstract
        self.records = []
        self.notes = []
        self.doi = None
        self.cid = None
        self.query_title = None
        self.followed = set()

    def _call(self, provider, purpose, url, parser, expect="json"):
        att, payload = self.client.get(provider, purpose, url, expect)
        if att["state"] != "ok":
            return att, []
        try:  # error boundary for this provider's parser
            parsed = parser(payload)
            recs, rejected = parsed[0], parsed[1]
            unmatched = parsed[2] if len(parsed) > 2 else 0
        except Exception as e:
            att["state"] = "invalid_response"
            att["note"] = ("%s: %s" % (type(e).__name__, e))[:200]
            self.client.log("open_version: %s (%s): invalid_response - %s" % (provider, purpose, att["note"]))
            return att, []
        att["records"] = len(recs)
        if rejected:
            att["rejected_records"] = rejected
        if not recs and rejected and not unmatched:
            # A non-empty answer in which every record is malformed is not a valid empty result.
            att["state"] = "invalid_response"
            att["note"] = "all %d record(s) in the response were malformed" % rejected
            self.client.log("open_version: %s (%s): invalid_response - %s" % (provider, purpose, att["note"]))
            return att, []
        att["state"] = "metadata" if recs else "no_match"
        if unmatched:
            att["unmatched_records"] = unmatched
        self.records.extend(recs)
        return att, recs

    # -- stages

    def by_doi(self, doi):
        self.doi, self.cid = doi, canonical_doi_id(doi)
        q = urllib.parse.quote(doi, safe="/")
        att, _ = self._call("crossref", "work by DOI", "https://api.crossref.org/works/" + q,
                            parse_crossref_work)
        self._call("openalex", "work by DOI",
                   "https://api.openalex.org/works/doi:%s?select=%s" % (q, OA_FIELDS), parse_openalex_work)
        oa = [r for r in self.records if r.provider == "openalex"]
        if oa and self.cid not in oa[-1].ids:
            self.notes.append("OpenAlex files the queried DOI under a work with another DOI; it is joined "
                              "to the queried work only through a shared or linked identifier.")
        self._call("openaire", "research product by DOI pid",
                   "https://api.openaire.eu/graph/v4/research-products?filter=" +
                   urllib.parse.quote("pids.value:" + doi, safe=":/"),
                   lambda data: parse_openaire(data, self.cid))
        if att["state"] == "missing":
            self._call("datacite", "work by DOI (not in Crossref)",
                       "https://api.datacite.org/dois/" + q, parse_datacite)

    def by_title(self, title):
        q = title.replace(",", " ").replace(":", " ").replace("|", " ")
        self._call("openalex", "title search",
                   "https://api.openalex.org/works?per-page=5&select=%s&filter=title.search:%s"
                   % (OA_FIELDS, urllib.parse.quote(" ".join(q.split()))), parse_openalex_list)
        self._call("crossref", "title search",
                   "https://api.crossref.org/works?rows=5&query.bibliographic=" + urllib.parse.quote(title),
                   parse_crossref_list)
        self.ssrn_title(title)

    def ssrn_title(self, title):
        self._call("crossref_ssrn", "SSRN records by title (prefix 10.2139)",
                   "https://api.crossref.org/prefixes/10.2139/works?rows=5&query.title=" +
                   urllib.parse.quote(title), parse_crossref_list)

    def follow(self):
        """Fetch the SSRN DOIs, arXiv ids and published DOIs linked from the
        matched records, so the same records are held whichever version the
        lookup began from. Two rounds at most; each identifier is asked once."""
        for _ in range(2):
            if not self._follow_once():
                break

    def _follow_once(self):
        have = set(self.followed)
        # An identifier counts as fetched only for the provider that would be
        # asked here: Crossref for DOIs, the arXiv API for arXiv ids. A query
        # DOI under 10.48550 becomes arxiv:<id>, and by_doi() never asked arXiv.
        if self.cid and self.cid.startswith("doi:"):
            have.add(self.cid)  # by_doi() already asked Crossref for it
        for r in self.records:
            if r.provider == "crossref":
                have |= set(i for i in r.ids if i.startswith("doi:"))
            elif r.provider == "arxiv":
                have |= set(i for i in r.ids if i.startswith("arxiv:"))
        want = []
        if self.cid and self.cid.startswith("arxiv:") and self.cid not in have:
            # The query itself names an arXiv paper: ask arXiv even when no
            # DOI index returned a record to link from.
            want.append(self.cid)
        for r in self._linked_records():
            cand = r.ids | r.links | set(work_key(v["version_id"]) for v in r.versions)
            for i in sorted(cand):
                if i not in have and i not in want and (
                        ssrn_number(i) or i.startswith("arxiv:") or is_published_doi(i)):
                    want.append(i)
        ssrn = [i for i in want if ssrn_number(i)][:MAX_FOLLOW]
        pub = [i for i in want if is_published_doi(i)][:MAX_FOLLOW]
        arx = [i for i in want if i.startswith("arxiv:")][:MAX_FOLLOW]
        self.followed.update(ssrn + pub + arx)
        for i in ssrn:
            self._call("crossref", "follow SSRN DOI",
                       "https://api.crossref.org/works/10.2139/ssrn." + ssrn_number(i), parse_crossref_work)
        for i in pub:
            self._call("crossref", "follow linked DOI",
                       "https://api.crossref.org/works/" + urllib.parse.quote(i[4:], safe="/"),
                       parse_crossref_work)
        if arx:
            self._call("arxiv", "follow arXiv id",
                       "https://export.arxiv.org/api/query?id_list=%s&max_results=%d"
                       % (",".join(urllib.parse.quote(a[len("arxiv:"):], safe="./") for a in arx), len(arx)),
                       parse_arxiv, expect="xml")
        return bool(ssrn or pub or arx)

    def other_titles(self, asked):
        """Titles the indexes hold for linked versions of the work, other than
        the one already searched: at most two, in a fixed order."""
        done = set(norm_title(t) for t in asked if t)
        out = {}
        for r in sorted(self._linked_records(), key=lambda r: PROVIDER_RANK.get(r.provider, 9)):
            if r.provider in ("crossref", "datacite", "arxiv") and r.ntitle and r.ntitle not in done:
                out.setdefault(r.ntitle, r.title)
        return [out[k] for k in sorted(out)][:2]

    # -- grouping

    def _seed_records(self):
        if self.cid:
            seeds = [r for r in self.records if self.cid in r.ids]
            if seeds:
                return seeds
        q = norm_title(self.query_title)
        return [r for r in self.records if q and r.ntitle == q]

    def _linked_records(self):
        """Seed records plus every record joined to them through a shared or
        linked identifier (never through a title)."""
        pool = list(self._seed_records())
        rest = [r for r in self.records if not any(r is p for p in pool)]
        grew = True
        while grew:
            grew = False
            for r in list(rest):
                if any(p.ids & r.ids or p.ids & r.links or r.ids & p.links for p in pool):
                    pool.append(r)
                    rest.remove(r)
                    grew = True
        return pool

    def seed_title(self):
        seeds = sorted(self._seed_records(), key=lambda r: PROVIDER_RANK.get(r.provider, 9))
        for r in seeds:
            if r.title:
                return r.title
        return None

    @staticmethod
    def _link(a, b):
        shared = a.ids & b.ids
        if shared:
            return "same identifier %s" % sorted(shared)[0]
        if a.ids & b.links:
            return "identifier %s linked from the %s record" % (sorted(a.ids & b.links)[0], b.provider)
        if b.ids & a.links:
            return "identifier %s linked from the %s record" % (sorted(b.ids & a.links)[0], a.provider)
        if a.ntitle and a.ntitle == b.ntitle:
            k = len(a.surnames & b.surnames)
            if k:
                return "normalized title + %d matching author surname%s" % (k, "" if k == 1 else "s")
        return None

    def works(self):
        recs = self.records
        parent = list(range(len(recs)))

        def find(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        reasons = [[] for _ in recs]
        for i in range(len(recs)):
            for j in range(i + 1, len(recs)):
                why = self._link(recs[i], recs[j])
                if why:
                    reasons[i].append(why)
                    reasons[j].append(why)
                    parent[find(j)] = find(i)
        groups = {}
        for i in range(len(recs)):
            groups.setdefault(find(i), []).append(i)
        ordered = sorted(groups.values(), key=lambda g: g[0])
        seeds = set(id(r) for r in self._seed_records())
        by_doi = bool(self.cid) and any(self.cid in r.ids for r in recs)
        target = set(r.ntitle for r in recs if id(r) in seeds and r.ntitle)
        if not target and norm_title(self.query_title):
            target = {norm_title(self.query_title)}
        out, leads, rejected = [], [], 0
        for g in ordered:
            for i in g:
                if id(recs[i]) in seeds:  # a seed needs no other justification
                    recs[i].basis = ["query DOI" if by_doi else "normalized title equals the query title"]
                else:
                    recs[i].basis = list(dict.fromkeys(reasons[i]))
            if any(id(recs[i]) in seeds for i in g):
                out.append(self._work(g, "doi" if by_doi else "title"))
                continue
            same = any(recs[i].ntitle in target for i in g if recs[i].ntitle)
            sim = max([title_similarity(recs[i].ntitle, t) for i in g for t in target] or [0.0])
            if same:
                w = self._work(g, "same_title_unlinked", ["same normalized title; no shared identifier "
                                                          "or matching author with the matched work"])
                w["ambiguous"] = True
                leads.append((1.0, len(leads), w))
            elif sim >= SIMILAR:
                leads.append((sim, len(leads), self._work(g, "similar_title", ["similar title (%.2f)" % sim])))
            else:
                rejected += len(g)
        if len(out) > 1:
            for w in out:
                w["ambiguous"] = True
            self.notes.append("%d separate works share the query title; authors or identifiers do not "
                              "link them. Confirm authors and year." % len(out))
        leads.sort(key=lambda x: (-x[0], x[1]))
        return out + [w for _, _, w in leads], rejected

    def _work(self, idxs, match, extra_basis=()):
        recs = [self.records[i] for i in idxs]
        best = sorted(recs, key=lambda r: (0 if self.cid in r.ids else 1, PROVIDER_RANK.get(r.provider, 9)))[0]
        versions = {}
        order = []
        for r in recs:
            for v in r.versions:
                basis = list(dict.fromkeys(list(extra_basis) + r.basis + v["_basis"]))
                cur = versions.get(v["version_id"])
                if cur is None:
                    cur = dict(v, match_basis=basis, providers=[], access_by_provider={}, dates={},
                               _abstracts={}, other_urls=[], authors=list(v["authors"]))
                    versions[v["version_id"]] = cur
                    order.append(v["version_id"])
                else:
                    cur["match_basis"] = list(dict.fromkeys(cur["match_basis"] + basis))
                _merge_version(cur, v)
        vlist = []
        for vid in order:
            v = versions[vid]
            abstracts = v.pop("_abstracts")
            v.pop("_basis", None)
            v["abstract_available_from"] = sorted(abstracts)
            if self.want_abstract:
                v["abstracts"] = abstracts
            vlist.append(v)
        # Every identifier of the work: record ids, identifiers the records link
        # to as versions, and the identifiers of the listed versions.
        idset, hints = set(), {}
        # Hints come from every provider's own version entries, before merging:
        # the merged entry keeps only the first kind and label it was given.
        for r in recs:
            idset |= r.ids | r.links
            for v in r.versions:
                k = work_key(v["version_id"])
                if not k.startswith("url:"):
                    idset.add(k)
                    hints.setdefault(k, []).extend([v.get("kind"), v.get("version_label")])
        ids = sorted(idset)
        wid = canonical_id(ids, hints)
        # Title, authors and year come from the record that carries the canonical
        # id, so they do not change with the version the lookup began from.
        canon = sorted([r for r in recs if wid in r.ids and r.title],
                       key=lambda r: PROVIDER_RANK.get(r.provider, 9))
        head = canon[0] if canon else best
        ctitle = head.title or best.title
        work_abstracts = []
        for r in recs:
            for prov, (text, scope) in sorted(r.work_abstracts.items()):
                entry = {"provider": prov, "scope": scope, "record_ids": sorted(r.ids)}
                if self.want_abstract:
                    entry["text"] = text
                work_abstracts.append(entry)
        return {
            "work_id": wid,
            "match": match,
            "ambiguous": False,
            "title": ctitle,
            "canonical_title": ctitle,
            "authors": (head.authors or best.authors)[:12],
            "year": head.year or best.year,
            "ids": ids,
            "match_basis": list(dict.fromkeys(list(extra_basis) + best.basis)),
            "records": [{"provider": r.provider, "ids": sorted(r.ids)} for r in recs],
            "work_abstracts": work_abstracts,
            "versions": vlist,
        }


def _merge_version(cur, v):
    for p in v["providers"]:
        if p not in cur["providers"]:
            cur["providers"].append(p)
    cur["access_by_provider"].update(v["access_by_provider"])
    cur["dates"].update(v["dates"])
    cur["_abstracts"].update(v["_abstracts"])
    for key in ("landing_url", "pdf_url"):
        if v[key] and not cur[key]:
            cur[key] = v[key]
        elif v[key] and v[key] != cur[key] and v[key] not in cur["other_urls"]:
            cur["other_urls"].append(v[key])
    for key in ("kind", "title", "version_label", "license", "source"):
        if not cur.get(key) and v.get(key):
            cur[key] = v[key]
    if not cur["authors"] and v["authors"]:
        cur["authors"] = list(v["authors"])
    vals = set(cur["access_by_provider"].values())
    cur["access"] = ("open" if "open" in vals else "closed" if "closed" in vals else
                     "restricted" if "restricted" in vals else "embargo" if "embargo" in vals else "unknown")


# ---------------------------------------------------------------- outcome

FAILURE_NOTE = ("NOTE: %d request(s) failed (%s). A failed, blocked or rate-limited lookup is NOT "
                "evidence that no open version exists and NOT evidence that an idea is new. "
                "Retry later or use another route.")
LEAD_NOTE = ("Links are leads reported by the indexes; nothing was downloaded or read here and "
             "access is as asserted by each provider. Confirm title, authors and version before use.")


def resolve(client, doi=None, title=None, want_abstract=False):
    r = Resolver(client, want_abstract)
    r.query_title = title
    if doi:
        r.by_doi(doi)
        seed_t = r.seed_title()
        if title and seed_t and not titles_match(title, seed_t):
            r.notes.append("The supplied --title differs from the title the indexes hold for this DOI "
                           "(%s); the DOI record is used as the target." % seed_t)
        r.follow()
        if seed_t:
            r.ssrn_title(seed_t)
            for t in r.other_titles([seed_t]):  # a version indexed under another title
                r.ssrn_title(t)
        elif title:  # the DOI gave no record: fall back to the caller's public title
            r.by_title(title)
            r.follow()
    else:
        r.by_title(title)
        r.follow()
    works, rejected = r.works()
    return finish(client, r, works, rejected, {"doi": doi, "title": title})


def finish(client, r, works, rejected, query):
    attempts = client.attempts
    # A failure followed by its own retry is kept in attempts; the retry decides.
    failed = [a for a in attempts if a["state"] not in net.ANSWERED and not a.get("retried")]
    answered = [a for a in attempts if a["state"] in net.ANSWERED]
    usable = [w for w in works if w["match"] in ("doi", "title")]
    if usable:
        outcome = "partial" if failed else "complete"
    elif not answered:
        outcome = "failed"
    elif failed:
        outcome = "incomplete"
    else:
        outcome = "no_match"
    notes = list(r.notes)
    if failed:
        notes.append(FAILURE_NOTE % (len(failed), ", ".join(sorted(set(
            "%s %s" % (a["provider"], a["state"]) for a in failed)))))
    if not usable:
        notes.append("NOTE: no matching record in these indexes. An index miss is not evidence that "
                     "an idea is new; search other sources.")
    notes.append(LEAD_NOTE)
    return {
        "schema": SCHEMA,
        "query": query,
        "outcome": outcome,
        "exit_code": 0 if outcome in ("complete", "partial", "no_match") else 3,
        "attempts": attempts,
        "works": works,
        "rejected_candidates": rejected,
        "notes": notes,
        "limits": {"timeout_s": net.TIMEOUT, "max_bytes": net.MAX_BYTES, "max_redirects": net.MAX_REDIRECTS,
                   "hosts": sorted(net.VETTED_HOSTS)},
    }


PROBES = [
    ("crossref", "https://api.crossref.org/works?rows=0", "json"),
    ("openalex", "https://api.openalex.org/works?per-page=1&select=id", "json"),
    ("openaire", "https://api.openaire.eu/graph/v4/research-products?filter=pids.value:10.1111/1475-679x.70044",
     "json"),
    ("datacite", "https://api.datacite.org/dois/10.48550/arXiv.2512.19705", "json"),
    ("arxiv", "https://export.arxiv.org/api/query?id_list=2512.19705&max_results=1", "xml"),
]


def probe(client):
    """One fixed public request per provider; reports reachability only."""
    for provider, url, expect in PROBES:
        att, _ = client.get(provider, "reachability probe", url, expect)
        if att["state"] == "ok":
            att["state"] = "reachable"
    reached = [a for a in client.attempts if a["state"] == "reachable"]
    failed = [a for a in client.attempts
              if a["state"] not in ("reachable",) + tuple(net.ANSWERED) and not a.get("retried")]
    notes = []
    if failed:
        notes.append(FAILURE_NOTE % (len(failed), ", ".join(sorted(set(
            "%s %s" % (a["provider"], a["state"]) for a in failed)))))
    outcome = "complete" if reached and not failed else "partial" if reached else "failed"
    return {"schema": SCHEMA, "query": {"probe": True}, "outcome": outcome,
            "exit_code": 0 if reached else 3, "attempts": client.attempts, "works": [],
            "rejected_candidates": 0, "notes": notes,
            "limits": {"timeout_s": net.TIMEOUT, "max_bytes": net.MAX_BYTES,
                       "max_redirects": net.MAX_REDIRECTS, "hosts": sorted(net.VETTED_HOSTS)}}
