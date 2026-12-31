---
name: acct-literature-searcher
description: "Find the closest accounting papers to a research idea and report what each already shows: TAR, JAR and JAE published and forthcoming articles, SSRN working papers, accounting conference programmes and Google Scholar forward citations. Use for 'has this been done', 'find related papers', 'closest work', 'is this idea new', 'literature search', 文献检索, 查重, 撞车没有, 选题撞车检查, 有没有人做过, 找相关文献, 相关研究, 这个想法新不新, 文獻檢索, 查重, 撞車沒有, 選題撞車檢查, 有沒有人做過, 找相關文獻, 相關研究, 這個想法新不新. A one-off search with no date window: it reaches direct precedents of any year. Reports overlap honestly; does not judge or rewrite the idea; changes since an earlier scan belong to acct-literature-monitor."
---

# Accounting Literature Searcher

Find the three to ten papers closest to an idea, read the part of each that
matters, and say what each already shows and what remains new. A forthcoming
or working paper that answers the question is a finding, and must be
reported even when unwelcome.

**Which skill.** "Has this been done", "is this idea new", 撞车没有, 查重 and
有没有人做过 belong here whatever else the request says: the search has no
date window and must reach a direct precedent of any year (a year the
researcher names only filters this one search). "What changed since last
time", "anything new in the last N months" and a continuing watch belong to
`acct-literature-monitor`.

## Before searching

1. Read `../acct-common/SKILL.md` (and the scope it names),
   `../acct-common/references/evidence-and-privacy.md` and
   `../acct-common/references/paper-access.md`; load
   `../profile/field-profile.md` if it exists (search clusters, journals).
2. Take the idea from the conversation or an idea card. Extract its public
   parts: the construct, the outcome, the setting or rule (by its public
   name), the data source and the design.
3. Write public-safe query clusters from those parts. Never paste the owner's
   idea wording or title into a query.

## Workflow

0. **Access.** Run the access check in
   `../acct-common/references/paper-access.md` and state the access level
   (A to D) in the coverage block. The steps below hold at every level;
   only the route and the labels change.
1. **Search** the sources in `references/search-sources.md`, closest first:
   the three journals' published and forthcoming lists, SSRN, recent
   conference programmes, then forward citations of the closest known paper.
   Record each query. For an idea set in China, or when a close paper is,
   also search the Chinese-language journals (section 3 of the access
   file) or write "Chinese-language journals not searched".
2. **Screen** by title and abstract. Keep a candidate when it shares two of
   question, construct, setting or design with the idea. Also keep a paper
   that asks the same research question in any setting or method, and one
   that uses the same scarce institutional shock (a design lead; sharing a
   shock alone is not duplication).
3. **Read** the research question, setting, design and main result of each
   kept candidate. When the publisher or SSRN page refuses access, first
   match the paper to an open version (SSRN record, NBER, repository,
   author page) as in `references/search-sources.md` section 2a. With a
   shell, `python scripts/open_version.py --doi {DOI}` does the lookups;
   without one, open the same addresses with the page-fetch tool or hand
   them to the owner.
   If only the abstract can be reached, keep the paper in
   the table marked `abstract only` with provisional overlap; a title alone
   stays an unread lead. When a complete abstract itself states the same
   question, setting, design and result, mark the overlap `probably
   answered (from abstract; confirm by reading)`.
4. **Fill** the table in `references/closest-work-table.md`, with the
   outlet tier in every row. Separate what the paper shows from your
   inference about overlap. Where a paper reports both its own before/after
   change and an effect relative to a comparison group, give both and say
   which one the idea asks about.
5. **Stop** when the query clusters are covered and two further queries add
   no new close paper. Broaden only for a named gap (for example, "no
   search yet of conference programmes").
6. **Label coverage** as `searched`, `partly searched`, `supplied-only` or
   `unsearched`, and list what was not searched.

## Output

In this order:

1. **The papers that could overturn the idea, first:** the one or two most
   likely to, each with the exact location when read (section, table,
   panel, column), what it shows there, the difference that remains, and
   what to do next (for example "pause data collection; read Table 5
   first"). A `probably answered (from abstract; confirm by reading)` paper
   goes here with the instruction to pause data collection until it is
   read. If no paper threatens the idea, say so in one sentence.
2. **Verdict on overlap in one paragraph:** is the question already
   answered, partly answered, or open, and by which paper.
3. **Closest-work table.**
4. **What remains new:** the specific question, setting, design or
   mechanism no paper read covers.
5. **Coverage, after everything else:** label, sources searched, queries
   used, unread leads, and any unresolved overlap with the next source to
   read. The search log never comes before item 1.

Hand the result to `acct-idea-optimizer` or `acct-idea-reviewer` when they
asked for it. Do not score the idea or rewrite it.

Boundary with `acct-literature-monitor`: this skill does one-off retrieval
for a question; the monitor tracks change over time and looks only at its
window. Take a cluster from the monitor when it needs deep retrieval, and
pass an idea to the monitor's watchlist (in public terms) when the
researcher wants it watched.

## References

- `references/search-sources.md`: where to search and what each source can establish.
- `../acct-common/references/paper-access.md`: access levels, sources by level, optional connectors.
- `references/closest-work-table.md`: the table, how to fill it, and the coverage block.
