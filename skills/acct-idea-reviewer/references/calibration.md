# Calibration

How the weighted score becomes a verdict. A verdict is advice about whether to
invest further work. It is **not** a prediction of acceptance, and must never
be stated as a probability.

## Two values, reported separately

- **Band:** what the weighted score alone says (table below).
- **Final verdict:** what the decision order below returns. It equals the
  band unless a step replaces it. When they differ, report both and the step
  that made the difference.

## Bands

For a weighted score with assessed coverage of at least 70. Each band
includes its lower bound.

| Weighted score | Band | Meaning |
|---|---|---|
| 4.30 and above | `develop` | Worth investing in now; refine the named concerns along the way. |
| 3.70 to 4.29 | `revise` | Promising; resolve the named concern before investing heavily. |
| 3.00 to 3.69 | `pivot-with-rescue-route` | Keep the useful ingredient; change the weak part. Name the rescue route. |
| below 3.00 | `reformulate` or `abandon` | See the rule below. |

Always report the band, even when another verdict replaces it. The one
exception is an out-of-scope idea (K11), which gets no scores, no band and
no verdict.

## Decision order

Apply the steps in order. The first step that settles the verdict ends the
sequence; later steps still inform the report.

1. **Scope.** Apply K11 first. An out-of-scope idea is unscored and
   unranked.
2. **Demonstrated flaw.** If a decisive flaw (list below) is demonstrated,
   state the concern ID and the evidence. If a specific repair preserves
   the question, describe it and continue with the band as a concern. If the
   original question cannot survive, apply "Reformulate or abandon",
   whatever the weighted score: `reformulate` when a rescue keeps the
   question, `abandon` when none does. A suspected flaw is never called
   decisive.
3. **Missing basis.** Return `incomplete: needs {missing fields}` when
   assessed coverage is below 70, **or** when the primary claim, the
   essential comparison or the basis of the main measure cannot be assessed,
   even with coverage above 70. Name the missing information. If literature
   is the only material gap, use step 4 instead. For an `incomplete` idea
   report the score on the assessed dimensions and the band it implies,
   both labelled provisional. A comparison that is named but has no
   design detail at all (no groups, timing or model) counts as not
   assessable.
4. **Overlap.** Apply "When `needs-literature-search` replaces the band".
   Reassess K7 and contribution whenever new evidence arrives.
5. **Readiness.** Applies to the `develop` band only; see "Readiness for
   `develop`".
6. **Report.** Show band, final verdict, confidence and development
   potential on separate lines. Give one next action with a stopping
   condition: what to check, what result means continue, what result means
   stop or change. No publication probabilities.

## When `needs-literature-search` replaces the band

Search effort and "unresolved overlap" are defined in
`../../acct-common/references/evidence-and-privacy.md`.

For any coverage short of `searched` (`unsearched`, `supplied-only` or
`partly searched`), ask two questions:

1. **Sensitivity.** Would moving the contribution score one level up or down
   change the band, or the ranking against another idea under review?
2. **Named gap.** Is there an unresolved overlap: a specific unread paper
   that could remove the contribution? A named literature that was not
   examined is handled by question 1 and reported in the same slot. This counts even when a one-level
   move leaves the band unchanged, because a paper that answers the question
   is a K7 matter, not a one-point matter.

If either holds, investigate the named gap through `acct-literature-searcher`
when searching is allowed, reusing verified work. If the gap is still
material afterwards, or searching is not allowed, return
`needs-literature-search`, with the provisional band, the unresolved
question and the next source to read. A partial search with no
decision-relevant gap does not trigger another search.

When contribution is at 5 or 1, only one move exists; use it. The upward
move is not tested when the contribution score rests on the idea's own
admission that the relation is known, or on background knowledge, or when
the weighted score is below 3.00: a search cannot rescue such an idea, so
it keeps its band verdict. In either direction, the move counts only if
the literature gap could cause it: when the contribution score is held
where it is by the design or the data, not by unread work, the band stands. `reformulate`
and `abandon` count as one band for this test. A demonstrated decisive flaw
takes precedence over `needs-literature-search`.

Report it as, for example, "`needs-literature-search` (band: `revise`,
provisional 4.10; unread: {paper or unexamined literature}; next:
{source})". While an unresolved overlap stands, the contribution score and
the band are provisional and are labelled so.

## Readiness for `develop`

A score in the `develop` band becomes the verdict `develop` only when all
three hold:

- a defensible incremental test against the closest work;
- a design suited to the primary claim (the claim table in `rubric.md`);
- a credible route to the data the main measure needs.

If a concrete unresolved concern blocks one of these, the final verdict is
`revise` when the repair is local (the question, mechanism and main data
stay; one design element, measure or comparison changes), or
`pivot-with-rescue-route` when the change is substantive (the question, the
claim type or the main data source must change). Name the concern ID and what would lift the
restriction. Report as, for example, "band `develop` (4.40); verdict
`revise` (readiness: C2, identification)".

**Trial flags (under evaluation, not yet a permanent cutoff).** A
contribution score below 4, or a claim-specific credibility score
(identification, or validation credibility for a measurement idea) below 4,
is flagged for explicit review before `develop`. `develop` may still be
given, with a written reason for the exception in the verdict paragraph. A
credible measurement idea is judged on its validation; it is not asked for
an unrelated natural experiment. See the revision log.

## Ranking several ideas

Rank only ideas that are comparable. Before sorting, compare which
dimensions were assessed, the critical gaps and the literature depth.

- Rank together only ideas with a final verdict from the bands and the same
  dimensions assessed. An idea with a whole dimension `not assessed` is not
  ranked beside a fully assessed one, even when both clear 70 coverage.
  When the missing dimension carries the primary claim (usually
  identification), the idea is `incomplete` under step 3.
- List `incomplete`, `needs-literature-search` and out-of-scope ideas
  separately, each with the cheapest step that would make it comparable.
- If a plausible one-level change in one score reverses the order of two
  ideas, report a tie and name the evidence that would decide it.
- Keep research quality and outlet fit visible separately: show the journal
  fit score beside the weighted score.
- When fewer than two ideas are comparable, say plainly that no ranking is
  possible yet. Then give, for each idea, the cheapest step that would make
  it comparable, and an order in which to do those steps, labelled as a
  suggested order of work and not as a ranking.
- Use the brief report for each idea when several are reviewed together,
  unless the owner asks for the detailed one.

## Reformulate or abandon

Below 3.00:

- `reformulate` when a rescue pattern
  (`../../acct-idea-optimizer/references/rescue-patterns.md`) keeps the
  **original question** and changes the weak part. The question is kept
  when the same driver and the same kind of outcome are studied; moving to
  a margin, subgroup or setting where the sign is open keeps it.
- `abandon` when development potential is low **and** every rescue that
  works would answer a different question. Name the ingredient worth keeping,
  if any, so the optimizer can start from it.

## Decisive flaws

A demonstrated decisive flaw overrides the average. State the concern ID and
why it decides. Decisive flaws:

- a verified paper, read in the relevant part, already answers the question
  (K7) and no incremental test remains;
- a documented confounding event that no available control group or placebo
  can separate (K6 without repair);
- the key construct cannot be measured with data that exist (K5 without
  repair);
- the mechanism contradicts the institutional facts.

Not decisive: missing results, an unsearched literature, a paper known only
by title or abstract, background knowledge not verified, a speculative
objection, an unspecified but fixable design element.

## Development potential

Report separately from the verdict:

- **High:** a specific repair preserves the central question.
- **Medium:** the best ingredient survives a substantial reformulation.
- **Low:** little remains after the strongest rescue route.

Potential is deliberately independent of the band: a weak current
formulation can have high potential when one specific repair would fix it.

## Confidence

| Condition met | Count |
|---|---|
| Literature coverage is `searched` | 1 |
| The idea specifies question, setting, design and data | 1 |
| The institutional facts that carry the design are verified, or the design rests on no rule or event | 1 |

Three: **high**. Two: **medium**. One or none: **low**. When the verdict
rests on a decisive flaw shown by a paper read in the relevant part, the
first condition counts as met for that finding even if the wider search is
partial. Using background
knowledge for an anchor or kill test lowers confidence by one level. A K6
judged `cannot judge` because a candidate confound could not be sourced also
lowers it by one level. Confidence is never a second score.

## Tier note

Contribution, not journal fit, separates "top three" from "fallback". An
idea can earn `develop` for a fallback outlet; say which tier the verdict
refers to when the two differ.

## Revision log

| Date | Change | Reason |
|---|---|---|
| 2026-12-30 | Initial bands from the source design. | Starting point. |
| 2026-12-30 | Bands unchanged. Defined "contribution decides" (one-level rule); thresholds include lower bound; whole-number scores; reformulate versus abandon tied to keeping the original question; confidence rule made explicit. | Evaluation run 1 (`../../../evaluation/results.md`) separated strong, tier and weak cases with the original bands, but the reviewer had to invent these rules to apply them. |
| 2026-12-30 | After run 2: K4 no longer fails two-sided ideas that name a belief a null would reject; K2 and fit define when accounting is central; identification 5 no longer requires a limits statement; importance 5 no longer requires a magnitude; validation-credibility anchors 1 to 4; one-level search rule edge cases; JAE fit capped at 4 until its page is read; seven calibration exemplars listed. Bands unchanged. | Run 2 separated groups again, but K4 penalised two strong cases for the two-sided argument the rubric rewards. |
| 2026-12-30 | After run 3: data cap limited to proprietary or hand-collected sources of unknown availability (public sources count as available); out-of-scope report form; "original question" defined; contribution 5 accepts a held belief; ranking rule. Bands unchanged. | Run 3 separated groups, but the new data cap was hitting public sources and lowered every strong case. |
| 2026-12-30 | Idea-improvement revision (0.3.0): band and final verdict reported separately; decision order; `needs-literature-search` extended to `partly searched` and to a named unread paper; `incomplete` when the primary claim cannot be assessed; readiness conditions for `develop` with trial flags at contribution or credibility below 4; ranking limited to comparable ideas; K10 no longer sets an identification floor; K3, K4 and the tension anchors accept same-sign mechanisms that differ in timing or incidence. Weights and bands unchanged. | A short search could move a card to `partly searched` and drop the requirement to read a possibly decisive paper; a high average could hide a design that does not support the main claim. Tested only on the regression cases in `../../../evaluation/cases.md`; the trial flags are not yet compared against the qualitative rule alone. |
| 2026-12-30 | After the 22-case re-score, live overlap test and chain run (0.5.1): journal fit 3 for a topic the journal publishes without an accounting number in the channel; no upward search trigger below 3.00, on admitted or background knowledge, or when the design holds the score; a demonstrated K7 flaw gives `reformulate` or `abandon` at any score; confidence credits a deciding paper that was read; validation credibility 5 at idea stage without a coverage statement; ranking fallback. Weights and bands unchanged. | Two published TAR papers scored 2 and 3 on fit; a weak idea was sent to `needs-literature-search`; an answered idea had no defined verdict above 3.00. Not re-tested. |
| 2026-12-30 | JAE fit no longer capped at 4. | The JAE lens was filled from the publisher's catalogue description. Not re-tested. |
