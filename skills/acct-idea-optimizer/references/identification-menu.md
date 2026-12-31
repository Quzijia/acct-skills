# Identification Menu

A neutral menu of designs. Each entry gives when it fits, the main threat, and
what makes it believable. No design is automatically acceptable: a referee
will ask what the specific design cannot rule out. Exemplar cards are in
`../../exemplars/cards/`. Name an estimator or test only after checking its
current literature; methods in this area move quickly.

## State the claim before choosing a design

For every card, write four things: who selects exposure (a regulator, the
firm, the analyst, chance), the comparison, the key assumption, and the
narrowest claim the design supports. The claim type sets what is needed:

| Main claim | The design must supply |
|---|---|
| Causal effect | Treatment, assignment, counterfactual, timing, and an answer to the main threat |
| Mechanism | A comparison where the channel and its strongest rival predict different patterns |
| Measurement or descriptive finding | An independent benchmark, or a test that would expose false positives, and coverage |
| Prediction or pricing | A time-stamped information set, a benchmark, later or held-out observations, known signals addressed |

A measurement idea needs validation, not a natural experiment. If the
design supports only an association, say so on the card rather than
claiming an effect. The reviewer scores against the same table
(`../../acct-idea-reviewer/references/rubric.md`).

## Difference-in-differences around a rule change

- **Fits:** a rule or shock that treats some units and not others, at a
  known date.
- **Main threats:** treated units on different trends; concurrent events;
  anticipation; treatment chosen by the units.
- **Staggered adoption:** with treatment at different dates, the classic
  two-way fixed-effects estimator can be biased when effects vary over time
  or across cohorts. Use an estimator built for staggered timing and show
  results by cohort and event time.
- **Ask also:** who was eligible, whether units could anticipate the rule,
  and which groups serve as comparison at each date. A pre-trend test with
  few periods or noisy outcomes has low power and can miss a real
  divergence; do not treat a flat pre-trend as proof.
- **Believable when:** treated and control share the main selection concern
  (recipe R1, `Dai-Dong-Shroff-Tan-2025-...`); pre-trends are flat; a placebo
  group and a placebo outcome each address one rival (R2); intensity comes
  from a detail of the rule (R5, `He-Liao-Wang-2022-...`).

## Regression discontinuity at a threshold

- **Fits:** a rule applies above a size, age or score cutoff.
- **Main threats:** firms sort around the threshold; other rules use the
  same threshold; few observations near it.
- **Believable when:** no bunching in the running variable; covariates
  smooth at the cutoff; results stable across bandwidths; placebo cutoffs;
  no other rule changes at the same cutoff. Close union elections
  (`He-Tian-Yang-Zuo-2020-...`, recipe R13) are now a common shock in this literature, so a new
  paper needs a new outcome or a new threshold.

## Instrumental variables

- **Fits:** an outside source of variation in the treatment that affects the
  outcome only through it.
- **Main threats:** the exclusion restriction fails; weak instruments;
  for examiner or judge designs, assignment that is not as random as assumed
  and the monotonicity assumption.
- **Believable when:** the institutional assignment process is documented;
  balance tests on pre-assignment traits; first stage strong;
  `Hegde-Ljungqvist-Raj-2022-...` (R6), with the caveat noted on its card.

## Matched samples

- **Fits:** treatment is chosen, and the comparison needs similar untreated
  units.
- **Main threat:** matching only balances observables; selection on
  unobservables remains.
- **Believable when:** combined with a shock or a within-unit change;
  balance shown; sensitivity to unobserved confounding reported. On its own,
  rarely enough for a top-three causal claim.

## Within-firm changes

- **Fits:** units change status (single to multi-segment, state to private
  control).
- **Main threats:** the change is chosen and may coincide with other
  changes; reverse causality.
- **Believable when:** the reversal goes both ways or the change is forced;
  `Cao-He-Wang-Yin-2026-...` and `Cohen-Lou-2012-...` (R4).

## Event studies

- **Fits:** the market's reaction to a dated announcement.
- **Main threats:** other news in the window; anticipation and leakage;
  event dates clustered in time, which correlates errors.
- **Believable when:** short windows, clean dates, cross-sectional
  predictions about which firms should react more.

**Timing designs with repeated actors** (for example, analysts revising
after a guidance cut and a later call): use variation in the gap between
the two events, keep actors who never revise in the risk set, treat
same-day ordering as unknown when times are missing, and separate calendar
delay from delay relative to the second event. A revision after the call
can reflect news from the call or the call drawing attention; without
these checks, keep the claim at timing association.

## Structural estimation

- **Fits:** the question needs a counterfactual or a parameter that reduced
  form cannot deliver.
- **Main threats:** results driven by functional form; opaque
  identification.
- **Believable when:** the moments that identify each parameter are stated;
  out-of-sample fit shown; key assumptions relaxed.

## Laboratory experiments

- **Fits:** the construct cannot be isolated in archival data (judgment,
  perception, a disclosure format).
- **Main threats:** the manipulation changes more than the construct;
  demand effects; participants unlike the population whose judgment matters.
- **Believable when:** manipulation checks; a pool that fits (auditors,
  managers, professional investors) or a reason why students or online
  workers suffice; a task rich enough to be credible.

## Field experiments

- **Fits:** an organisation will randomise a practice, or has done so.
- **Main threats:** spillovers between groups; the treatment bundles several
  changes; small or unusual samples; ethics approval.
- **Believable when:** randomisation documented, balance shown, bundled
  elements acknowledged; asking a new question of an existing randomisation
  (`Pairolero-et-al-2022-...`).

## Analytical models

- **Fits:** the question is about equilibrium behavior, optimal rules or a
  mechanism that data cannot isolate.
- **Main threats:** the result follows from an assumption; the model is too
  complex to show why the result holds.
- **Believable when:** the key assumption is defended in the setting; its
  relaxation is discussed; the model yields a prediction others can test
  (`Banker-Byzalov-Plehn-Dujowich-2014-...`).

## Random outside disruption

- **Fits:** an activity cannot be observed but can be disrupted (weather,
  outages, travel).
- **Main threats:** the disruption affects the outcome directly; small
  effects stretched to long horizons.
- **Believable when:** placebo windows predict nothing; two weakly related
  disruption measures agree (`Gustafson-Henry-Pisciotta-Kim-2025-...`, R7).

## Construct validity of the main measures

Every design rests on its measures. For each main measure, state what it is
meant to capture and how you will show it does:

- **Where it should and should not move:** validate against events
  (`Choy-Hope-2026-...`, R8).
- **Planted known amounts:** for detection tools (`Blankespoor-deHaan-Li-2026-...`, R9).
- **Measurement error correlated with treatment:** the worst kind; ask
  whether the proxy changes when the rule changes, for reasons unrelated to
  the construct.
- **Only completed cases observed:** add the failures (R10,
  `Harhoff-Wagner-2009-...`).
- **A standard proxy is not automatically valid** for a new construct.
