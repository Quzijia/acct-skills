# Calibration

How the weighted score becomes a verdict. A verdict is advice about whether to
invest further work. It is **not** a prediction of acceptance, and must never
be stated as a probability.

## Bands

For a weighted score with assessed coverage of at least 70. Each band
includes its lower bound.

| Weighted score | Verdict | Meaning |
|---|---|---|
| 4.30 and above | `develop` | Worth investing in now; refine the named concerns along the way. |
| 3.70 to 4.29 | `revise` | Promising; resolve the named concern before investing heavily. |
| 3.00 to 3.69 | `pivot-with-rescue-route` | Keep the useful ingredient; change the weak part. Name the rescue route. |
| below 3.00 | `reformulate` or `abandon` | See the rule below. |

Always report the band verdict, even when another verdict replaces it. The
one exception is an out-of-scope idea (K11), which gets no scores and no
verdict.

## When `needs-literature-search` replaces the band

Use `needs-literature-search` when **both** hold:

1. literature coverage is `unsearched` or `supplied-only`; and
2. moving the contribution score one level up or down would change the band
   verdict.

When contribution is at 5 or 1, only one move exists; use it. `reformulate`
and `abandon` count as one band for this test. A decisive-flaw override
takes precedence over `needs-literature-search`.

Report it as, for example, "`needs-literature-search` (band: `revise`,
provisional 4.05)", and name the searches that would decide it.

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

Below 70 coverage, report the provisional score and give the verdict as
`incomplete: needs {missing fields}`.

## Override for a single decisive flaw

A demonstrated decisive flaw overrides the average. State the concern ID and
why it decides. Decisive flaws:

- a verified paper already answers the question (K7) and no increment
  remains;
- a documented confounding event that no available control group or placebo
  can separate (K6 without repair);
- the key construct cannot be measured with data that exist (K5 without
  repair);
- the mechanism contradicts the institutional facts.

Not decisive: missing results, an unsearched literature, background
knowledge not verified, a speculative objection, an unspecified but fixable
design element.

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

Three: **high**. Two: **medium**. One or none: **low**. Using background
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
| 2026-12-30 | Bands unchanged. Defined "contribution decides" (one-level rule); thresholds include lower bound; whole-number scores; reformulate versus abandon tied to keeping the original question; confidence rule made explicit. | Evaluation run 1 (`../../evaluation/results.md`) separated strong, tier and weak cases with the original bands, but the reviewer had to invent these rules to apply them. |
| 2026-12-30 | After run 2: K4 no longer fails two-sided ideas that name a belief a null would reject; K2 and fit define when accounting is central; identification 5 no longer requires a limits statement; importance 5 no longer requires a magnitude; validation-credibility anchors 1 to 4; one-level search rule edge cases; JAE fit capped at 4 until its page is read; seven calibration exemplars listed. Bands unchanged. | Run 2 separated groups again, but K4 penalised two strong cases for the two-sided argument the rubric rewards. |
| 2026-12-30 | After run 3: data cap limited to proprietary or hand-collected sources of unknown availability (public sources count as available); out-of-scope report form; "original question" defined; contribution 5 accepts a held belief; ranking rule. Bands unchanged. | Run 3 separated groups, but the new data cap was hitting public sources and lowered every strong case. |
