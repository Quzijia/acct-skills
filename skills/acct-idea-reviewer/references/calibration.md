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
| 4.00 and above | `develop` | Worth investing in now; refine the named concerns along the way. |
| 3.50 to 3.99 | `revise` | Promising; resolve the named concern before investing heavily. |
| 3.00 to 3.49 | `pivot-with-rescue-route` | Keep the useful ingredient; change the weak part. Name the rescue route. |
| below 3.00 | `reformulate` or `abandon` | See the rule below. |

The `develop` threshold is set so that ideas of the quality the journals
publish reach it: the seven published calibration exemplars scored 4.15 to
4.75 at idea stage. A good idea is not held back for being imperfect; its
concerns are listed for the work ahead.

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
   assessable; so does a treated group and date with no comparison group
   for a causal claim. Groups and timing without a model can be scored.
   "Main measure" is the outcome or treatment variable the primary claim
   rests on. An `incomplete` report starts with the missing item and the
   smallest evidence that would supply it, and the idea is not ranked.
4. **Overlap.** Apply "When `needs-literature-search` replaces the band".
   Reassess K7 and contribution whenever new evidence arrives.
5. **Readiness.** Applies to the `develop` band only; see "Readiness for
   `develop`".
6. **Report.** Show band, final verdict, confidence and development
   potential on separate lines. Give one next action with a stopping
   condition: what to check, what result means continue, what result means
   stop or change. Add the next commitment (below). No publication
   probabilities.

## Next commitment

The verdict says whether the idea is worth more work; the next commitment
says how far the present evidence supports going. Report both.

| Situation after the decision order | Next commitment | Condition to expand |
|---|---|---|
| Essential comparison or measure missing | Ask for the one named missing item; keep the idea unranked | The added item identifies the comparison or construct and survives re-review |
| Named unresolved overlap | Read the deciding section of that version | An incremental test survives and is written down |
| Readiness restriction with a local repair | Make the smallest design change the concern names | The revised comparison answers the named rival and the primary claim still holds |
| `develop` on unsearched or supplied-only coverage | A targeted search on public terms before costly work | The comparison stays distinct |
| `revise` or `pivot-with-rescue-route` from the band | Make the smallest repair the deciding concern names, or test the rescue route's first check | The repaired card passes re-review on that concern |
| `reformulate` or `abandon` | Start a new card from the ingredient worth keeping; no further work on this one | The new card is reviewed on its own |
| A measure that can be observed but whose user or decision is unverified | Check who uses the measure, their current practice and the fields available, in a small pilot | A rule fixed in advance separates useful errors from trivial ones, and the field check passes; a true zero is an admissible result |

A written proposal alone does not establish novelty, validate a proxy,
grant data access or justify expensive collection, so a `develop` without
a search starts with verification and a small feasibility check. Keep two
flags apart in a pilot: whether the measurement works (it can pass with a
zero result) and whether the effect was observed (which never shows the
data are valid by itself).

## When `needs-literature-search` replaces the band

Search effort and "unresolved overlap" are defined in
`../../acct-common/references/evidence-and-privacy.md`.

Incomplete coverage on its own does not replace the band. An idea that has
not been searched (`unsearched` or `supplied-only`) keeps its band verdict,
`develop` included. The report states the coverage, and the next action is
a search with `acct-literature-searcher` before heavy investment.

The band is replaced only when one of these holds:

1. **Named gap.** There is an unresolved overlap: a specific paper, not read
   in the relevant part, whose title or abstract suggests it asks the same
   question with a similar setting or design, so it could remove the
   contribution (a possible K7). This counts whatever the score. A paper
   that shares only the shock, data or setting and studies another outcome
   is a design lead, not an unresolved overlap; record it with its reason
   and leave the band alone.
2. **Unexamined literature after a search.** A search was run
   (`partly searched`), it left a named literature on the same question
   unexamined, and moving contribution one level up or down would change the
   band or the ranking against another idea under review.

If either holds, investigate the gap through `acct-literature-searcher` when
searching is allowed, reusing verified work. If the gap is still material
afterwards, or searching is not allowed, return `needs-literature-search`,
with the provisional band, the unresolved question and the next source to
read. A partial search with no decision-relevant gap does not trigger
another search.

For question 2: when contribution is at 5 or 1, only one move exists; use
it. The upward move is not tested when the contribution score rests on the
idea's own admission that the relation is known, or on background
knowledge, or when the weighted score is below 3.00. The move counts only if
the literature gap could cause it: when the contribution score is held where
it is by the design or the data, not by unread work, the band stands.
`reformulate` and `abandon` count as one band for this test. A demonstrated
decisive flaw takes precedence over `needs-literature-search`.

A failed lookup is not evidence either way: a rate limit, an empty result
or an abstract that would not load neither raises nor lowers contribution.

A `develop` on `unsearched` or `supplied-only` coverage says so in the
verdict paragraph: on what is known the idea is worth investing in, and the
search comes first. Confidence already reflects the missing search.

Report it as, for example, "`needs-literature-search` (band: `revise`,
provisional 3.80; unread: {paper or unexamined literature}; next:
{source})". While an unresolved overlap stands, the contribution score and
the band are provisional and are labelled so.

## Readiness for `develop`

A score in the `develop` band becomes the verdict `develop` unless one of
these is missing or fails outright:

- the idea states what it adds over what is known: a concrete additional
  observation or test, not only a better implementation of a known test.
  When it names no closest work, the contribution cap in `rubric.md`
  already prices that in; readiness does not block a second time;
- the design can speak to the primary claim (the claim table in
  `rubric.md`): identification 3 with the main threat named, by the idea or
  by the reviewer, counts; only identification 2 or below, or a design that
  cannot address the claim type at all, blocks;
- some route to the data the main measure needs is stated, or the data are
  standard for the question.

An imperfect element is a concern to list, not a block. Every override
names the condition that fails and the plausible local repair. If one
condition is missing or fails, the final verdict is
`revise` when the repair is local (the question, mechanism and main data
stay; one design element, measure or comparison changes), or
`pivot-with-rescue-route` when the change is substantive (the question, the
claim type or the main data source must change). Name the concern ID and what would lift the
restriction. Report as, for example, "band `develop` (4.40); verdict
`revise` (readiness: C2, identification 2)". A credible measurement idea is
judged on its validation; it is not asked for an unrelated natural
experiment.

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
| 2026-12-31 | Bands moved: `develop` from 4.00, `revise` 3.50 to 3.99, `pivot-with-rescue-route` 3.00 to 3.49. Incomplete coverage alone no longer replaces the band; `needs-literature-search` needs a named unread paper on the same question, or an unexamined literature after a partial search that would move the band. Readiness blocks `develop` only when a condition is missing or fails (identification 2 or below), not when it is imperfect. Trial flags removed. Weights unchanged. | Owner decision: ideas published in the top three journals are good ideas, and only one of the seven anchors reached `develop` in the 22-case re-score (three were held for a search no one could run, three scored 4.15 to 4.25, one was held at identification 3). The trial flags added nothing beyond the readiness rule. |
| 2026-12-31 | After an external audit run with GPT (0.7.0): bands decided with exact integers; missing kept apart from weak, with field, reason and smallest answer; `incomplete` reports lead with the missing item, partial-design cases defined; a design lead (shared shock, other outcome) is not an unresolved overlap; failed lookups count neither way; readiness asks for a concrete additional observation; every override names the failing condition and the local repair; a next commitment and condition to expand on every verdict; journal fit 4 or 5 needs a passage naming the accounting number, its user and the decision; data reported as judgment, cap and final score; one deduction per weakness; K4 repairs named. Weights and bands unchanged. | The audit's blind run (22 cases, GPT): 12 cases in the `develop` band, 7 `develop` verdicts, 4 `incomplete` with high provisional scores; 17 of 22 fit scores were 5; 18 of 20 data scores were 3. |
