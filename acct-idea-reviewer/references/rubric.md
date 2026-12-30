# Idea Review Rubric

Six dimensions, scored 1 to 5. Weights sum to 100.

| Dimension | Weight | Question |
|---|---:|---|
| Contribution over closest work | 25 | What do we learn that the closest papers do not already show? |
| Tension and economic mechanism | 20 | Is the prediction non-obvious, and is the channel well reasoned? |
| Identification credibility | 20 | Could this design separate the mechanism from the alternatives? |
| Importance of the question | 15 | Who would change a belief or a decision? |
| Data and measurement | 10 | Are the data obtainable and do the measures capture the construct? |
| Journal fit | 10 | Does it match what the target journal publishes? |

## Scoring rules

- Score what the idea states, not what the full paper might later contain.
  Do not demand results.
- Every score of 3 or below names the concern ID behind the deduction and
  what would raise it.
- `not assessed` when the basis is missing (for example, no data described);
  `N/A` when the dimension does not apply. Neither is zero.
- Weighted score = sum(score × weight) / sum(assessed weights). Report the
  assessed weight coverage.
- Unsearched literature makes contribution provisional: score it on what is
  known, mark it provisional, and lower confidence. Only a verified overlap
  lowers the score.
- Confidence (high / medium / low) is reported once, separately.

## Anchors

The descriptions of 5 draw on what the six calibration exemplars share; the
descriptions of 2 and 3 draw on what kept other exemplar papers out of that
group (`../../exemplars/Exemplar-Synthesis.md`, sections 3 and 4). Six
calibration papers is a small base; revise after evaluation.

### Contribution over closest work (25)

- **5:** A general question stated before the setting; a clear increment
  over named closest papers, statable in one sentence each; the result would
  change what the literature believes, or makes something observable for the
  first time. Comparable: `Du-Zhang-2026-...` (reverses a known result by
  holding access constant), `Cao-He-Wang-Yin-2026-...` (first test of a
  general theory).
- **4:** A clear increment over the closest work with one localized gap, for
  example the increment is stated against two of three close papers but not
  the third.
- **3:** A real but modest increment: a new setting or measure for a known
  question, with some added insight but no second source of novelty.
  Comparable: `Barinov-Park-Yildizhan-2022-...` (extends a recent paper's
  construct to a classic anomaly).
- **2:** An extension of one paper to a new setting or period with no second
  source of novelty, or a fourth entry in an established template whose
  increment rests on one new variable. Comparable:
  `Lee-Sun-Wang-Zhang-2019-...` as an accounting idea.
- **1:** A verified paper already answers the question in a comparable
  setting, or no increment can be stated.

### Tension and economic mechanism (20)

- **5:** A prediction that could go the other way, with the opposing
  argument given its own space; a named mechanism in standard economic terms;
  and a sign or pattern that simple rival stories cannot produce.
  Comparable: `Dai-Dong-Shroff-Tan-2025-...` (hold-up versus deterrence),
  `Banker-Byzalov-Plehn-Dujowich-2014-...` (overturns the textbook view).
- **4:** Real tension and a clear mechanism, but cross-sectional
  predictions that do not yet separate it from the main alternative.
- **3:** A plausible mechanism, but the opposing argument is weak or only
  asserted, or the channel skips a step.
- **2:** The prediction is close to obvious (K3, K8), or the mechanism is a
  label ("information asymmetry") without a stated channel.
- **1:** No tension, or the mechanism contradicts the setting.

### Identification credibility (20)

Judged by current standards. The two older calibration papers rely on
cross-sectional association; the recent ones use shocks, tight fixed effects
or reversals. An idea proposed now is judged by the recent standard.

- **5:** An outside source of variation, or tight within-unit comparisons,
  plus one test per named rival explanation (a placebo group, a placebo
  outcome, a reversal), and candid statement of what the design cannot show.
  Comparable: `Dai-...-2025` (treated and control share the selection
  concern; two placebos), `Cao-...-2026` (within-brokerage reversal).
- **4:** A credible source of variation with one unaddressed threat, for
  example a known concurrent event without a planned test.
- **3:** A source of variation that is partly chosen by the units, or tight
  fixed effects without a test aimed at the main rival.
- **2:** Association only, where an outside source of variation is now
  expected (K10); or a shock with a documented confound (K6) and no repair.
- **1:** No design that could separate the mechanism from the obvious
  alternative.

**Method adjustments.** For experiments, score whether the manipulation
isolates the construct and whether the participant pool fits the question.
For analytical ideas, score whether the model is tractable for the main
result and whether the result is driven by an assumption rather than by the
economics; 5 means the key assumption is defended and its relaxation is
discussed.

### Importance of the question (15)

- **5:** A named group (standard setters, regulators, investors, auditors,
  managers, researchers) would change a decision or belief, and the effect
  can be stated against a base rate.
- **4:** Clear importance to one group; magnitude not yet framed.
- **3:** Of interest mainly to the researchers in one sub-literature.
- **2:** The "so what" is asserted, not shown.
- **1:** No one would act differently whatever the answer.

### Data and measurement (10)

- **5:** Data named, obtainable by the owner, covering the variation needed;
  the main measure is validated for this construct, or a validation is
  planned (for example, where the measure should and should not move).
  Comparable: `Blankespoor-deHaan-Li-2026-...` (planted known amounts in real
  data), `Choy-Hope-2026-...` (validated against events).
- **4:** Data obtainable; one measure needs validation that is feasible.
- **3:** Data plausible but access or coverage unverified, or a standard
  proxy used without considering what it captures.
- **2:** The key variable needs data the owner probably cannot get (K5).
- **1:** The construct cannot be measured.

Experiments: score the measures and the feasibility of recruiting the pool.
Analytical ideas: score whether the model's predictions map to quantities an
empirical researcher can observe; `N/A` if the paper is purely theoretical
by design.

### Journal fit (10)

Use `../../acct-common/references/journal-lenses.md`.

- **5:** Accounting information is central to the mechanism; the question
  and method match what the target journal states it publishes.
- **3:** Sound, but the contribution or scope looks closer to a fallback
  outlet (CAR, RAST), or the accounting role is secondary.
- **1:** Belongs in a finance, economics or management journal (K2).

## Descriptive and measurement ideas

A descriptive idea can score 4 or 5 on contribution only if it does all
three: validates a measure that people doubt, is early on an important
change, and shares its data (`Blankespoor-deHaan-Li-2026-...`). Otherwise,
cap contribution at 3. Identification is `N/A` only when the idea makes no
causal claim.
