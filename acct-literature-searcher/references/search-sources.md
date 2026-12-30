# Search Sources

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
https://api.crossref.org/journals/{ISSN}/works?query={public terms}&rows=20&sort=published&order=desc
```

ISSNs to try (verify): TAR 0001-4826, JAR 0021-8456, JAE 0165-4101. Crossref
gives identity and dates, not content; read the paper before claiming overlap.
Its keyword match is loose, so expect many irrelevant hits, and some
publishers (Elsevier) deposit no abstract.

Forthcoming papers often appear on SSRN or the authors' pages before the
journal posts them. A forthcoming paper counts as published work for overlap.

## 2. SSRN

SSRN's own pages usually refuse automated access (HTTP 403). Crossref and
OpenAlex index SSRN papers (DOI prefix 10.2139) and often carry the abstract:
`https://api.crossref.org/works/{DOI}`. Also try arXiv, RePEc/IDEAS and
authors' university pages for full text. PDFs that a page fetcher cannot
parse can be downloaded and read as files.

The Accounting Research Network on SSRN carries most accounting working
papers, often years before publication. Search titles and abstracts with the
query clusters below, sorted by date. Note the version date of each paper
read; working papers change.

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
