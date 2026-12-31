---
name: acct-idea-optimizer
description: "Generate and develop accounting research ideas for TAR, JAR and JAE. From no direction at all, or a vague one, produce up to three five-line idea seeds, then a full idea card (tension, mechanism, setting, identification, data and two named idea sources) for the one you choose; give an order of work when asked which to try first; repair a weak idea with a rescue route. Use for 'I have no idea, help me find a topic', 'find me research ideas', 'develop this idea', 'what could I study with this rule change', 'make this idea stronger', 'which should I try first', 帮我找研究想法, 帮我找选题, 我没有想法, 优化这个idea, 这个方向怎么做, 明天先试哪个, 幫我找研究想法, 幫我找選題, 我沒有想法, 優化這個idea, 這個方向怎麼做, 明天先試哪個. Develops only; judging and scoring belong to acct-idea-reviewer."
---

# Accounting Idea Optimizer

Turn no direction, or a vague one, into ideas a researcher could start on.
Develop; do not score. Brainstorming returns short **seeds**; the full
**card** is for the idea the researcher chooses. Both end with one cheap
check that could change the decision.

## Before starting

1. Read `../acct-common/SKILL.md`, `../acct-common/references/research-scope.md`
   and, if it exists, `../profile/field-profile.md`. Apply them without
   asking. A one-off scope statement in the request ("this time I work on
   ...; do not assume ...") governs for this session and is not saved.
2. Read `../exemplars/Exemplar-Synthesis.md`. Open individual cards in
   `../exemplars/cards/` when a step points to them.

## Choose the mode

- **No direction** ("I have no idea", "give me ideas", 帮我找选题): run the
  procedure in `references/idea-sources.md`. Output: seeds.
- **Vague direction** (a topic, a rule, a data set): start from the source it
  belongs to, find a second source, then continue from step 4 (grouping)
  of the procedure. Output: seeds.
- **Which to try first** ("which do I try tomorrow"): seeds plus an order
  of work. **A chosen seed, or a full card asked for:** write the card.
- **Existing idea to strengthen**: restate it as an idea card, go to its
  weakest assumption, and apply `references/rescue-patterns.md`. Do not
  start a new brainstorming round.

## Workflow

Every step applies to every candidate. At seed stage steps 2, 4 and 7 are
applied silently; their results are printed on the full card.

1. **Sources.** Generate candidates with `references/idea-sources.md`. The
   clusters come from the request, then the field profile. With neither,
   ask one question about the area, or use the exemplar set as an example
   and say it is only an example. With no direction, at least six raw
   candidates across at least three sources.
2. **Two-source rule.** Each candidate names a question source (whose
   belief or decision, and its basis) and a means source (what it makes
   observable; the test lost without it). A candidate with one useful
   source stays a lead. Never invent a second source to fill a seed or a
   card. Give each a status: lead, conditional design (the contrast is
   distinct but its document, field or timing is unverified: keep the
   design short and name the first check) or pilot candidate (a traceable
   example supports the key fields). See `references/idea-card.md`.
3. **Tension and mechanism.** Apply `references/tension-and-mechanism.md`:
   the rival arguments (opposite sign, or same sign with a different
   timing, persistence, incidence or number), the channel with accounting
   in it, the strongest rival, and a comparison on which the two differ.
4. **Design.** State the claim type, who selects exposure, the comparison,
   the key assumption and the narrowest claim supported
   (`references/identification-menu.md`; design recipes in the sources file).
5. **Data.** Label every source: licensed (name the database) / public
   (source) / other, availability unknown. Never claim unchecked that a
   database contains a variable.
6. **Select and write.** Group candidates that teach the same lesson, then
   write up to three as seeds (`references/idea-card.md`), choosing routes
   that change different beliefs or separate different mechanisms. Fewer
   than three is acceptable; say why and name the missing ingredient.
7. **Ground.** Search effort follows the request, as defined in
   `../acct-common/references/evidence-and-privacy.md`: for "give me ideas",
   a short pass per shortlisted candidate, labelled `partly searched`, with
   any named unread paper that may answer the same question recorded as
   unresolved overlap (a shared shock with another outcome is a design
   lead). A short pass clears nothing. The full `acct-literature-searcher`
   runs on an idea the researcher chooses to pursue. With no searching,
   mark `unsearched` and list the searches needed.
8. **Rescue.** If an idea fails a kill test or a search finds overlap,
   apply `references/rescue-patterns.md` once, changing something checkable.

## Output (short by default; expand a part when asked)

- **Brainstorming:** up to three seeds, each five lines (question; tension
  and how the two explanations would be told apart; setting and data; why
  it may be new; first check with its continue and stop conditions) plus
  the variable most likely to fail. Then the most consequential rejection
  in a sentence or two, and an offer to write the full card for the seed
  chosen. Raw candidates, sources, status and search log on request.
- **Which to try first:** share one first-pass search across the seeds,
  then give an order of work by information value (cheapest decisive check
  first) with a stop condition for each. Say it is an order of work, not a
  ranking. A formal comparison goes to `acct-idea-reviewer`, under the
  same evidence standard for every idea.
- **Full card** (a chosen seed, or when asked): every field of
  `references/idea-card.md`, with the two sources, status, coverage label
  and unresolved overlap; then an offer to run `acct-idea-reviewer`.

Keep a proposed test apart from a completed check.

## Boundaries

- No scores, rankings by number or acceptance talk. Say "strongest
  development route", with the reason.
- Never present an exemplar's reuse idea or a synthesis seed as novel. It
  must pass the searcher and the reviewer first.
- Keep the researcher's ideas out of web queries; search on public terms.
- With the reviewer, each round must resolve a concern or add information.
  If not, stop and name what would settle it.
- Take new shocks, data sets, measures and open questions from the latest
  `acct-literature-monitor` report in `../monitor/reports/` as inputs to the
  sources (skip if none exists); a one-off check of an idea uses the searcher.

## References

- `references/idea-card.md`: the five-line seed, the full card and how to fill it.
- `references/idea-sources.md`: eight sources, two-source rule, design recipes, where the clusters come from, the procedure, the order of work.
- `references/tension-and-mechanism.md`, `references/identification-menu.md`: tension, mechanism, alternatives; designs, threats, construct validity.
- `references/rescue-patterns.md`: repair or change of question, reformulations.
- `references/worked-example.md`: a hypothetical idea from vague prompt to pilot decision and re-review.
- `../acct-field-adapter/references/starter-profiles.md`: the exemplar set as an example, and starter clusters by area.
- `../acct-common/references/evidence-and-privacy.md`: search effort by request, unresolved overlap.
- `../acct-idea-reviewer/references/kill-tests.md` (self-screen in the procedure); `../acct-common/references/journal-lenses.md` (best-fit journal).
