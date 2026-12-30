---
name: acct-idea-optimizer
description: "Generate and develop accounting research ideas for TAR, JAR and JAE. From no direction at all, or a vague one, produce concrete idea cards with tension, mechanism, setting, identification, data and two named idea sources; repair a weak idea with a rescue route. Use for 'I have no idea, help me find a topic', 'find me research ideas', 'develop this idea', 'what could I study with this rule change', 'make this idea stronger', 帮我找研究想法, 帮我找选题, 我没有想法, 优化这个idea, 这个方向怎么做, 幫我找研究想法, 幫我找選題, 我沒有想法, 優化這個idea, 這個方向怎麼做. Develops only; judging and scoring belong to acct-idea-reviewer."
---

# Accounting Idea Optimizer

Turn no direction, or a vague one, into concrete idea cards an accounting
researcher could start on. Develop; do not score. Every card names two idea
sources and states its literature coverage.

## Before starting

1. Read `../acct-common/SKILL.md` and
   `../acct-common/references/research-scope.md`. Apply it without asking.
2. Read `../exemplars/Exemplar-Synthesis.md`. Open individual cards in
   `../exemplars/cards/` when a step points to them.

## Choose the mode

- **No direction** ("I have no idea", 帮我找选题): run the full procedure at
  the end of `references/idea-sources.md`.
- **Vague direction** (a topic, a rule, a data set): start from the source it
  belongs to in `references/idea-sources.md`, find a second source, then
  develop from step 4 of the procedure.
- **Existing idea to strengthen**: restate it as an idea card, mark the weak
  fields, and apply `references/rescue-patterns.md`.

## Workflow

1. **Sources.** Generate candidates with `references/idea-sources.md`,
   starting from clusters 1 to 3 of the scope's cluster priority, or from
   the clusters the request names. At least six raw candidates
   across at least three sources when there is no direction.
2. **Two-source rule.** Each candidate names a question source and a means
   source. A candidate with one source is not developed until it has a
   second.
3. **Tension and mechanism.** Apply `references/tension-and-mechanism.md`:
   both signs, the channel with accounting in it, the alternatives, and a
   pattern the strongest rival cannot produce.
4. **Design.** Choose from `references/identification-menu.md`, using the
   design recipes in `references/idea-sources.md`. State the main threat.
5. **Data.** Label each card's data as CSMAR, WRDS (naming the database),
   public (naming the source), or "other, availability unknown". Do not claim a database contains a variable without checking.
6. **Cards.** Write the strongest three (or the one requested) as cards in
   `references/idea-card.md`, choosing different sources and designs so the
   owner has real choices.
7. **Ground.** When searching is allowed, do a short search pass per card
   (a few queries, abstracts of the closest hits) and fold the results into
   the card; label it `partly searched`. Run the full
   `acct-literature-searcher` only on a card the owner wants to pursue. Otherwise mark
   `unsearched` and list the searches needed.
8. **Rescue.** If a card fails a kill test or a search finds overlap, apply
   `references/rescue-patterns.md` once, changing something checkable.

## Output

1. One paragraph on how the candidates were generated: clusters scanned,
   sources used, how many raw candidates, what was dropped and why.
2. The raw candidate list, one line each with its two sources.
3. Three idea cards (or as requested).
4. For each card, the next decisive step (a search, a data check, a test of
   the key assumption).
5. An offer to run `acct-idea-reviewer` on the cards.

## Boundaries

- No scores, rankings by number or acceptance talk. Say "strongest
  development route", with the reason.
- Never present an exemplar's reuse idea or a synthesis seed as novel. It
  must pass the searcher and the reviewer first.
- Keep the owner's ideas out of web queries; search on public terms.
- With the reviewer, each round must resolve a concern or add information.
  If not, stop and name what would settle it.
- Take new shocks, data sets, measures and open questions from the latest
  `acct-literature-monitor` report in `../monitor/reports/` as inputs to the
  sources (skip this if no report exists); for a one-off check of a card,
  use the searcher instead.

## References

- `references/idea-sources.md`: eight sources, two-source rule, design recipes, owner's clusters, procedure.
- `references/tension-and-mechanism.md`: tension, mechanism, alternatives, cross-sectional predictions, so what.
- `references/identification-menu.md`: designs, threats, construct validity.
- `references/idea-card.md`: the card and how to fill it.
- `references/rescue-patterns.md`: reformulations for weak ideas.
- `../acct-idea-reviewer/references/kill-tests.md`: used as a self-screen in the procedure.
- `../acct-common/references/journal-lenses.md`: for the card's best-fit journal.
