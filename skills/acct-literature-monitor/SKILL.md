---
name: acct-literature-monitor
description: "Track new accounting research: recent and forthcoming papers in TAR, JAR, JAE and related journals, new SSRN and NBER working papers, conference programs, and papers citing the exemplar set. Use for 文献追踪, 最新研究, 新论文监控, 近三个月有新进展吗, 上次以来有什么变化, 持续跟踪, 文獻追蹤, 最新研究, 新論文監控, 近三個月有新進展嗎, 上次以來有什麼變化, 持續跟蹤, 'what is new in my area', 'what changed since last time', 'anything new in the last three months', weekly or monthly digests, and a continuing watch on an idea. Gives dated evidence and changes since the previous scan, inside a stated date window. Whether an idea has been done at all (any year) belongs to acct-literature-searcher; judging an idea belongs to acct-idea-reviewer."
---

# Accounting Literature Monitor

## Preflight

Apply `../acct-common/SKILL.md` first. Read `../acct-common/references/research-scope.md` for the area, data, exclusions and cluster priority, then `../profile/field-profile.md` if it exists, and apply them without asking. Follow `../acct-common/references/evidence-and-privacy.md` before putting any of the owner's unpublished ideas into a search query: search on public topic terms, never on identifying detail.

## Which skill

This skill answers "what changed since last time", "anything new in the last N months" and a continuing watch. "Has this been done", "is this idea new", 撞车没有, 查重 and 有没有人做过 go to `acct-literature-searcher`, whatever else the request says: that search has no date window, and a direct precedent can be older than any window used here. A `novelty-check` looks only at its stated window and says in its first lines that older precedents need the searcher.

## Core rule

Report what is new, with dates and sources, and say what it means for the owner's ideas. Do not exaggerate a threat, and do not dismiss real overlap. An empty scan is not proof that an idea is new. Never invent a paper, author, journal status or finding. If only the abstract was read, say so.

Every finding carries one signal:

- `RELAX`: no material overlap in the scanned window.
- `RESEARCH`: partial overlap; a specific distinction needs checking.
- `FOLLOW-UP`: substantial overlap; a decision about the idea is needed.

A signal describes the finding. It does not start another skill by itself. For each `RESEARCH` and `FOLLOW-UP` item record two separate things: the alert level, and `could answer the same question: yes / no / unknown` with the reason. The second is judged from the paper's question and outcome, never derived from the first. Only an item that could remove the idea's increment and has not been read in the relevant part goes to the reviewer as unresolved overlap; a paper read and found to duplicate the idea is reported as a K7 finding; the same shock with a different outcome is a design lead and never triggers `needs-literature-search` by itself (`references/monitoring-workflow.md`, section 4). When no idea is under watch (for example in `cited-by-watch`), grade overlap against the tracked paper's question and the scope's clusters, and say so; a paper read by title only is `not graded`.

## Modes

- `journal-watch`: new issues, early-view and forthcoming lists of the target journals.
- `working-paper-watch`: new SSRN, NBER and university working papers in the scope's or the profile's clusters.
- `cited-by-watch`: new papers that cite the exemplar cards in `../exemplars/cards/`.
- `conference-watch`: programs of major accounting conferences.
- `novelty-check`: compare one idea card with work that appeared in the stated window and grade the overlap; not a search for older precedents.
- `trend-scouting`: what is growing, what is crowded, what new data or shocks have appeared.
- `author-tracking`: new work by named authors on the watchlist.
- `digest`: a dated report combining the modes above, saved to the project.

## Workflow

1. Load `references/monitoring-workflow.md` and `references/sources.md`. Run the access check in `../acct-common/references/paper-access.md` and state the access level in the report. Without a shell, the same lookups are opened with the page-fetch tool or handed to the owner.
2. Read `references/watchlist.md` for clusters, keywords, tracked papers and authors; if `../profile/watchlist.local.md` exists (the owner's private list, never committed), read it too and let it govern. If a request names a topic not on the list, add it in public terms.
3. Fix the time window with explicit dates. Check today's date; do not assume it. Default windows: 30 days for a digest, 12 months for a novelty check or a cited-by watch, since the last report for a recurring scan.
4. Read `../monitor/seen.md` (the `skills/monitor/` folder at the repository root; git-ignored, start it from `../monitor/seen.template.md`) if it exists, so that a paper already reported is not presented as new. The ledger and the reports key each work by its full set of identifiers (journal DOI, SSRN DOI, arXiv id, OpenAlex id): two records are the same work when their sets intersect and the authors agree; a title match alone is a candidate to check. Distinguish a new paper from a new version or a publication of an earlier working paper.
5. Run the chosen modes. Screen by title and abstract. Before grading overlap as high, read the part of the paper that states the question, setting and design. If the full text cannot be retrieved, grade the overlap as provisional and name what could not be checked.
6. Classify each relevant paper on the six axes in the workflow file and assign a signal.
7. Report with `references/report-template.md`, or in the shorter form the owner asks for.
8. Always (this skill is the exception to the save-only-when-asked rule) update `../monitor/seen.md` with every reported paper, noting a status change such as working paper to published in the status column with its date, and save the report under `../monitor/reports/` as `YYYY-MM-DD-<mode>-<cluster>.md`. When nothing can be saved (a read-only plugin, a web chat, or the researcher says not to save), give this session's result and the portable record in `references/report-template.md` (scan date, window, sources, every item with all its identifiers) to paste back next time. Never promise to remember a scan.
9. List papers worth a full exemplar card, with links, so the owner can download the PDFs into `../exemplars/inbox/`.

## Links to the other skills

- Findings that bear on an idea's novelty go to `acct-idea-reviewer` as evidence, with the window and coverage stated: unread items marked `could answer the same question: yes` or `unknown` as unresolved overlap, a read duplicate as a K7 finding, design leads as leads.
- New shocks, data sets, measures and open questions go to `acct-idea-optimizer` as inputs to `../acct-idea-optimizer/references/idea-sources.md`.
- A cluster that needs deep retrieval goes to `acct-literature-searcher` with the exact unresolved question. Boundary: the searcher does one-off retrieval for a question, in any year; the monitor tracks change over time inside its window.

## Recurring use

A digest format is not a schedule. Say that monitoring is "ongoing" only if a scheduled job actually exists. Otherwise tell the owner that each scan runs when they ask for it, and suggest a rhythm (monthly digest; novelty check before investing serious time in any idea; cited-by watch each quarter).

## References

- `references/monitoring-workflow.md`: steps, overlap axes and grading.
- `references/sources.md`: where to look and what each source can and cannot give.
- `references/watchlist.md`: the scope's or the profile's clusters, keywords, tracked papers and authors.
- `references/report-template.md`: the report format.
- `../acct-common/references/paper-access.md`: access levels, sources by level, optional connectors.
