# Idea Review Rubric

Six dimensions, each scored with a whole number from 1 to 5. Weights sum to
100.

| Dimension | Weight | Question |
|---|---:|---|
| Contribution over closest work | 25 | What do we learn that the closest papers do not already show? |
| Tension and economic mechanism | 20 | Is the prediction non-obvious, and is the channel well reasoned? |
| Identification credibility | 20 | Could this design separate the mechanism from the alternatives? |
| Importance of the question | 15 | Who would change a belief or a decision? |
| Data and measurement | 10 | Are the data obtainable and do the measures capture the construct? |
| Journal fit | 10 | Is accounting information or reported accounting data at the core, and do topic and method match the target journal? |

## Scoring rules

- **Whole numbers only.** Weighted score = sum(score × weight) / sum(assessed
  weights). Decide the band with exact integers: compare the numerator with
  the threshold times the assessed weight (for full coverage, 400 or more is
  `develop`). Round to two decimals only for display. Band thresholds in
  `calibration.md` include their lower bound (4.00 is `develop`).
- **Missing is not weak.** A field the idea does not give is `not given`,
  and a dimension with no basis is `not assessed`; a field that is given
  but flawed is scored low. Do not score an absent comparison or measure
  as a weak one. For each omission that matters, record the field, why it
  is essential and the smallest answer that would fill it. A field the
  reviewer fills under `calibration.md` (decision order, step 3) is labelled
  "inferred by reviewer" and scored on the inferred text, provisionally.
- **Idea stage.** Score what the idea states or plans, not what a finished
  paper would contain. Do not demand results. Where an anchor mentions
  something only a finished paper can have, the planned version counts.
- **Deductions.** Every score of 3 or below names the concern ID behind it
  and what would raise it.
- **`not assessed` and `N/A`.** `not assessed` when the basis is missing;
  `N/A` when the dimension does not apply. Neither is zero. Report the
  assessed weight coverage.
- **K4 is scored under tension and mechanism.** An idea whose null would
  teach nothing, with no repair, scores at most 3 there; the concern type
  is a gap unless the repair is shown to be impossible.
- **Each feature is credited once.** A placebo, reversal or other pattern
  that rival stories cannot produce is credited under **identification**.
  Tension and mechanism is about the two-sided argument and the channel.
  Each weakness is charged once, too: when one missing element (a lost
  benchmark, say) lowers two dimensions, give a separate reason for each,
  or keep the deduction in the dimension it belongs to. Lower contribution
  only if the promised new observation disappears, and tension only if the
  rival accounts no longer differ on any observation still in the design.
- **What the reviewer may know.** Three kinds of literature knowledge, with
  different effects:
  - *Verified overlap* (a paper read in the relevant part) can lower
    contribution to any level and can trigger the decisive-flaw override.
  - *Background knowledge*, stated as inference (for example "this relation
    is widely documented"), may set the low anchors of contribution, K1 and
    K8, but caps the effect at one score level below what the statement
    alone would earn, and lowers confidence. It cannot trigger the override.
  - *No knowledge* lowers confidence only.
- **Data availability.** An idea that needs only the databases the scope
  or the field profile lists as available to the researcher, or public
  sources anyone can download (EDGAR, regulators' and
  exchanges' sites, patent offices, OECD statistics) can score 4 or 5 on
  data and measurement. An idea whose key variable depends on a proprietary,
  vendor-licensed or hand-collected source of unknown availability is capped
  at 3 until the owner confirms access. A purchasable commercial tool and
  data hand-collected from non-public records are capped; data coded by
  hand from public records are not.
  - *Naming a database.* When the user says in their own request that they
    will use a named database ("using Compustat", 用CSMAR), that counts as
    saying they can reach it for this review; say so in the report. A
    database named only on a generated card, or under an evaluation profile
    that confirms no licensed data, is a proposed route and stays capped.
  - *When the cap holds data at 3,* print one line: "Data capped at 3: tell
    me which databases you can reach to lift it."

## How anchors relate to the exemplar cards

Anchors describe the **shape** of an idea at each level. The exemplar cards
named as comparables illustrate those shapes; they are not "closest work" for
an idea being reviewed unless the idea asks the same question. In ordinary
use, if an exemplar card does answer the idea's question, it counts as
supplied closest work under K7. In the evaluation in `../../../evaluation/`,
cases restated from cards are judged as if the card did not exist.

The descriptions of 5 draw on what the seven calibration exemplars share
(Banker-Byzalov-Plehn-Dujowich 2014, Banker-Byzalov-Chen 2013, Dai-Dong-
Shroff-Tan 2025, Blankespoor-deHaan-Li 2026, Du-Zhang 2026, Cao-He-Wang-Yin
2026, He-Tian-Yang-Zuo 2020);
the descriptions of 2 and 3 draw on what kept other exemplar papers out of
that group (`../../exemplars/Exemplar-Synthesis.md`, sections 3 and 4). Seven
calibration papers is a small base.

## Anchors

### Contribution over closest work (25)

- **5:** A general question stated before the setting, and a clear increment
  over the closest prior result. Before a search, describing the closest
  prior result and the increment over it is enough; after a search, the
  increment is stated against named, read papers ("after a search" means
  coverage `searched`; under `partly searched` or `supplied-only` the
  before-search rule applies and the score is provisional). A widely held belief or
  a standard model counts as the prior result. A new question that
  describes no prior result or belief scores at most 4 before a search. The result would change
  what the literature believes, or makes something observable for the first
  time. Comparable: `Du-Zhang-2026-...`, `Cao-He-Wang-Yin-2026-...`.
- **4:** A clear increment with one localized gap, for example the increment
  is stated against the main prior result but a nearby literature is not
  addressed.
- **3:** A real but modest increment: a new setting or measure for a known
  question that adds one test the original could not run (a mechanism test,
  a new construct, a sub-question), but no second source of novelty.
  Comparable: `Barinov-Park-Yildizhan-2022-...`.
- **2:** The same question and design as one paper, moved to a new setting
  or period with no added test, or a new entry in an established template whose
  increment rests on one new variable. Comparable: `Lee-Sun-Wang-Zhang-2019-...`.
- **1:** A verified paper already answers the question in a comparable
  setting, or no increment can be stated.

**Topic today.** Judge contribution against today's literature and
practice, not against the year a similar paper appeared. Classify the topic
and report it on the "Topic today" line with its basis and the kind of
basis (verified, supplied, or background knowledge, which lowers confidence
as usual):

- **live:** the question is open and the literature on it is active or new.
- **crowded:** a current hot topic with many recent papers (AI is one
  example). Contribution above 3 needs a named fresh angle: a mechanism,
  data source, institutional change or test the existing work does not
  have.
- **dated:** a question that was open years ago, restated with no new
  institutional change, data, technology or mechanism. Contribution is at
  most 3; this is K8 or K9 territory.

This works only through the contribution score. It is not an override, and
the same weakness is not charged again under importance or journal fit. A
crowded or dated topic usually leaves something worth keeping (the method,
the data, the test design); the report names it (`calibration.md`, "What is
worth keeping").

### Tension and economic mechanism (20)

- **5:** A prediction with a credible rival given its own space (the
  opposite sign, or a second mechanism with the same sign that differs in
  timing, persistence, incidence or the accounting number that moves), a
  stated observation on which the two differ, and a named mechanism whose
  channel is spelled out step by step with accounting information in it.
  Comparable:
  `Dai-Dong-Shroff-Tan-2025-...`, `Banker-Byzalov-Plehn-Dujowich-2014-...`.
- **4:** Real tension and a clear mechanism, but one step of the channel is
  asserted rather than argued.
- **3:** A plausible mechanism, but the rival is weak or only asserted, or
  the rival and the mechanism predict the same pattern in the proposed
  comparison.
- **2:** The prediction is close to obvious (K3, K8), or the mechanism is a
  label ("information asymmetry") without a channel.
- **1:** No tension, no mechanism, or a mechanism that contradicts the
  setting.

### Identification credibility (20)

Judged by current standards for the idea's field. This is deliberate: the
two oldest calibration papers, restated as ideas today, score 2 or 3 here
and would be advised to find outside variation. In archival corporate
accounting, recent calibration papers use shocks, tight fixed effects or
reversals; the two oldest rely on cross-sectional association. In
return-predictability and pricing ideas, where outside shocks are not the
norm, the standard is tests that separate the mechanism from risk and from
known links (see `Cohen-Lou-2012-...`, `Lee-Sun-Wang-Zhang-2019-...`).

**Match the standard to the main claim.** Identify the primary claim first;
keep secondary claims within the evidence they need. Passing K10 sets no
floor here. The question for every score is: which competing explanation is
still possible after the proposed test?

| Main claim | Evidence to look for before substantial investment | Common reason to hold the score down |
|---|---|---|
| Causal effect | A defined treatment, who assigns it, the counterfactual, the timing, and a specific answer to the main threat | Voluntary adoption and a simultaneous change in demand could produce the same outcome |
| Mechanism | A comparison in which the proposed channel and its strongest rival imply different patterns | Both channels predict the same heterogeneity |
| Measurement or descriptive finding | An independent benchmark or a test that would expose false positives, plus an assessment of coverage | The proxy moves mechanically when the reporting format changes |
| Prediction or pricing | A time-stamped information set, a credible benchmark, evaluation on later or held-out observations, and a plan for known signals | The signal uses data not available at the decision date, or repeats a known predictor |

For a staggered rule change, ask about eligibility, anticipation, timing
and the comparison groups. A pre-trend test with low power can miss a
meaningful divergence, so flat pre-trends alone do not close the selection
concern. A planned placebo is credited only for the rival it addresses.

- **5:** An outside source of variation, or tight within-unit comparisons,
  plus a planned test for each named rival explanation (a placebo group, a
  placebo outcome, a reversal). A statement of what the design cannot show
  strengthens the case but is not required at idea stage. Comparable: `Dai-...-2025`, `Cao-...-2026`, `He-Tian-Yang-Zuo-2020-...`.
- **4:** A credible source of variation and rival tests, with one
  unaddressed threat, for example a candidate concurrent event without a
  planned test. A treatment that is inferred or observed indirectly does
  not by itself hold the score below 4 when the idea plans tests that
  validate the inference (sign tests, reversals, placebo periods) and the
  data or setting is new; say what evidence would make the treatment
  direct.
- **3:** Variation that is partly chosen by the units (for example, firms
  that change status by choice), or tight fixed effects without a test aimed
  at the main rival.
- **2:** Association only, where the field's standard expects more (K10);
  or a shock with a documented confound (K6) and no repair.
- **1:** No design that could separate the mechanism from the obvious
  alternative.

**Descriptive and measurement ideas.** When the idea makes no causal claim,
score this dimension as **validation credibility** instead of using `N/A`:
5 means the measure is validated by a design that would expose its failure
(planted known amounts, where it should and should not move), as in
`Blankespoor-deHaan-Li-2026-...` (at idea stage a planned test of this kind
earns 5 whether or not coverage is mentioned); 4: validation against one benchmark that tests only where the
measure should move, or whose coverage is not assessed; 3: the measure is standard but unvalidated for this
construct; 2: no validation and known reasons to doubt the measure; 1: no
measure of the construct. A bare association question with no measure to
validate is not descriptive in this sense; score it as association (K10
applies). Credit a planned check for what it could expose, not as proof
that it is feasible. Record whether the benchmark is independent of the
measure's inputs: a target rebuilt from the same reported numbers is a
consistency check, and the report says so. A stricter score for partly
independent benchmarks is under consideration and is not part of the
rubric until a separate calibration run supports it. Causal side claims in such an idea (for
example "adoption follows cost and benefit") are scored as cross-sectional
association, and do not lower the validation score.

**Mixed designs.** When a formal model motivates an archival test, score
identification on the archival test and credit the model under tension and
mechanism.

**Method adjustments.** For experiments, score whether the manipulation
isolates the construct and whether the participant pool fits. For
analytical ideas, score whether the model is tractable for the main result
and whether an assumption, rather than the economics, drives it; 5 means the
key assumption is defended and its relaxation discussed.

### Importance of the question (15)

- **5:** A named group (standard setters, regulators, investors, auditors,
  managers, researchers) would change a named decision or belief, and the
  question is general beyond the setting. The group and decision must be
  stated in the idea or follow directly from its question; the reviewer
  does not invent them.
- **4:** Clear importance to one group, but the decision affected is not
  named or the question is tied to one setting.
- **3:** Of interest mainly to researchers in one sub-literature.
- **2:** The "so what" is asserted, not shown.
- **1:** No one would act differently whatever the answer.

### Data and measurement (10)

- **5:** Data named, existing and covering the needed variation; the main
  measure is validated for this construct, or a validation is planned.
  Comparable: `Blankespoor-deHaan-Li-2026-...`, `Choy-Hope-2026-...`.
- **4:** Data exist; one measure needs a feasible validation.
- **3:** Data plausible but coverage unverified, or a standard proxy used
  without considering what it captures.
- **2:** The key variable needs data that probably cannot be obtained (K5).
- **1:** The construct cannot be measured.

Report data in three parts: the measurement judgment without any access
cap, the access cap that applies (from "Data availability" above, or
"none"), and the final score. Confirming a licence can lift a cap; it does
not improve construct validity.

Experiments: score the measures and the feasibility of recruiting the pool.
Analytical ideas: score whether predictions map to observable quantities;
`N/A` only for purely theoretical work by design.

### Journal fit (10)

Judge only two things: the role of accounting information or reported
accounting data in the idea, and the match of topic and method to the
target journal (`../../acct-common/references/journal-lenses.md`). The
quality of the idea is scored in the other five dimensions; do not mark it
down a second time here. If two journals are named, score the better fit
and name both. For JAE, judge against the publisher's description in the
lenses file. Show the fit score in the detailed report and in every
ranking.

Two groups of topics are ones these journals publish, whether or not a
disclosure channel is spelled out:

- research built on reported accounting data as its core signal or measure:
  fundamental analysis, and return prediction from financial-statement,
  segment or disclosure data;
- corporate innovation (patents, R&D).

The first earns 4 as stated below. The second is a topic match (3) and
reaches 4 when reported accounting data, such as R&D spending, is the core
measure.

- **5:** Accounting information is central to the mechanism, and the method
  and topic are ones the journal states it publishes. Needs a passage in
  the idea that names the accounting number or disclosure, who uses it and
  the decision or belief it changes; quote or point to it.
- **4:** Accounting is central but the method or topic is unusual for that
  journal; or accounting-derived data is the core signal or measure of the
  idea, even without a disclosure channel; or the passage needed for 5 is
  missing.
- **3:** Accounting plays a real but secondary role (for example, an
  accounting measure as one of several outcomes); or topic match alone: the
  topic is one the journal publishes (labor, compensation, the audit
  market, innovation, reporting by non-corporate organizations) but no
  accounting data sits in the core measure.
- **2:** Accounting appears mainly as a sample filter or a control, and the
  topic is not one the journal otherwise publishes. A K2 failure by sample
  split scores 2.
- **1:** Accounting is only a label (K2) and nothing else ties the idea to
  the journal.

Accounting data used only to define the sample or the peer groups (for
example, segment membership that defines peers) is not capped at 3: score
the idea on its topic and core measure as above. It cannot earn 5.

## Descriptive ideas and the contribution cap

A descriptive idea can score 4 or 5 on contribution only if it validates a
measure that people doubt, is early on an important change, and shares its
data (`Blankespoor-deHaan-Li-2026-...`). Otherwise cap contribution at 3.
This covers measurement ideas as well as descriptive facts. When the idea
does not say whether these three hold, treat them as `not given`, ask, and
score contribution provisionally at 3.
