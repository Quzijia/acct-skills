# Evaluation Results

Reviewer verdicts on the cases in `cases.md`, and what was changed.

## How the runs were done

- A separate Claude agent applied `acct-idea-reviewer` exactly as written,
  to a **blind** version of the cases: shuffled, group labels and "built to
  fail" notes removed. It was told not to open `evaluation/`.
- No literature search: coverage for every case is `supplied-only`. Scores
  are therefore provisional on contribution, and the test is whether the
  rubric separates groups from the idea statements alone.
- **Limits, stated plainly:**
  - The strong cases are also the rubric's anchors, and the agent recognized
    every strong case as a published paper. Their scores are partly circular.
  - The weak cases are synthetic, written to fail one kill test each; real
    weak ideas are usually subtler.
  - One reviewer agent per run; no inter-rater check.
  - The test measures separation of groups, not whether any verdict is
    "right".

## Run 1 (2026-12-30): 15 cases, original rubric

| Case | Group | Weighted | Band verdict | Final verdict | Kill-test failures |
|---|---|---:|---|---|---|
| S6 State brokerages and stabilization | Strong | 4.55 | develop | develop | none |
| S4 Generative AI in reporting | Strong | 4.44 | develop | needs-literature-search | none |
| S3 Work visas and misconduct | Strong | 4.30 | develop | needs-literature-search | none |
| S1 Demand uncertainty and cost structure | Strong | 4.25 | revise | revise | none |
| S5 Gender and connections | Strong | 4.15 | revise | revise | none |
| S2 Employment protection and stickiness | Strong | 3.60 | pivot-with-rescue-route | needs-literature-search | K10 |
| T1 Complexity and drift | Tier | 3.30 | pivot-with-rescue-route | pivot-with-rescue-route | K9, K10 |
| T2 Technological links | Tier | 2.95 | reformulate | needs-literature-search | K2, K9 |
| W4 Private demand beliefs | Weak | 2.60 | reformulate | reformulate | K3, K5, K10 |
| W5 Female directors and audit fees | Weak | 2.50 | reformulate | reformulate | K4, K10 |
| W1 Sticky costs in China | Weak | 2.30 | reformulate | reformulate | K1, K3, K10 |
| W3 Restatements and returns | Weak | 2.15 | reformulate | reformulate | K3, K8 |
| W7 Complicated firms in China | Weak | 2.10 | reformulate | reformulate | K1, K2, K3, K4 |
| W2 Index additions, Big 4 | Weak | 1.90 | reformulate | reformulate | K2, K3, K8 |
| W6 Filing length and tagging | Weak | 1.50 | abandon | abandon | K3, K4, K8 |

### Separation

- **Strong versus weak: separated.** Lowest strong 3.60, highest weak 2.60;
  a gap of one full point. Every weak case fell in the lowest band.
- **Tiers: ordered.** Both tier cases (3.30, 2.95) sat between the groups:
  above every weak case, below every strong case.
- **Every weak case failed its intended kill test** (W1 K1, W2 K2, W3 K8,
  W4 K5, W5 K10, W6 K4, W7 K9 recorded as K1, which the kill-test notes
  allow), usually alongside others.
- **The oldest strong case scored lowest** (S2, 2013, cross-sectional
  index): the rubric judges identification by current standards, so this is
  intended. It would get `pivot-with-rescue-route`, with the rescue being a
  within-country change in dismissal law.

### Problems the run exposed

The reviewer had to invent rules in 19 places. The main ones:

1. Exemplar cards were both anchors and possible "closest work", so a strict
   reading would have failed every strong case on K7.
2. "Contribution would decide the outcome" (when `needs-literature-search`
   replaces the band) was undefined.
3. The contribution-5 anchor required "named closest papers", impossible
   before a search, contradicting "missing knowledge lowers confidence, not
   the score".
4. Low anchors and K1/K8 needed literature knowledge that the rules seemed
   to forbid.
5. Some 5 anchors required things only a finished paper has.
6. The same placebo was credited under tension, identification and K10.
7. No identification standard for return-anomaly ideas, where shocks are not
   the norm.
8. "Second source" undefined; a borrowed measure could count or not.
9. Whole or half points and the boundary rule unstated.
10. `abandon` almost unreachable; not tied to development potential.
11. Journal fit had three anchors and double-counted contribution size.
12. Unconfirmed owner data access had no rule.
13. `N/A` identification for descriptive ideas raised their weighted score.
14. K4 missed the offsetting-forces case; K3 and K8 overlapped.
15. K6 with an unsourced candidate confound had no rule.
16. The brief report omitted the band verdict, potential and kill tests.
17. No rule for confidence.
18. JAE fit rests on one card.
19. The owner profile's role in a review was unclear.

### What was changed after run 1

**Bands were not changed:** the groups separated with the original bands.
The changes make the rules applicable without invention (commit
"acct-idea-reviewer: fix ambiguities found in blind evaluation run 1"):

| Problem | Change | File |
|---|---|---|
| 1 | Anchors describe shapes; cases in evaluation judged as if the card did not exist; in ordinary use a card that answers the question counts under K7 | `rubric.md` |
| 2 | One-level rule: `needs-literature-search` when moving contribution one level would change the band | `calibration.md` |
| 3, 5 | Before a search, describing the closest prior result is enough; planned versions of finished-paper features count | `rubric.md` |
| 4 | Background knowledge allowed as labelled inference for low anchors, K1 and K8, capped at one level, lowers confidence; cannot trigger the override | `rubric.md`, `kill-tests.md` |
| 6 | Rival-excluding patterns credited once, under identification | `rubric.md` |
| 7 | Field-specific identification standard for return-predictability ideas | `rubric.md` |
| 8 | Second source counts only if it changes what can be learned | `kill-tests.md` |
| 9 | Whole numbers; thresholds include their lower bound | `rubric.md`, `calibration.md` |
| 10 | `abandon` when potential is low and every working rescue answers a different question | `calibration.md` |
| 11 | Fit judged on accounting's role and method only; all five anchors defined | `rubric.md` |
| 12 | Unconfirmed access lowers confidence, not the score | `rubric.md` |
| 13 | Descriptive ideas scored on validation credibility instead of `N/A` | `rubric.md` |
| 14 | K4 covers offsetting forces; K3/K8 recorded once | `kill-tests.md` |
| 15 | Unsourced candidate confound: `cannot judge`, open question, confidence down one level | `kill-tests.md` |
| 16 | Brief report carries band verdict, potential and kill tests | `review-report.md` |
| 17 | Confidence counted from three conditions | `calibration.md` |
| 18 | Not changed; stated as a limit in `journal-lenses.md` until JAE's page is read | — |
| 19 | Profile used for data access and language only in a review | `SKILL.md` |

A seventh strong case (S7, He, Tian, Yang and Zuo 2020) was added after the
owner supplied its card.

## Run 2

Pending: 16 cases under the revised rubric.
