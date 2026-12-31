# Calibration

How the weighted score becomes a verdict. A verdict is advice about whether to
invest further work. It is **not** a prediction of acceptance, and must never
be stated as a probability. How these rules changed over time is recorded in
`calibration-log.md`; the log is not needed to run a review.

## Band and final verdict

- **Band:** what the weighted score alone says (table below).
- **Final verdict:** what the decision order returns. It equals the band
  unless a step replaces it. When they differ, report both and the step that
  made the difference.

For a weighted score with assessed coverage of at least 70. Each band
includes its lower bound.

| Weighted score | Band | Meaning |
|---|---|---|
| 4.00 and above | `develop` | Worth investing in now; refine the named concerns along the way. |
| 3.50 to 3.99 | `revise` | Promising; resolve the named concern before investing heavily. |
| 3.00 to 3.49 | `pivot-with-rescue-route` | Keep the useful ingredient; change the weak part. Name the rescue route. |
| below 3.00 | `reformulate` or `abandon` | See "Reformulate or abandon". |

Ideas of the quality the journals publish reach `develop`: the seven
calibration exemplars scored 4.15 to 4.75 at idea stage. A good idea is not
held back for being imperfect; its concerns are listed for the work ahead.

## Decision order

Apply the rows in order. The first row whose condition holds sets the final
verdict; later rows still inform the report. The verdict says whether the
idea is worth more work; the next commitment, how far the evidence goes.

| Step | Condition | Final verdict | Next commitment (condition to expand) |
|---|---|---|---|
| 1. Scope | K11 applies | `out of scope`: no scores, band, verdict or ranking | None on this idea; name an ingredient that transfers, if the card shows one |
| 2. Demonstrated flaw | A decisive flaw (list below) is demonstrated and no repair keeps the original question | `reformulate` when a rescue keeps the question, `abandon` when none does, whatever the score | Start a new card from the ingredient worth keeping; no further work on this one (the new card is reviewed on its own) |
| 3. Missing basis | Assessed coverage below 70; or the primary claim, the essential comparison or the basis of the main measure cannot be assessed, even above 70 | `incomplete: needs {missing fields}`; score and band on the assessed dimensions, labelled provisional; not ranked | Ask for the one named missing item (the added item identifies the comparison or construct and survives re-review) |
| 4. Overlap | "When `needs-literature-search` replaces the band" holds | `needs-literature-search`, with the provisional band | Read the deciding section of the named version (an incremental test survives and is written down) |
| 5. Readiness | Band is `develop` and a readiness condition is missing or fails | `revise` for a local repair, `pivot-with-rescue-route` for a substantive one | Make the smallest design change the concern names (the revised comparison answers the named rival and the primary claim still holds) |
| 6. Band: `develop` | None of the above | `develop` | On `unsearched` or `supplied-only` coverage, a targeted search on public terms before costly work (the comparison stays distinct); otherwise the next action |
| 6. Band: `revise`, `pivot-with-rescue-route` | None of the above | The band | The smallest repair the deciding concern names, or the first check of the rescue route (the repaired card passes re-review on that concern) |
| 6. Band: below 3.00 | None of the above | `reformulate` or `abandon` | As step 2 |

Notes the table cannot carry:

- **Step 2.** State the concern ID and the evidence. If a specific repair
  preserves the question, describe it and continue with the band; the flaw
  becomes a concern. A suspected flaw is never called decisive.
- **Step 3, what counts as not assessable.** A comparison that is named but
  has no design detail at all (no groups, timing or model); a treated group
  and date with no comparison group for a causal claim. Groups and timing
  without a model can be scored. "Main measure" is the outcome or treatment
  variable the primary claim rests on. If literature is the only material
  gap, use step 4.
- **Step 3, before returning `incomplete`.** If the user is present, ask at
  most two targeted questions for the missing essential items, then review
  with the answers. If no one can answer (a batch or blind review) or the
  user asks not to be questioned, the reviewer may fill a field that is
  obvious from what the idea states, labelled "inferred by reviewer". The
  dimension is scored on the inferred text: an inferred tension is not
  `not assessed` and not weak. That score, the weighted score and the band
  are marked provisional, and the verdict follows the band. `incomplete`
  remains for an essential comparison or main measure that cannot be
  inferred without inventing it. An `incomplete` report starts with the
  missing item and the smallest evidence that would supply it.
- **Step 4.** Reassess K7 and contribution whenever new evidence arrives.
- **Any verdict, measure observable but its user or decision unverified.**
  Add a small pilot: check who uses the measure, their current practice and
  the fields available. Expand when a rule fixed in advance separates useful
  errors from trivial ones and the field check passes; a true zero is an
  admissible result. Keep two flags apart: whether the measurement works (it
  can pass with a zero result) and whether the effect was observed (which
  never shows by itself that the data are valid).
- **Every report** gives one next action with what to check, what result
  means continue and what result means stop or change. A written proposal
  alone does not establish novelty, validate a proxy, grant data access or
  justify expensive collection.

## Stability

Every verdict carries one line. For each assessed dimension, move its score
one level up and one level down (within 1 to 5), one dimension at a time,
and recompute the band with exact integers: the numerator changes by that
dimension's weight and is compared with the threshold times the assessed
weight. A downward move that takes identification to 2 under a `develop`
band also counts (readiness).

- No single move changes the result: `Stable`.
- Otherwise: `Band edge: one level {up/down} on {dimension(s)} changes the
  verdict to {x}`. Name every dimension that does it.

When step 2, 3 or 4 set the final verdict, the line describes the band and
says "band" in place of "verdict". An out-of-scope idea has no line.
Example at full coverage: 410 points is `develop`; one level down on data
gives 400, still `develop`; one level down on importance gives 395, `revise`.

## When `needs-literature-search` replaces the band

Search effort and "unresolved overlap" are defined in
`../../acct-common/references/evidence-and-privacy.md`.

Incomplete coverage on its own does not replace the band. An idea that has
not been searched (`unsearched` or `supplied-only`) keeps its band verdict,
`develop` included; the verdict paragraph says the search comes first, and
confidence already reflects the missing search.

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
afterwards, or searching is not allowed, return `needs-literature-search`
with the provisional band, the unresolved question and the next source to
read, for example "`needs-literature-search` (band: `revise`, provisional
3.80; unread: {paper}; next: {source})". A partial search with no
decision-relevant gap does not trigger another search.

**Probably answered.** When a complete abstract itself states the same
question, setting, design and result, K7 is a provisional fail
(`kill-tests.md`). The final verdict is still `needs-literature-search`,
but the action line says the idea is probably answered and to pause data
collection until the paper is read in the relevant part.

For condition 2: when contribution is at 5 or 1, only one move exists; use
it. The upward move is not tested when the contribution score rests on the
idea's own admission that the relation is known, or on background
knowledge, or when the weighted score is below 3.00. The move counts only if
the literature gap could cause it: when the design or the data hold the
contribution score where it is, the band stands. `reformulate` and `abandon`
count as one band for this test. A demonstrated decisive flaw takes
precedence over `needs-literature-search`. A failed lookup (a rate limit, an
empty result, an abstract that would not load) is not evidence either way.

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
names the condition that fails, the concern ID and the plausible local
repair. The repair is local (`revise`) when the question, mechanism and
main data stay and one design element, measure or comparison changes; it is
substantive (`pivot-with-rescue-route`) when the question, the claim type
or the main data source must change. Report as, for example, "band
`develop` (4.40); verdict `revise` (readiness: C2, identification 2)". A
credible measurement idea is judged on its validation; it is not asked for
an unrelated natural experiment.

## Ranking several ideas

A question such as "which should I try first" asks for an order of work:
give the cheapest decisive check first, with its stop condition, and label
it a suggested order of work, not a ranking. A formal ranking follows these
rules:

- Rank together only ideas with a final verdict from the bands and the same
  dimensions assessed. An idea with a whole dimension `not assessed` is not
  ranked beside a fully assessed one, even when both clear 70 coverage.
  When the missing dimension carries the primary claim (usually
  identification), the idea is `incomplete` under step 3.
- List `incomplete`, `needs-literature-search` and out-of-scope ideas
  separately, each with the cheapest step that would make it comparable.
- If a plausible one-level change in one score reverses the order of two
  ideas, report a tie and name the evidence that would decide it.
- Show the journal fit score beside the weighted score, so research quality
  and outlet fit stay visible separately.
- When fewer than two ideas are comparable, say plainly that no ranking is
  possible yet, and give the suggested order of work instead.

## Reformulate or abandon

Below 3.00, or after a demonstrated decisive flaw:

- `reformulate` when a rescue pattern
  (`../../acct-idea-optimizer/references/rescue-patterns.md`) keeps the
  **original question** and changes the weak part. The question is kept
  when the same driver and the same kind of outcome are studied; moving to
  a margin, subgroup or setting where the sign is open keeps it.
- `abandon` when development potential is low **and** every rescue that
  works would answer a different question.

## What is worth keeping

Every report at `pivot-with-rescue-route` or below, and every report whose
"Topic today" line (`rubric.md`, contribution) reads crowded or dated,
names the ingredient worth keeping (the method, the data source or the test
design) and one direction to carry it to. A strong design attached to a
tired question is a pivot that keeps the design. Name a direction only from
what the idea or the evidence in hand supports; do not invent a literature
gap.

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
by title or abstract (a provisional K7 fail included), background knowledge
not verified, a speculative objection, an unspecified but fixable design
element, a treatment that is inferred and not observed directly.

## Development potential

Independent of the band: a weak formulation can have high potential.

- **High:** a specific repair preserves the central question.
- **Medium:** the best ingredient survives a substantial reformulation.
- **Low:** little remains after the strongest rescue route.

## Confidence

| Condition met | Count |
|---|---|
| Literature coverage is `searched` | 1 |
| The idea specifies question, setting, design and data | 1 |
| The institutional facts that carry the design are verified this session; or the idea cites the official source of the rule or event (regulator release, statute or exchange rule, with its date); or the design rests on no rule or event | 1 |

Three: **high**. Two: **medium**. One or none: **low**.

- When searching is not allowed and a design that rests on a rule or event
  cites no source, write "institutional facts not verified" and count the
  third condition as met for the count, so that an idea built on a rule or
  event gets the same confidence as an otherwise equal idea with no event.
  The missing verification is reported in words, and is the first thing to
  check; it never orders a shock-based idea below an idea with no event.
- When the verdict rests on a decisive flaw shown by a paper read in the
  relevant part, the first condition counts as met for that finding even if
  the wider search is partial.
- Using background knowledge for an anchor, a kill test or the "Topic
  today" line lowers confidence by one level. So does a K6 judged
  `cannot judge` because a candidate confound could not be sourced.
- Confidence is never a second score.

**Tier.** Contribution, not journal fit, separates "top three" from
"fallback". An idea can earn `develop` for a fallback outlet; say which
tier the verdict refers to when the two differ.
