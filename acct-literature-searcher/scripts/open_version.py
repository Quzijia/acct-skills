#!/usr/bin/env python3
"""Find open, readable versions of a paper (SSRN, arXiv, repositories).

Publisher sites refuse automated access, so a published article is matched
to its open versions through public indexes:

  python scripts/open_version.py --doi 10.1111/1475-679x.70044
  python scripts/open_version.py --title "Generative AI for Analysts"

Sources: OpenAlex (all known locations of a work, with version and open
status), Crossref (SSRN records, DOI prefix 10.2139, matched on title) and
arXiv (title search). Standard library only. No account, key or email is
sent. Pass public titles and DOIs only, never an unpublished idea.

A title match is a lead: confirm authors and year before treating two
records as the same paper.
"""
import argparse
import json
import re
import sys
import urllib.parse
import urllib.request

UA = {"User-Agent": "acct-skills/open-version"}


def get(url, as_json=True):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=40) as r:
        data = r.read().decode("utf-8", "replace")
    return json.loads(data) if as_json else data


def norm(title):
    return re.sub(r"[^a-z0-9]+", " ", (title or "").lower()).strip()


def abstract_text(inv):
    if not inv:
        return ""
    words = sorted((p, w) for w, ps in inv.items() for p in ps)
    return " ".join(w for _, w in words)


def show_work(w, out):
    authors = ", ".join(
        a["author"]["display_name"] for a in w.get("authorships", [])[:6]
    )
    out.append(f"- {w.get('title')} ({w.get('publication_year')})")
    out.append(f"  authors: {authors or 'not listed'}")
    out.append(f"  doi: {w.get('doi')}")
    oa = w.get("open_access") or {}
    out.append(f"  open status: {oa.get('oa_status')}  best open url: {oa.get('oa_url')}")
    for loc in w.get("locations", []):
        src = (loc.get("source") or {}).get("display_name") or "unnamed source"
        url = loc.get("pdf_url") or loc.get("landing_page_url")
        flag = "open" if loc.get("is_oa") else "closed"
        out.append(f"  version: {src} | {loc.get('version')} | {flag} | {url}")
    ab = abstract_text(w.get("abstract_inverted_index"))
    out.append(f"  abstract in OpenAlex: {'yes' if ab else 'no'}")
    return ab


def openalex(doi, title, out, want_abstract):
    fields = ("id,title,publication_year,doi,authorships,open_access,"
              "locations,abstract_inverted_index")
    out.append("== OpenAlex")
    try:
        if doi:
            works = [get(f"https://api.openalex.org/works/doi:{doi}?select={fields}")]
        else:
            q = urllib.parse.quote(title.replace(",", " ").replace(":", " "))
            works = get("https://api.openalex.org/works?per-page=5"
                        f"&select={fields}&filter=title.search:{q}")["results"]
    except Exception as e:  # network or not-found
        out.append(f"  no result ({e})")
        return title
    if not works:
        out.append("  no match")
    for w in works:
        ab = show_work(w, out)
        if want_abstract and ab:
            out.append(f"  abstract: {ab}")
    return title or (works[0].get("title") if works else None)


def crossref_ssrn(title, out, want_abstract):
    out.append("== Crossref, SSRN records (title match)")
    q = urllib.parse.quote(title)
    try:
        items = get("https://api.crossref.org/prefixes/10.2139/works?rows=5"
                    "&select=DOI,title,author,created,abstract"
                    f"&query.title={q}")["message"]["items"]
    except Exception as e:
        out.append(f"  no result ({e})")
        return
    target = norm(title)
    for it in items:
        t = (it.get("title") or [""])[0]
        exact = "same title" if norm(t) == target else "similar title"
        names = ", ".join(a.get("family", "") for a in it.get("author", [])[:6])
        date = "-".join(str(x) for x in it["created"]["date-parts"][0])
        out.append(f"- {t} | {names} | record created {date} | {exact}")
        out.append(f"  https://doi.org/{it['DOI']}  abstract in Crossref: "
                   f"{'yes' if it.get('abstract') else 'no'}")
        if want_abstract and it.get("abstract"):
            out.append("  abstract: " + re.sub(r"<[^>]+>", "", it["abstract"]).strip())


def arxiv(title, out):
    out.append("== arXiv (title search)")
    q = urllib.parse.quote(f'ti:"{title}"')
    try:
        xml = get(f"http://export.arxiv.org/api/query?search_query={q}&max_results=3",
                  as_json=False)
    except Exception as e:
        out.append(f"  not reachable from this Python ({type(e).__name__}); "
                   "OpenAlex above already lists arXiv versions it knows")
        return
    entries = re.findall(r"<entry>(.*?)</entry>", xml, re.S)
    if not entries:
        out.append("  no match")
    for e in entries:
        t = re.sub(r"\s+", " ", re.search(r"<title>(.*?)</title>", e, re.S).group(1))
        link = re.search(r"<id>(.*?)</id>", e).group(1)
        out.append(f"- {t} | {link}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--doi")
    ap.add_argument("--title")
    ap.add_argument("--abstract", action="store_true", help="print abstracts found")
    a = ap.parse_args()
    if not (a.doi or a.title):
        ap.error("give --doi or --title")
    doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", a.doi) if a.doi else None
    out = []
    title = openalex(doi, a.title, out, a.abstract)
    if title:
        crossref_ssrn(title, out, a.abstract)
        arxiv(title, out)
    sys.stdout.buffer.write(("\n".join(out) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
