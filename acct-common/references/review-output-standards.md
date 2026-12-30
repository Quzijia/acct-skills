# Review Output Standards

How judgments are scored, anchored and reported. The reviewer applies these
in full; the optimizer and searcher apply the parts on anchored claims and the
quality gate.

## Three separate values

- **Dimension score (1 to 5):** how strong the idea is on one dimension.
- **Weighted score, band and final verdict:** the band is what the score
  alone says; the final verdict is what the decision order in
  `../../acct-idea-reviewer/references/calibration.md` returns. Report both
  when they differ, with the reason. Rubric:
  `../../acct-idea-reviewer/references/rubric.md`.
- **Confidence (high / medium / low):** how securely the judgment could be
  checked, given the literature coverage, how fully the idea is specified, and
  how well the institutional facts are verified.

Low confidence is not a low score. An unsearched literature lowers confidence;
a verified overlap lowers the contribution score.

## Not assessed and N/A

- `not assessed`: the basis could not be inspected (for example, no data
  description given). Not zero.
- `N/A`: the dimension does not apply to this method.

Weighted score = sum(score × weight) / sum(assessed weights). Always report the
assessed weight coverage, for example "coverage 80 of 100". Below 70, the
weighted score is descriptive only and cannot rank ideas against each other.

## Anchored concerns

Every material concern gets a stable ID and four parts:

```text
ID: C3 (identification)
Claim attacked: the exact sentence or assumption in the idea
Basis: what was inspected (card field, paper read, rule text, reasoning)
Why it matters: what goes wrong if the concern holds
Smallest repair: the least change that would answer it
```

IDs never change across revisions. On re-review mark each as `resolved`,
`partly resolved`, `unresolved` or `new`. Do not renumber.

A question is not a defect. Distinguish:

- a **demonstrated flaw** (contradiction, verified overlap, confounding event
  documented, data that cannot exist),
- a **gap** (missing definition, unspecified design element), and
- an **open question** (cannot be judged without information the owner has).

## Lenses, not a panel

When several perspectives are used, label them as perspectives of one
reviewer. Do not describe them as independent referees or as a consensus.
Do not force disagreement, praise or rejection. If a lens finds no serious
concern, say why.

## No predictions of acceptance

Never state or imply an acceptance probability. A verdict is advice about
whether to invest further work.

## Output quality gate

Before returning any output, read it once as the owner would:

1. Sections appear in the promised order; no empty headings.
2. Tables have the same number of columns in every row.
3. Scores, band, final verdict and confidence agree with each other, with
   the bands and with the decision order; a brief and a detailed report of
   the same review agree.
4. Every concern has its ID, claim, basis, reason and repair.
5. No generic filler such as "strengthen the motivation" or "add robustness
   tests" without saying exactly what and why.
6. Every paper named is either verified, supplied, or marked unverified,
   with its reading depth; any unresolved overlap on the card appears in the
   report.
7. Every illustration that is not a real example is marked hypothetical.
8. Chinese output uses consistent full-width punctuation; English output uses
   short declarative sentences.
