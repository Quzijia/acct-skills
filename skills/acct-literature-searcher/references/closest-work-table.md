# Closest-Work Table

The searcher's main output. One row per paper read in the relevant part or
at abstract level; mark the depth in the first column (`read`, naming the
version, or `abstract only`). Rows from abstracts carry provisional overlap.
Title-only leads go in the coverage block, not in the table.

| Paper (year, outlet, link) | Outlet tier | Question | Setting and design | What it already shows | Overlap with the idea | What remains new |
|---|---|---|---|---|---|---|

## Before the table: the papers that could overturn the idea

The answer opens with the one or two papers most likely to remove the
idea's increment, before the verdict paragraph, the table and the search
log. For each, in two to four lines:

- **Where:** the exact location read (section, table, panel, column), with
  the version; or "abstract only" when that is all that was reached.
- **What it shows there:** the result as the paper states it. When a paper
  reports both the treated group's own before/after change and its change
  relative to a comparison group, give both and say which one the idea asks
  about. A rise in the treated group's own level with no significant
  relative effect is not a positive answer to a relative question; an
  insignificant estimate is still a completed test, and is not evidence
  that the true effect is zero.
- **What still differs:** the remaining difference from the idea, or
  "nothing found".
- **Next step:** one action, for example "pause data collection; read
  Table 5 first" or "continue; the comparison group differs".

If no paper found threatens the idea, say so in one sentence and name the
coverage label that limits the statement.

## How to fill each column

- **Paper (year, outlet, link):** authors, year, outlet with status
  (published / forthcoming / working paper, with version date), and a
  stable link (DOI or SSRN page). When the paper exists in several
  versions, list every identifier found (journal DOI, SSRN DOI, arXiv id,
  OpenAlex id); the `ids` line of `../scripts/open_version.py` gives them.
- **Outlet tier:** one of `target journal` (TAR, JAR, JAE) / `other field
  journal` (another accounting, finance or economics journal the field
  reads; a field profile may name them) / `other journal` / `working paper
  or preprint` (SSRN, NBER, arXiv, a university series; say which) /
  `thesis or proceedings`. A forthcoming article takes its journal's tier.
  Tier the version read; if a working paper has since been published, give
  both. The tier describes what kind of prior work the row is. It never
  changes the overlap: a paper in any outlet that answers the question
  counts in full.
- **Question:** the paper's own research question, in one sentence.
- **Setting and design:** country, period, sample, data source, and the
  identification (for example, "staggered DiD on state adoption, 2001 to
  2015, Compustat").
- **What it already shows:** the main finding and the mechanism tests that
  succeeded, with the location for a paper read (section, table, panel,
  column). Facts from the paper only. Keep a group's own before/after
  change apart from its effect relative to a comparison group.
- **Overlap with the idea:** compare each element separately: question,
  reporting unit, the period being measured, the date of the document used,
  benchmark, outcome and the extra test. Say which coincide. Tie each
  judgment to the version inspected (title: lead; abstract: provisional;
  findings: with their page, section or table). This column is inference;
  say so where unclear.
- **What remains new:** what the idea adds that this paper does not. If
  nothing, write "nothing found" and put the paper in the opening block.

**Discovery is not evidence.** A matching title is a lead to investigate. A
close abstract is a provisional warning. A statement that a paper answers
the question needs the question, setting, design and result read, and a
sentence on why no incremental test survives. One paper in several versions
is one row; name the version read and note any difference that matters.
Group renamed drafts under one family only when identity evidence supports
it (same authors, the same SSRN or other identifier, a matching question);
reading one version never certifies the others. A working paper and the
journal article can have different identifiers and dates; keep the page
references for each. Two records are the same work when their identifier
sets intersect (`same_work` in `../scripts/open_version_core.py`) and the
authors agree; the resolver's `work_id` and `canonical_title` are the same
whichever version the lookup started from.

**Chinese-language articles.** For an idea set in China the Chinese
journals are searched as well (`../../acct-common/references/paper-access.md`,
section 3). When the Chinese and the English abstract of one article
disagree (for example on the sample's first year), record both statements
with their sources and follow the article body; if the body was not read,
keep both and mark the point unresolved.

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
  question. Name it, say that reading it decides, and advise pausing data
  collection until it is read.
- **Probably answered (from abstract; confirm by reading):** the complete
  abstract, as the publisher or the authors wrote it (not a search summary
  or a paraphrase by a fetch tool), itself states all four of: the same
  question, the same setting, the same design and the result. Write exactly
  this label in the overlap column, list which of the four the abstract
  states, and tell the researcher to pause data collection until the paper
  is read. It is a provisional K7 failure for `acct-idea-reviewer`, and it
  stays listed under "Unresolved overlap" until the reading settles it. If
  any of the four is missing from the abstract, use plain "probably
  answered".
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

| Paper (year, outlet, link) | Outlet tier | Question | Setting and design | What it already shows | Overlap with the idea | What remains new |
|---|---|---|---|---|---|---|
| `read` (journal version): Author A and Author B (20XX, journal, DOI) | other field journal | Does X raise Y? | US, 2000 to 2015, cross-sectional | X associated with Y (Table 3, columns 1 to 2) | Same construct and outcome | A shock to X; a mechanism test |

This row is invented to show the format. Real rows must be verified papers.
