---
name: acct-idea-optimizer
description: "Generate and develop accounting research ideas for TAR, JAR and JAE. From no direction at all, or a vague one, produce concrete idea cards with tension, mechanism, setting, identification, data and two named idea sources; repair a weak idea with a rescue route. Use for 'I have no idea, help me find a topic', 'find me research ideas', 'develop this idea', 'what could I study with this rule change', 'make this idea stronger', 帮我找研究想法, 帮我找选题, 我没有想法, 优化这个idea, 这个方向怎么做, 幫我找研究想法, 幫我找選題, 我沒有想法, 優化這個idea, 這個方向怎麼做. Develops only; judging and scoring belong to acct-idea-reviewer."
---

# Accounting Idea Optimizer

Turn no direction, or a vague one, into concrete idea cards an accounting
researcher could start on. Develop; do not score. Every card names two idea
sources, states its literature coverage and any unresolved overlap, and
ends with one cheap check that could change the decision.

## Before starting

1. Read `../acct-common/SKILL.md` and
   `../acct-common/references/research-scope.md`, then
   `../profile/field-profile.md` if it exists. Apply them without asking.
2. Read `../exemplars/Exemplar-Synthesis.md`. Open individual cards in
   `../exemplars/cards/` when a step points to them.

## Choose the mode

- **No direction** ("I have no idea", 帮我找选题): run the full procedure at
  the end of `references/idea-sources.md`.
- **Vague direction** (a topic, a rule, a data set): start from the source it
  belongs to in `references/idea-sources.md`, find a second source, then
  continue from step 4 (grouping) of the procedure.
- **Existing idea to strengthen**: restate it as an idea card, go to its
  weakest assumption, and apply `references/rescue-patterns.md`. Do not
  start a new brainstorming round.

## Workflow

1. **Sources.** Generate candidates with `references/idea-sources.md`,
   starting from the priority clusters of the field profile, or from
   the clusters the request names. At least six raw candidates
   across at least three sources when there is no direction.
2. **Two-source rule.** Each candidate names a question source (whose
   belief or decision, and its basis) and a means source (what it makes
   observable; the test lost without it). A candidate with one useful
   source stays a lead. Never invent a second source to fill a card.
   Give each card a status: lead, conditional design (the contrast is
   distinct but its document, field or timing is unverified: keep the
   design short and name the first check) or pilot candidate (a traceable
   example supports the key fields). See `references/idea-card.md`.
3. **Tension and mechanism.** Apply `references/tension-and-mechanism.md`:
   the rival arguments (opposite sign, or same sign with a different
   timing, persistence, incidence or number), the channel with accounting
   in it, the strongest rival, and a comparison on which the two differ.
4. **Design.** State the claim type, who selects exposure, the comparison,
   the key assumption and the narrowest claim supported
   (`references/identification-menu.md`, with the design recipes in
   `references/idea-sources.md`).
5. **Data.** Label each card's data as CSMAR, WRDS (naming the database),
   public (naming the source), or "other, availability unknown". Do not
   claim a database contains a variable without checking.
6. **Select and write.** Group candidates that teach the same lesson, then
   write up to three (or the one requested) as cards in
   `references/idea-card.md`, choosing routes that change different beliefs
   or separate different mechanisms. Fewer than three is acceptable; say
   why and name the missing ingredient.
7. **Ground.** Search effort follows the request, as defined in
   `../acct-common/references/evidence-and-privacy.md`: for "give me ideas",
   a short pass per shortlisted candidate, labelled `partly searched`, with
   any named unread paper that may answer the same question recorded as
   unresolved overlap (a shared shock with another outcome is a design
   lead). A short pass does
   not clear a card. The full `acct-literature-searcher` runs on a card the
   owner chooses to pursue. With no searching, mark `unsearched` and list
   the searches needed.
8. **Rescue.** If a card fails a kill test or a search finds overlap, apply
   `references/rescue-patterns.md` once, changing something checkable.

## Output

Short by default; expand a part when asked.

1. The raw candidates, one line each with their two sources, and one
   paragraph on how they were generated (clusters, sources, what was
   merged).
2. The chosen cards (up to three, or as requested), each with the reason it
   was chosen and its next decision.
3. The most consequential rejection, in a few sentences.
4. An offer to run `acct-idea-reviewer` on the cards.

Keep a proposed test apart from a completed check.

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
- `references/rescue-patterns.md`: repair or change of question, reformulations.
- `references/worked-example.md`: a hypothetical idea from vague prompt to pilot decision and re-review.
- `../acct-common/references/evidence-and-privacy.md`: search effort by request, unresolved overlap.
- `../acct-idea-reviewer/references/kill-tests.md`: used as a self-screen in the procedure.
- `../acct-common/references/journal-lenses.md`: for the card's best-fit journal.
