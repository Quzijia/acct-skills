# Sources

Platform access levels, the sources that need something from the owner, the
Chinese-language pass and the limits that hold everywhere are in
`../../acct-common/references/paper-access.md`. Run its access check first.

Web addresses and page layouts change. Find each source's current page by
search at the start of a scan instead of trusting a stored link, and record
the address used in the report.

## Target journals

ISSNs and access were checked on 2026-12-30. ISSNs were confirmed against
Crossref's journal records. "Blocked" means the page returned HTTP 403 to an
ordinary automated request; open it in a browser instead.

| Journal | ISSN print / electronic (verified) | Early-view or forthcoming page | Automated access |
|---|---|---|---|
| The Accounting Review | 0001-4826 / 1558-7967 | https://publications.aaahq.org/accounting-review (issues and early access) | Blocked |
| Journal of Accounting Research | 0021-8456 / 1475-679X | https://onlinelibrary.wiley.com/toc/1475679x/0/0 (Early View) | Blocked |
| Journal of Accounting and Economics | 0165-4101 (print only on record) | https://www.sciencedirect.com/journal/journal-of-accounting-and-economics/articles-in-press | Blocked |
| Review of Accounting Studies | 1380-6653 / 1573-7136 | https://link.springer.com/journal/11142/online-first | Reachable |
| Contemporary Accounting Research | 0823-9150 / 1911-3846 | https://onlinelibrary.wiley.com/toc/19113846/0/0 (Early View) | Blocked |
| Management Science (accounting department) | 0025-1909 / 1526-5501 | https://pubsonline.informs.org/toc/mnsc/0/0 (Articles in Advance) | Blocked |

The early-view addresses for the blocked sites follow each publisher's
standard pattern and could not be opened to confirm; check them in a browser.

**Journal feeds (opened 2026-12-30).** Each lists the newest articles with
titles, links and dates, and answers an ordinary request:

- JAE: `https://rss.sciencedirect.com/publication/science/01654101`
- JAR: `https://onlinelibrary.wiley.com/feed/1475679x/most-recent`
- CAR: `https://onlinelibrary.wiley.com/feed/19113846/most-recent`
- RAST: `https://link.springer.com/search.rss?facet-journal-id=11142&query=`
- Management Science: `https://pubsonline.informs.org/action/showFeed?type=etoc&feed=rss&jc=mnsc`
- TAR: no feed address found; use Crossref.

A feed shows only the latest items, so for a window longer than a few weeks
use Crossref as well. The owner's journal email alerts, forwarded or pasted,
are the most reliable "what is new" source.

**Working route that does not need the publisher sites:** Crossref lists new
and early-view articles for each journal with DOIs, and often abstracts:

```text
https://api.crossref.org/journals/{ISSN}/works?filter=from-created-date:{YYYY-MM-DD},until-created-date:{YYYY-MM-DD},type:journal-article&rows=200
```

Run it a second time with `from-online-pub-date` / `until-online-pub-date`
and merge by DOI. Drop front matter ("Editorial Board", "Issue Information").
Elsevier (JAE) and some Springer records carry no abstract; grade those by
title only and say so.

For working papers, the same service lists SSRN (DOI prefix 10.2139) and NBER
(prefix 10.3386) records: `https://api.crossref.org/prefixes/10.2139/works?query.bibliographic={terms}&filter=from-created-date:...`.
SSRN records have no usable posting date, so filter on the created date. The
keyword match is loose: most hits are irrelevant, and narrow topics such as
Chinese state-owned enterprises are poorly covered. Treat it as a first
screen, not as coverage.

Also relevant for the scope's or the profile's clusters, depending on topic: Journal of
Financial Economics, Review of Financial Studies, Journal of Finance, Research
Policy, Journal of Management Accounting Research.

## Working papers

- SSRN: its pages usually refuse automated access; read abstracts through
  the Crossref record of the SSRN DOI. Full PDFs need a manual download.
- NBER working papers: abstracts are open; full text is often open.
- University and research-centre working-paper series.
- RePEc / IDEAS and EconPapers: good for finding versions and outlets.

## Citation indexes (for cited-by watch)

OpenAlex lists the papers that cite a given work:

```text
https://api.openalex.org/works/doi:{DOI}                      (returns the work ID)
https://api.openalex.org/works?filter=cites:{work ID},from_publication_date:{from},to_publication_date:{to}&per-page=200
```

Crossref gives only a citation count, not the citing papers. Semantic
Scholar may file a paper under its SSRN DOI and rate-limits calls without a
key. OpenAlex stamps SSRN records with 1 January of the year, so confirm that
an SSRN paper is new from the `created` date of its Crossref record
(`https://api.crossref.org/works/{DOI}`), which usually also has the
abstract. Do not register an API key with anyone's email unless asked. Use them when a tool
for calling them is available; otherwise search for the tracked paper's title
with terms such as "cites" or with the current year.

## Conferences

Programs of the journal-sponsored conferences (JAR, JAE, RAST, CAR), the
American Accounting Association annual and section meetings, and major regional
accounting conferences. Programs show what will appear in journals one to
three years later. Find the current program by search.

## Reviews and agenda-setting pieces

Survey articles, journal editorials, special-issue calls and conference
discussant slides. Their "future research" sections are idea source S7 in
`../../acct-idea-optimizer/references/idea-sources.md`.

## Known access limits

Observed when this skill was written (December 2026); recheck, since they may
change:

- Publisher sites for the target journals often refuse automated retrieval,
  even for open-access articles.
- Institutional repositories sometimes serve the abstract page but refuse the
  PDF.
- SSRN refuses automated access to both abstract pages and PDFs.
- University-hosted PDFs of published papers are often retrievable.

Before settling for the abstract of a paper graded medium or high overlap,
match it to an open version (SSRN record, NBER, repository, author
page): follow section 2a of
`../../acct-literature-searcher/references/search-sources.md`, or run
`python ../../acct-literature-searcher/scripts/open_version.py --doi {DOI}`.
Do not use stealth fetchers or shadow libraries to get around a refusal.

When full text still cannot be retrieved, say so, grade from the abstract as
provisional, and list the paper with the links found for the owner to
download.

## Source quality

Prefer the journal page, the authors' own working paper, or an institutional
repository. Treat blog summaries, press releases and aggregator pages as
pointers, not evidence. Do not cite a paper's findings from a third-party
summary without saying so.

Give each reported paper its outlet tier: `target journal` (TAR, JAR, JAE) /
`other field journal` / `other journal` / `working paper or preprint` /
`thesis or proceedings`, as defined in
`../../acct-literature-searcher/references/closest-work-table.md`. Scans on
China and AI topics return many preprint-server and lower-tier journal
hits. A paper in any outlet still counts for overlap; the tier only tells
the researcher what kind of prior work it is.
