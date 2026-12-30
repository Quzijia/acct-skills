# Calibration

How the weighted score becomes a verdict. A verdict is advice about whether to
invest further work. It is **not** a prediction of acceptance, and must never
be stated as a probability.

## Bands

For a weighted score with assessed coverage of at least 70:

| Weighted score | Verdict | Meaning |
|---|---|---|
| 4.3 and above | `develop` | Worth investing in now; refine the named concerns along the way. |
| 3.7 to below 4.3 | `revise` | Promising; resolve the named concern before investing heavily. |
| 3.0 to below 3.7 | `pivot-with-rescue-route` | Keep the useful ingredient; change the weak part. Name the rescue route. |
| below 3.0 | `reformulate` or `abandon` | Reformulate when a meaningful version exists; abandon only when none does. |

`needs-literature-search` replaces the band verdict when contribution would
decide the outcome and the literature coverage is `unsearched` or
`supplied-only`. Report the provisional score and the band it would fall in,
and name the searches needed.

Below 70 coverage, report the provisional score but give the verdict as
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

Not decisive: missing results, an unsearched literature, a speculative
objection, an unspecified but fixable design element.

## Development potential

Report separately from the verdict:

- **High:** a specific repair preserves the central question.
- **Medium:** the best ingredient survives a substantial reformulation.
- **Low:** little remains after the strongest rescue route.

## Confidence

High, medium or low, based on literature coverage, how fully the idea is
specified, and whether institutional facts are verified. Not a second score.

## Tier note

Journal fit and contribution together separate "top three" from "good but
fallback". An idea can earn `develop` for a fallback outlet; say which tier
the verdict refers to when the two differ.

## Revision log

| Date | Change | Reason |
|---|---|---|
| 2026-12-30 | Initial bands taken from the source design. | Starting point; to be revised after `../../evaluation/results.md`. |
