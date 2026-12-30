---
name: acct-literature-searcher
description: "Find the closest accounting papers to a research idea and report what each already shows: TAR, JAR and JAE published and forthcoming articles, SSRN working papers, accounting conference programmes and Google Scholar forward citations. Use for 'has this been done', 'find related papers', 'closest work', 'is this idea new', 'literature search', 文献检索, 有没有人做过, 找相关文献, 相关研究, 这个想法新不新, 文獻檢索, 有沒有人做過, 找相關文獻, 相關研究, 這個想法新不新. Reports overlap honestly; does not judge or rewrite the idea."
---

# Accounting Literature Searcher

Find the three to ten papers closest to an idea, read the part of each that
matters, and say what each already shows and what remains new. A forthcoming
or working paper that answers the question is a finding, and must be
reported even when unwelcome.

## Before searching

1. Read `../acct-common/SKILL.md` and
   `../acct-common/references/evidence-and-privacy.md`.
2. Take the idea from the conversation or an idea card. Extract its public
   parts: the construct, the outcome, the setting or rule (by its public
   name), the data source and the design.
3. Write public-safe query clusters from those parts. Never paste the owner's
   idea wording or title into a query.

## Workflow

1. **Search** the sources in `references/search-sources.md`, closest first:
   the three journals' published and forthcoming lists, SSRN, recent
   conference programmes, then forward citations of the closest known paper.
   Record each query.
2. **Screen** by title and abstract. Keep a candidate when it shares two of
   question, construct, setting or design with the idea. Also keep a paper
   that asks the same research question in any setting or method, and one
   that uses the same scarce institutional shock (a design lead; sharing a
   shock alone is not duplication).
3. **Read** the research question, setting, design and main result of each
   kept candidate. When the publisher or SSRN page refuses access, first
   match the paper to an open version (SSRN record, NBER, repository,
   author page) as in `references/search-sources.md` section 2a; run
   `python scripts/open_version.py --doi {DOI}` or `--title "{title}"`.
   If only the abstract can be reached, keep the paper in
   the table marked `abstract only` with provisional overlap; a title alone
   stays an unread lead.
4. **Fill** the table in `references/closest-work-table.md`. Separate what
   the paper shows from your inference about overlap.
5. **Stop** when the query clusters are covered and two further queries add
   no new close paper. Broaden only for a named gap (for example, "no
   search yet of conference programmes").
6. **Label coverage** as `searched`, `partly searched`, `supplied-only` or
   `unsearched`, and list what was not searched.

## Output

In this order:

1. **Verdict on overlap in one paragraph:** is the question already
   answered, partly answered, or open, and by which paper.
2. **Closest-work table.**
3. **Papers that hurt:** any paper that answers the question or takes the
   best design, stated plainly, including `abstract only` papers that
   appear to, labelled as such.
4. **What remains new:** the specific question, setting, design or
   mechanism no paper read covers.
5. **Coverage:** label, sources searched, queries used, unread leads, and
   any unresolved overlap with the next source to read.

Hand the result to `acct-idea-optimizer` or `acct-idea-reviewer` when they
asked for it. Do not score the idea or rewrite it.

Boundary with `acct-literature-monitor`: this skill does one-off retrieval
for a question; the monitor tracks change over time. Take a cluster from the
monitor when it needs deep retrieval, and pass an idea to the monitor's
watchlist (in public terms) when the owner wants it watched.

## References

- `references/search-sources.md`: where to search and what each source can establish.
- `references/closest-work-table.md`: the table, how to fill it, and the coverage block.
