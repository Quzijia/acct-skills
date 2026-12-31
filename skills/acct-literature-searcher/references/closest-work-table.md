# Closest-Work Table

The searcher's main output. One row per paper read in the relevant part or
at abstract level; mark the depth in the first column (`read`, naming the
version, or `abstract only`). Rows from abstracts carry provisional overlap.
Title-only leads go in the coverage block, not in the table.

| Paper (year, outlet, link) | Question | Setting and design | What it already shows | Overlap with the idea | What remains new |
|---|---|---|---|---|---|

## How to fill each column

- **Paper (year, outlet, link):** authors, year, outlet with status
  (published / forthcoming / working paper, with version date), and a
  stable link (DOI or SSRN page).
- **Question:** the paper's own research question, in one sentence.
- **Setting and design:** country, period, sample, data source, and the
  identification (for example, "staggered DiD on state adoption, 2001 to
  2015, Compustat").
- **What it already shows:** the main finding and the mechanism tests that
  succeeded. Facts from the paper only.
- **Overlap with the idea:** compare each element separately: question,
  reporting unit, the period being measured, the date of the document used,
  benchmark, outcome and the extra test. Say which coincide. Tie each
  judgment to the version inspected (title: lead; abstract: provisional;
  findings: with their page, section or table). This column is inference;
  say so where unclear.
- **What remains new:** what the idea adds that this paper does not. If
  nothing, write "nothing found" and report it under "papers that hurt".

**Discovery is not evidence.** A matching title is a lead to investigate. A
close abstract is a provisional warning. A statement that a paper answers
the question needs the question, setting, design and result read, and a
sentence on why no incremental test survives. One paper in several versions
is one row; name the version read and note any difference that matters.
Group renamed drafts under one family only when identity evidence supports
it (same authors, the same SSRN or other identifier, a matching question);
reading one version never certifies the others. A working paper and the
journal article can have different identifiers and dates; keep the page
references for each.

Order rows from closest to least close. Three to ten rows is normal; there
is no quota.

## Overlap levels

Use the level of the closest paper **read** in the verdict paragraph. When
abstract-only papers point further, add "probably answered by {paper}";
when close papers' results conflict, say so instead of choosing.

- **Answered:** a paper asks the same question in a comparable setting with
  a credible design. The idea needs a new question, setting or mechanism.
- **Partly answered:** the question is asked but in another setting, with a
  weaker design, or without the mechanism. The increment must be stated
  against this paper.
- **Probably answered:** an `abstract only` paper appears to answer the
  question. Name it and say that reading it decides.
- **Open:** no paper read asks the question. This is a finding about the
  search, not proof of novelty; the coverage label limits it.

## Coverage block

```text
Access level: A / B / C / D, with the tools actually used
Connectors used: none / names
Not reachable this session: (sources)
Route per paper: open copy / fetch tool / owner's copy / library, with the depth (`read` / `abstract only` / `title only`) given separately
Coverage: searched / partly searched / supplied-only / unsearched
Date of search:
Sources searched: (journals, SSRN, conference programmes, forward citations)
Sources not searched, and why:
Queries used:
Matched to an open version: (which papers, where; which not)
Unread leads: (title, outlet, why not read)
Screened out at abstract level: (paper, and the reason in a few words)
Unresolved overlap: (a named paper that might answer the same question and
  was not read in the relevant part, with why it could remove the
  increment; "none" if none) and the next source to read
Design leads: (papers sharing only a shock, data set or setting, with
  another outcome; not overlap)
Failed lookups: (provider and state, e.g. rate limited, blocked, no match;
  a failed lookup is not evidence of novelty)
```

The four access lines are defined in
`../../acct-common/references/paper-access.md`, section 6; keep the two in
step. "Unresolved overlap" is defined in
`../../acct-common/references/evidence-and-privacy.md`. It is carried into
the idea card and the review report unchanged.

## Example row (hypothetical)

| Paper (year, outlet, link) | Question | Setting and design | What it already shows | Overlap with the idea | What remains new |
|---|---|---|---|---|---|
| Author A and Author B (20XX, journal, DOI) | Does X raise Y? | US, 2000 to 2015, cross-sectional | X associated with Y | Same construct and outcome | A shock to X; a mechanism test |

This row is invented to show the format. Real rows must be verified papers.
