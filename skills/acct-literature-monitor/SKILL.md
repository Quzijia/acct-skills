---
name: acct-literature-monitor
description: "Track new accounting research: recent and forthcoming papers in TAR, JAR, JAE and related journals, new SSRN and NBER working papers, conference programs, and papers citing the exemplar set. Use for 文献追踪, 最新研究, 新论文监控, 选题撞车检查, 文獻追蹤, 最新研究, 新論文監控, 選題撞車檢查, 'what is new in my area', 'has anyone done this recently', weekly or monthly digests, and recurring novelty watch. Gives dated evidence and changes since the previous scan. A one-off related-work search belongs to acct-literature-searcher; judging an idea belongs to acct-idea-reviewer."
---

# Accounting Literature Monitor

## Preflight

Apply `../acct-common/SKILL.md` first. Read `../acct-common/references/research-scope.md` for the area, data, exclusions and cluster priority, then `../profile/field-profile.md` if it exists, and apply them without asking. Follow `../acct-common/references/evidence-and-privacy.md` before putting any of the owner's unpublished ideas into a search query: search on public topic terms, never on identifying detail.

## Core rule

Report what is new, with dates and sources, and say what it means for the owner's ideas. Do not exaggerate a threat, and do not dismiss real overlap. An empty scan is not proof that an idea is new. Never invent a paper, author, journal status or finding. If only the abstract was read, say so.

Every finding carries one signal:

- `RELAX`: no material overlap in the scanned window.
- `RESEARCH`: partial overlap; a specific distinction needs checking.
- `FOLLOW-UP`: substantial overlap; a decision about the idea is needed.

A signal describes the finding. It does not start another skill by itself. For `RESEARCH` and `FOLLOW-UP`, record the lead reason and whether the paper could remove the idea's increment: only a paper that may answer the same question is an unresolved overlap for the reviewer; one sharing only a shock or data set is a design lead. When no idea is under watch (for example in `cited-by-watch`), grade overlap against the tracked paper's question and the scope's clusters, and say so; a paper read by title only is `not graded`.

## Modes

- `journal-watch`: new issues, early-view and forthcoming lists of the target journals.
- `working-paper-watch`: new SSRN, NBER and university working papers in the owner's clusters.
- `cited-by-watch`: new papers that cite the exemplar cards in `../exemplars/cards/`.
- `conference-watch`: programs of major accounting conferences.
- `novelty-check`: compare one idea card with recent work and grade the overlap.
- `trend-scouting`: what is growing, what is crowded, what new data or shocks have appeared.
- `author-tracking`: new work by named authors on the watchlist.
- `digest`: a dated report combining the modes above, saved to the project.

## Workflow

1. Load `references/monitoring-workflow.md` and `references/sources.md`. Run the access check in `../acct-common/references/paper-access.md` and state the access level in the report. Without a shell, the same lookups are opened with the page-fetch tool or handed to the owner.
2. Read `references/watchlist.md` for clusters, keywords, tracked papers and authors; if `../profile/watchlist.local.md` exists (the owner's private list, never committed), read it too and let it govern. If a request names a topic not on the list, add it in public terms.
3. Fix the time window with explicit dates. Check today's date; do not assume it. Default windows: 30 days for a digest, 12 months for a novelty check or a cited-by watch, since the last report for a recurring scan.
4. Read `../monitor/seen.md` (the `skills/monitor/` folder at the repository root; git-ignored, start it from `../monitor/seen.template.md`) if it exists, so that a paper already reported is not presented as new. Distinguish a new paper from a new version or a publication of an earlier working paper.
5. Run the chosen modes. Screen by title and abstract. Before grading overlap as high, read the part of the paper that states the question, setting and design. If the full text cannot be retrieved, grade the overlap as provisional and name what could not be checked.
6. Classify each relevant paper on the six axes in the workflow file and assign a signal.
7. Report with `references/report-template.md`, or in the shorter form the owner asks for.
8. Always (this skill is the exception to the save-only-when-asked rule) update `../monitor/seen.md` with every reported paper, noting a status change such as working paper to published in the status column with its date, and save the report under `../monitor/reports/` as `YYYY-MM-DD-<mode>-<cluster>.md`.
9. List papers worth a full exemplar card, with links, so the owner can download the PDFs into `../exemplars/inbox/`.

## Links to the other skills

- Findings that bear on an idea's novelty go to `acct-idea-reviewer` as evidence, with the coverage stated.
- New shocks, data sets, measures and open questions go to `acct-idea-optimizer` as inputs to `../acct-idea-optimizer/references/idea-sources.md`.
- A cluster that needs deep retrieval goes to `acct-literature-searcher` with the exact unresolved question. Boundary: the searcher does one-off retrieval for a question; the monitor tracks change over time.

## Recurring use

A digest format is not a schedule. Say that monitoring is "ongoing" only if a scheduled job actually exists. Otherwise tell the owner that each scan runs when they ask for it, and suggest a rhythm (monthly digest; novelty check before investing serious time in any idea; cited-by watch each quarter).

## References

- `references/monitoring-workflow.md`: steps, overlap axes and grading.
- `references/sources.md`: where to look and what each source can and cannot give.
- `references/watchlist.md`: the owner's clusters, keywords, tracked papers and authors.
- `references/report-template.md`: the report format.
- `../acct-common/references/paper-access.md`: access levels, sources by level, optional connectors.
