# Search Sources

How to reach these sources on each platform (chat app, command line, with
or without connectors), the journal feeds, the sources that need a key or
an address from the owner, the Chinese-language pass and the limits that
hold everywhere are in `../../acct-common/references/paper-access.md`. Run
its access check first. This file keeps what is specific to a one-off
search.

Where to search, what each source can establish, and how to build queries.
URLs and identifiers marked "verify" were not checked when this file was
written; confirm them on first use and correct this file.

## 1. Target journals: published and forthcoming

| Journal | Where to look | Note |
|---|---|---|
| The Accounting Review | AAA's publications site (issues and "in press" / early-access articles) | The publications site refused automated access on 2026-12-30; use Crossref (below) or a browser. |
| Journal of Accounting Research | Wiley Online Library: issues and Early View | Wiley refused automated access on 2026-12-30; use Crossref or a browser. |
| Journal of Accounting and Economics | ScienceDirect: issues and "articles in press" | ScienceDirect refused automated access on 2026-12-30; use Crossref or a browser. |

**Crossref** works without a browser and lists published and early-view
articles with DOIs:

```text
https://api.crossref.org/journals/{ISSN}/works?query.bibliographic={public terms}&filter=from-created-date:{YYYY-MM-DD}&rows=20
```

Results come in relevance order; sorting by date discards relevance.
Publishers also deposit back-file records, so a recent "created" date does
not prove a new article: check the publication year. Many SSRN records
carry no abstract in Crossref or OpenAlex; such a paper stays a title-only
lead unless another copy is found.

ISSNs: TAR 0001-4826, JAR 0021-8456, JAE 0165-4101. Crossref
gives identity and dates, not content; read the paper before claiming overlap.
Its keyword match is loose, so expect many irrelevant hits, and some
publishers (Elsevier) deposit no abstract.

Forthcoming papers often appear on SSRN or the authors' pages before the
journal posts them. A forthcoming paper counts as published work for overlap.

## 2. SSRN

SSRN's own pages usually refuse automated access (HTTP 403). Crossref and
OpenAlex index SSRN papers (DOI prefix 10.2139) and often carry the abstract:
`https://api.crossref.org/works/{DOI}`. Also try RePEc/IDEAS and
authors' university pages for full text. PDFs that a page fetcher cannot
parse can be downloaded and read as files.

The Accounting Research Network on SSRN carries most accounting working
papers, often years before publication. Search titles and abstracts with the
query clusters below, sorted by date. Note the version date of each paper
read; working papers change.

## 2a. Finding a readable version of a blocked paper

Publisher pages and SSRN's own pages refuse automated access. Before
settling for `abstract only`, match the paper to an open version. Do this
for every paper that would enter the closest-work table.

One command runs the index lookups below (rewritten 2026-12-31):

```text
python ../scripts/open_version.py --doi {DOI}
python ../scripts/open_version.py --title "{exact public title}" --abstract
python ../scripts/open_version.py --doi {DOI} --json
python ../scripts/open_version.py --probe
```

The script is in this skill's `scripts/` folder (path shown relative to this
file), with its two helper modules beside it; it runs from any folder and
needs only Python 3.8+. An agent that cannot run Python makes the same calls
directly.

- For a DOI it asks Crossref, OpenAlex and OpenAIRE independently, so one
  refusal or rate limit does not stop the others; DataCite only when
  Crossref has no record. It follows SSRN DOIs and arXiv identifiers it
  finds, then searches the paper's own title under the SSRN prefix. A title
  you give with `--title` is the only text it searches; never pass an
  unpublished idea.
- Records join one work only through a shared or linked identifier, or the
  same normalized title plus a matching author. A same-title record
  without that link, or a similar title, stays a separate lead.
- Identity: `work_id` and `canonical_title` are the same whichever version
  the lookup starts from: the published DOI (not SSRN, arXiv or another
  preprint) when one is linked, else the lowest-sorting identifier. `ids`
  (JSON, and the `ids:` line of the text output) lists every identifier
  found: journal DOI, SSRN DOI, arXiv id, OpenAlex id. `query` shows what
  was asked. Save the whole `ids` set, never one key. Two saved sets are
  the same work when they intersect (`same_work(ids_a, ids_b)` in
  `../scripts/open_version_core.py`), confirmed by the authors.
- Output: links are leads; nothing has been read. `access` is what the
  provider asserts, never checked. `--json` prints one object (schema
  `acct.paper-access/1`) with every attempt and its state (`metadata`,
  `no_match`, `missing`, `auth_required`, `blocked`, `rate_limited`,
  `timeout`, `server_error`, `network_error`, `tls_error`,
  `invalid_response`, `refused`).
- Exit 0: a usable result, partial results, or a completed search with no
  match. Exit 2: invalid arguments. Exit 3: nothing answered, or some
  lookups failed and nothing usable was found. A failed lookup is not
  evidence that no open version exists, or of novelty.
- An abstract that an index gives for the whole work, without saying which
  version it describes (OpenAIRE, OpenAlex), is reported once per work
  (`work_abstracts` in the JSON), never under a version. Only Crossref,
  DataCite and arXiv abstracts belong to a specific version.
- It does not open landing pages or PDFs, so it cannot tell a PDF from an
  HTML page; check that when you open the link.

| Step | Call | What it gives |
|---|---|---|
| 1. All versions of the work | `https://api.openalex.org/works/doi:{DOI}` or `...works?filter=title.search:{title}`; read `locations` and `open_access.oa_url` | Each location with version (`submittedVersion` = working paper, `publishedVersion` = journal) and whether it is open. A published article usually lists its SSRN version here. |
| 2. SSRN record by title | `https://api.crossref.org/prefixes/10.2139/works?query.title={title}&rows=5` | The SSRN DOI and, for many records, the abstract. |
| 3. NBER | `https://www.nber.org/api/v1/working_page_listing/contentType/working_paper/_/_/search?q={terms}` | Working paper pages; abstracts are open, PDFs often open. |
| 4. RePEc / IDEAS | `https://ideas.repec.org/cgi-bin/htsearch?q={terms}` | Links to working-paper series and repository copies. |
| 5. Authors' and university pages | Web search on the exact title in quotes plus `pdf`; the authors' faculty pages; institutional repositories | Often the latest draft. |

Reading order: an open PDF (NBER, repository, author page, an arXiv copy
of an identified paper, or an
open-access journal copy) is read as a file and gives depth `read`, naming
the version and its date. If only an abstract is reachable (OpenAlex or
Crossref), the depth is `abstract only`. If nothing is reachable, list the
paper under "Unread leads" with the links found, so the owner can open it
in a browser or supply the PDF.

Rules:

- arXiv is a **secondary** route. Accounting researchers rarely post
  there, so do not search it for discovery. Use it only to read a paper
  already identified elsewhere, when OpenAlex lists an arXiv copy and the
  authors and title match (common for AI-and-accounting topics). The PDF at
  `https://arxiv.org/pdf/{id}` downloads without restriction. Record the
  arXiv version number (v1, v2) and its date, and the paper's publication
  status; versions on arXiv count as one paper.
- A title match is a lead. Confirm authors and year before treating a
  working paper and an article as the same paper; titles change between
  versions.
- A working-paper version may differ from the published one, and one
  working paper may differ across its own versions. Count all versions as
  one paper. Say which version was read, with its date; attribute each claim
  to that version. The published version governs when two disagree; if
  none is published, the latest version read governs and the difference is
  reported.
- An "open" flag in OpenAlex on a publisher or SSRN link does not mean the
  page will answer an automated request. If it refuses, move to the next
  location. The limits in `paper-access.md` section 5 apply.
- Record in the coverage block which papers were matched to an open
  version and which were not.

## 2b. Chinese-language journals

For an idea set in China, or when a close paper found is, also search the
main Chinese accounting, economics and management journals; the route and
its limits are in `../../acct-common/references/paper-access.md`, section 3.
Report papers with their original titles, or write "Chinese-language
journals not searched". The Chinese and the English abstract of one article
can disagree (for example on the first year of the sample). Record both
with their sources and follow the article body; a card or a table row built
from one abstract alone says which one.

## 3. Conference programmes

Recent programmes show what is in the pipeline but not yet on SSRN. Look for
the last two years of:

- the JAR conference (papers later appear in JAR),
- the JAE, RAST and CAR conferences,
- the AAA Annual Meeting and the midyear meetings of the AAA sections most
  relevant to the idea (financial reporting, management accounting,
  auditing, tax).

Find each programme on its official page. A programme listing shows that a
paper exists; it does not show what the paper finds. Treat a title match as
an unread lead until the paper is read.

## 4. Forward citations of the closest known paper

Once one close paper is identified, list the papers that cite it and screen
them. This is the fastest way to find recent work on the same question.

- **Google Scholar "Cited by"**: the reference standard. If a Google Scholar
  skill is installed (for example `gs-cited-by`), use it; otherwise use a
  browser. Google Scholar may block automated access.
- **OpenAlex** as a machine-readable fallback, and acceptable on its own
  when Scholar is blocked (record that Scholar was not used). Get the work
  ID from `https://api.openalex.org/works/doi:{DOI}`, then
  `https://api.openalex.org/works?filter=cites:{work ID}&sort=publication_date:desc`;
  add `,title.search:{term}` to the filter to screen long lists.
- Also read the closest paper's own introduction for backward citations.

## 5. Other sources

- Exemplar cards in `../../exemplars/cards/`: supplied material. Their
  "Closest prior work" lists are leads to read, not verified overlap.
- Review articles and handbook chapters: map an area quickly; read the
  original paper before relying on a claim attributed to it.
- Finance and economics journals: search them when the idea borrows theory
  or a measure from those fields (for example, the build-or-buy and
  technological-links cards). An accounting label on a known finance result
  is overlap.

## Query construction

Build three to six clusters from the idea's public parts:

| Cluster | Example pattern (hypothetical) |
|---|---|
| Construct + outcome | "cost stickiness" "employment protection" |
| Rule or shock + accounting outcome | "{rule's public name}" "earnings management" |
| Setting + intermediary | "China" "analyst" "state-owned brokerage" |
| Data source + construct | "job postings" "audit quality" |
| Design + construct | "examiner leniency" "disclosure" |
| Synonyms | sticky costs / asymmetric cost behavior / cost rigidity |

Rules:

- Use public terms only. Never paste the owner's hypothesis or title.
- If a combination of terms would itself reveal the idea, run the terms in
  separate queries and combine the results yourself.
- Include synonyms the literature uses; accounting terms vary (for example
  "real earnings management" and "real activities manipulation").
- Record every query in the coverage block.

## Source quality

- Prefer the journal's version, then SSRN, then authors' pages.
- Citation counts and journal names establish identity, not findings.
- Exclude sources with no identifiable authors, outlet or stable link.
- Label every row of the closest-work table with its outlet tier: `target
  journal` (TAR, JAR, JAE) / `other field journal` / `other journal` /
  `working paper or preprint` / `thesis or proceedings` (defined in
  `closest-work-table.md`). Searches on China and AI topics return many
  preprint-server and lower-tier journal hits beside the relevant papers;
  the label shows the reader what kind of prior work each is.
- Any outlet still counts for overlap. A preprint, a thesis or a paper in a
  journal the field rarely reads that answers the question is reported as
  fully as a target-journal article; the tier never lowers or raises the
  overlap level, and it is not a reason to leave a paper out of the table.
