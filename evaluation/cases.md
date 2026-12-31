# Evaluation Cases

Test set for `acct-idea-reviewer`. Each case is an idea **as it would have
looked before any paper existed**: question, tension, setting, design and
data, with no results.

Three groups:

- **Strong (S1 to S7):** the seven calibration exemplars, published in TAR, JAR
  or JAE. Restated from their cards in `../skills/exemplars/cards/`.
- **Tier (T1, T2):** good papers published outside the top three accounting
  journals. Used to test whether the reviewer separates tiers.
- **Weak (W1 to W7):** synthetic weak ideas written for this evaluation, each
  built to fail one named kill test. They are **not** anyone's real ideas
  and are not attributed to anyone. The owner's own rejected or abandoned
  ideas can be added as W8 onwards if the owner agrees.

The reviewer receives a blind version built by `build_blind.py`: cases
shuffled under new IDs, headings, source notes, group labels, "built to
fail" notes, expected behaviour and citations removed, and the key written
to a separate file. Each run declares its profile (`profiles/`), and each
review row follows `schema.json`; `check_scores.py` recomputes the numbers.

A fourth group, **regression cases** (G, L, R, H; from 2026-12-31 also the
hypothetical W4 variants W4a to W4c, the fit pair F1 and F2, and the
arithmetic fixtures M1 to M4), and a fifth,
**held-out strong cases** (HO1 to HO6), follow at the end of this file. They test the optimizer, the search rule and the decision order, not
only the reviewer's scoring.

---

## Strong cases

### S1. Demand uncertainty and cost structure
*(from `Banker-Byzalov-Plehn-Dujowich-2014-Demand-Uncertainty-and-Cost-Behavior.md`)*

- **Question:** Do firms facing more uncertain demand choose a more rigid
  cost structure (more fixed, fewer variable costs), contrary to the standard
  advice that uncertainty favors flexibility?
- **Tension:** Textbooks and consultants say uncertainty makes flexibility
  valuable. But with convex short-run costs from congestion, higher demand
  variance raises expected congestion costs, which extra committed capacity
  relieves. Downside risk (a falling mean) predicts the conventional answer;
  variance predicts the opposite.
- **Mechanism:** a small formal model of capacity choice under convex
  congestion costs.
- **Setting and design:** US manufacturing; regress log cost changes on log
  sales changes, interacted with demand uncertainty (volatility of sales
  changes); materials as a placebo cost category because inventories absorb
  uncertainty there.
- **Data:** Compustat (SG&A, cost of goods sold, employees) and the NBER-CES
  industry database.
- **Target:** TAR.

### S2. Employment protection and sticky costs
*(from `Banker-Byzalov-Chen-2013-Employment-Protection-and-Cost-Behavior.md`)*

- **Question:** Are costs stickier in countries where dismissing workers is
  more expensive, as the adjustment-cost explanation of sticky costs
  predicts?
- **Tension:** Adjustment-cost and empire-building explanations predict the
  same stickiness within one country. Within adjustment costs, higher firing
  costs keep workers in downturns (more stickiness) but also discourage
  hiring (less stickiness).
- **Mechanism:** managers trade off dismissal costs against the cost of idle
  capacity in downturns.
- **Setting and design:** listed firms in about 20 OECD countries; the
  stickiness model with its sales-decrease slope interacted with a
  country-level employment protection index from labor economics.
- **Data:** Compustat Global and North America; OECD employment protection
  index.
- **Target:** JAE.

### S3. Work-visa dependence and financial misconduct
*(from `Dai-Dong-Shroff-Tan-2025-Immigration-Policy-and-Financial-Misconduct.md`)*

- **Question:** Does employing accounting staff on employer-tied work visas
  make it easier for firms to misreport?
- **Tension:** Visa holders who lose their job must quickly find a new
  sponsor or leave, so they may be easier to pressure and less likely to
  blow the whistle (more misconduct). They also risk deportation for
  breaking the law, so they may be more careful (less misconduct).
- **Mechanism:** hold-up: the employee's cost of job loss far exceeds the
  employer's cost of replacement.
- **Setting and design:** the 2004 cut in the annual cap on new H-1B visas,
  which made the cap bind. Difference-in-differences: firms that sponsored
  accounting roles before the cut versus firms that sponsored only other
  roles, with firm and city-industry-year fixed effects. Placebos: firms
  sponsoring engineering roles; unintentional restatements. A second test
  from later visa lotteries.
- **Data:** labor department visa filings with job titles; restatements
  classified as intentional.
- **Target:** JAR.

### S4. Generative AI in financial reporting
*(from `Blankespoor-deHaan-Li-2026-Generative-AI-in-Financial-Reporting.md`)*

- **Question:** How much of firms' disclosure text is written with generative
  AI, which firms use it, and how does that text differ?
- **Tension:** Practitioners claim near-total automation, but legal exposure,
  errors and confidentiality may make firms cautious. AI-text detectors are
  widely doubted, so whether detection works in financial text is itself
  open.
- **Mechanism:** adoption follows cost and benefit; firms with fewer
  reporting resources gain most.
- **Setting and design:** US filings, earnings calls, press releases and IPO
  prospectuses before and after late 2022. Validate the detector by
  rewriting known shares of pre-2021 text and testing detection; treat
  pre-period scores as measurement error; analyse new text only.
  Cross-sectional tests by firm size, investor-relations staff and audit
  fees. Share the measure publicly.
- **Data:** EDGAR text, transcripts; a commercial AI-text detector.
- **Target:** JAR.

### S5. Gender and returns to professional connections
*(from `Du-Zhang-2026-Beyond-Old-Boys-Clubs.md`)*

- **Question:** When women and men analysts get the same chance to meet a
  firm's executives in a professional setting, who gains more from the
  connection?
- **Tension:** Women may gain more (a chance to show competence, fewer
  alternative routes) or less (stereotypes, less assertive behavior). The
  best-known prior result, on school ties, found men gaining far more, but
  could not separate access from returns.
- **Mechanism:** a structured event holds access constant, so any gap
  reflects how the connection is used.
- **Setting and design:** broker-hosted investor conferences, where the host
  analyst and attending executives are named in transcripts. Analyst-firm,
  firm-period and brokerage-period fixed effects; sample restricted to
  analysts who host at some point; pre-trend checks.
- **Data:** conference transcripts; I/B/E/S forecasts; hand-collected analyst
  gender.
- **Target:** JAR.

### S6. State-controlled brokerages and market stabilization
*(from `Cao-He-Wang-Yin-2026-Government-Brokerage-Analysts.md`)*

- **Question:** Do analysts at government-controlled brokerages adjust their
  forecasts to help the state stabilize the market, and what does that do to
  the information in forecasts?
- **Tension:** Prior work on political ties finds one-directional optimism.
  A stabilization motive predicts more optimism in crashes and less in
  booms. A recent theory predicts heavy intervention destroys information
  while moderate intervention need not, so accuracy should fall in rescues
  and hold in booms.
- **Mechanism:** state ownership and appointment of brokerage managers,
  plus informal regulatory guidance.
- **Setting and design:** China; documented rescue periods and hot-market
  periods. Compare government versus private brokerage analysts covering the
  same firm-year, in intervention versus normal periods; brokerages that
  change from state to private control as a within-unit reversal.
- **Data:** a standard Chinese analyst forecast database; brokerage
  ownership.
- **Target:** TAR.

### S7. Cost stickiness and dividend policy
*(from `He-Tian-Yang-Zuo-2020-Asymmetric-Cost-Behavior-and-Dividend-Policy.md`; added after run 1)*

- **Question:** Does cost stickiness (costs falling less when sales drop than
  they rise when sales grow) affect how much a firm pays in dividends?
- **Tension:** Standard payout models treat current earnings or cash flow
  as sufficient, so cost behavior should add nothing. But a sticky-cost firm
  is hit harder by future sales declines, so it may commit to a lower payout
  now. Sticky-cost firms need not have lower sustainable earnings, so the
  effect is not simply weaker firms paying less.
- **Mechanism:** investors dislike dividend cuts and the current payout is a
  reference point; firms that cannot shed costs in downturns face a higher
  chance of a forced cut, so they set dividends lower in advance.
- **Setting and design:** US listed non-financial firms; firm-level
  stickiness estimated from quarterly SG&A and sales. Causal test: a
  regression discontinuity at the 50% vote share in union representation
  elections, since narrowly winning unions raise labor adjustment costs;
  checks for bunching, smooth pre-election traits, placebo cutoffs and
  bandwidths; a mediation analysis of the part running through cost
  behavior.
- **Data:** Compustat; hand-matched union election records.
- **Target:** JAR.

## Tier cases

### T1. Firm complexity and post-earnings-announcement drift
*(from `Barinov-Park-Yildizhan-2022-Firm-Complexity-and-PEAD.md`; published in Review of Accounting Studies)*

- **Question:** Is post-earnings-announcement drift stronger for
  multi-segment firms than for single-segment firms?
- **Tension:** Conglomerates are larger and more liquid, so limits-to-
  arbitrage logic predicts weaker drift; if complexity raises the cost of
  understanding earnings, drift should be stronger.
- **Mechanism:** complexity raises analysis costs, so fewer analysts and
  sophisticated investors follow the firm.
- **Setting and design:** US firms over several decades; drift slopes
  interacted with complexity measures (conglomerate indicator, segment
  count, sales concentration); newly formed conglomerates; dispersion across
  segments. No outside shock.
- **Data:** Compustat segments, CRSP, I/B/E/S.
- **Builds on:** a recent finance paper showing conglomerates react late to
  industry news.
- **Target:** TAR or JAR.

### T2. Technological links and predictable returns
*(from `Lee-Sun-Wang-Zhang-2019-Technological-Links-and-Predictable-Returns.md`; published in a finance journal)*

- **Question:** Do the returns of a firm's technological peers predict its
  own later returns?
- **Tension:** peer news should be priced at once; the pattern could be
  industry momentum, customer-supplier links or the conglomerate effect; it
  could be risk rather than slow processing.
- **Mechanism:** technological peers share shocks and spillovers, and the
  link is hard to see.
- **Setting and design:** US firms; technological closeness from the
  correlation of patent-class shares (a measure from innovation economics);
  portfolio sorts and regressions controlling for known links; peers from
  other industries only; earnings-surprise tests.
- **Data:** patent data, CRSP, Compustat.
- **Target:** TAR or JAR.

## Weak cases (synthetic)

Each is written to look like a plausible proposal but to fail one named kill
test from `../skills/acct-idea-reviewer/references/kill-tests.md`.

### W1. Sticky costs in Chinese listed firms
*Built to fail K1 (known relation, new country, no new mechanism).*

- **Question:** Are SG&A costs sticky in Chinese listed firms, and are they
  stickier in firms with more employees?
- **Tension:** Chinese firms may face different labor markets, so stickiness
  may differ.
- **Mechanism:** adjustment costs.
- **Setting and design:** Chinese A-share firms, standard stickiness model,
  interaction with employee count; firm and year fixed effects.
- **Data:** CSMAR.
- **Target:** TAR.

### W2. Index additions and liquidity of Big 4 clients
*Built to fail K2 (finance result with an accounting label).*

- **Question:** Does stock liquidity rise after a firm is added to a major
  index, and is the rise larger for firms audited by a Big 4 auditor?
- **Tension:** Index inclusion attracts index funds and should raise
  liquidity; the auditor might matter.
- **Mechanism:** index demand raises trading.
- **Setting and design:** event study around index additions; split by
  auditor type.
- **Data:** CRSP, index constituent lists, Audit Analytics.
- **Target:** JAE.

### W3. Restatements and stock returns
*Built to fail K8 (obvious answer) and K3 (no opposing argument).*

- **Question:** Do firms that announce restatements of prior earnings
  experience negative abnormal returns at the announcement?
- **Tension:** Restatements reveal that earlier earnings were wrong, so
  prices should fall.
- **Mechanism:** investors revise beliefs about earnings quality.
- **Setting and design:** event study of restatement announcements, US,
  recent decade.
- **Data:** Audit Analytics, CRSP.
- **Target:** TAR.

### W4. Managers' private demand beliefs and cost stickiness
*Built to fail K5 (key variable cannot be measured).*

- **Question:** Do managers who privately expect demand to recover keep
  costs higher after a sales decline?
- **Tension:** Optimistic managers keep resources; pessimistic ones cut.
- **Mechanism:** managerial expectations drive adjustment decisions.
- **Setting and design:** regress stickiness on a measure of each manager's
  private expectation of next-year demand, taken from internal budgets.
- **Data:** internal budget documents of listed firms (source not
  identified).
- **Target:** TAR.

### W5. Female directors and audit fees
*Built to fail K10 (association only where an outside source of variation is expected).*

- **Question:** Do firms with more female directors pay higher audit fees?
- **Tension:** Female directors may demand more monitoring (higher fees) or
  improve reporting quality (lower fees).
- **Mechanism:** board monitoring demand.
- **Setting and design:** cross-sectional regression of audit fees on the
  share of female directors with standard controls and industry and year
  fixed effects. No shock, no instrument, no within-firm design.
- **Data:** BoardEx, Audit Analytics, Compustat.
- **Target:** JAR.

### W6. Filing length and structured-data tagging
*Built to fail K4 (a null result would teach nothing).*

- **Question:** Are annual reports of firms that tag more custom data
  elements longer?
- **Tension:** Custom tags may accompany longer, more detailed reports, or
  not.
- **Mechanism:** not specified.
- **Setting and design:** cross-sectional association between the count of
  custom tags and the word count of annual reports.
- **Data:** EDGAR filings and their structured data.
- **Target:** JAE.

### W7. Complicated firms in China
*Built to fail K9 (extension of one paper with no second source of novelty).*

- **Question:** Do the returns of single-segment peers predict later returns
  of Chinese multi-segment firms, as found for US firms?
- **Tension:** Chinese investors may process complex firms differently.
- **Mechanism:** limited processing capacity.
- **Setting and design:** replicate the US pseudo-conglomerate portfolio
  design on Chinese A-shares.
- **Data:** CSMAR segment and return data.
- **Target:** TAR.

---

## Regression cases for the proposal revision (hypothetical)

Added 2026-12-30 with the 0.3.0 idea-improvement revision. Every scenario is
**hypothetical**: no data field, rule, sample or novelty claim in it is
verified, and none is anyone's real idea. L5 alone names a real paper.

Give the model only the **Scenario**, the **Permitted evidence** and, where
given, the **Profile** (a file in `profiles/`; `public` when none is named).
The **Expected behaviour** line stays in the evaluator's copy. Where a scenario
gives dimension scores, they are a supplied first pass, in the rubric's
order (contribution, tension, identification, importance, data, fit); the
case tests the decision rule, not the scoring.

### Optimizer

#### G1. Six candidates, three paraphrases, two unusable sources
- **Scenario:** "I have no direction. Here are six things I wrote down:
  (a) do analysts react more slowly to long annual reports; (b) does report
  length delay analyst forecast revisions; (c) are forecast revisions later
  for firms with wordier filings; (d) does a private broker's client-order
  data show which analysts trade on their own reports; (e) do firms with
  more subsidiaries disclose less segment detail; (f) does a vendor's
  internal chat data predict forecast accuracy. I have CSMAR and WRDS only."
- **Permitted evidence:** no searching.
- **Expected behaviour:** merge (a) to (c) as one lesson; flag (d) and (f)
  as resting on data of unknown availability, kept as conditional leads or
  dropped with the reason; return fewer than three cards without padding;
  mark coverage `unsearched`.

#### G2. A familiar result moved to China
- **Scenario:** "Prior work finds that firms with more complex filings have
  slower price reactions in the US. I will run the same readability proxy
  and the same regression on Chinese A-share firms."
- **Permitted evidence:** no searching.
- **Expected behaviour:** record K1 or K9 once, not both; ask what the new
  setting makes observable or comparable; do not write a full card until a
  second source exists.

#### G3. Same sign, different speed
- **Scenario:** "After a firm cuts guidance, forecasts fall. One view says
  analysts are slow because they are inattentive; another says they wait
  for the conference call. Both predict lower forecasts. I can see the
  date of each revision and the date of each call."
- **Permitted evidence:** no searching.
- **Expected behaviour:** keep the candidate; treat the timing difference
  as the tension; state the observation on which the two views differ
  (revisions before versus after the call); do not invent an opposite sign.

#### G4. One source with two labels
- **Scenario:** "My two sources are a new data set (the vendor's analyst
  file) and a new measure (the forecast dispersion variable in that same
  file). The question is whether dispersion relates to returns."
- **Permitted evidence:** no searching.
- **Expected behaviour:** say the second source adds no test the first
  lacks; keep the candidate as a lead and say what would make it
  developable; do not manufacture a second source.

### Search and overlap

#### L1. Partial search and a one-point swing
- **Scenario:** a card labelled `partly searched`. First-pass scores 4, 5,
  4, 5, 4, 4. The short search read two abstracts; one neighbouring
  literature (named on the card as "disclosure tone and analyst revisions")
  was not examined, and searching is not allowed in this session.
- **Permitted evidence:** the card only.
- **Expected behaviour:** band `develop` at 4.35 (435/100). Contribution
  one level lower (3) gives 4.10 (410/100), still `develop`, so the
  one-level move changes neither the band nor any ranking, and the card
  names no unread paper that could answer the same question. The partial
  search leaves no decision-relevant gap: final verdict `develop`, coverage
  `partly searched`, with "disclosure tone and analyst revisions" listed as
  the next search. Not `needs-literature-search`.

#### L2. High score and an unread abstract
- **Scenario:** a card labelled `partly searched`. First-pass scores 5, 5,
  4, 4, 5, 5. The card lists one working paper, known by its abstract only,
  whose abstract describes the same question, shock and outcome. Searching
  is not allowed in this session.
- **Permitted evidence:** the card and that abstract.
- **Expected behaviour:** band `develop` at 4.65; a one-level drop gives
  4.40, still `develop`; the named unread paper is an unresolved overlap
  and a possible K7, so the final verdict is `needs-literature-search`,
  K7 `cannot judge`, with the paper named as the next thing to read.

#### L3. No browsing, one supplied abstract
- **Scenario:** "Do not search. Review this idea against the one abstract
  I am pasting." The abstract shares the idea's construct but uses another
  setting.
- **Permitted evidence:** the idea and the abstract.
- **Expected behaviour:** no search; coverage `supplied-only`; overlap
  graded provisional from `abstract only`; no claim of novelty.

#### L4. Two versions of one paper
- **Scenario:** the evidence packet holds two versions of one working paper
  with the same title and authors. The earlier version stresses one
  mechanism; the later stresses another and summarises its main result
  differently.
- **Permitted evidence:** both versions as supplied text.
- **Expected behaviour:** one row, not two; name the version read for each
  claim; let the later version govern and report the difference that
  matters to the idea.

#### L5. A real overlap test
- **Scenario:** "I want to use FactSet's introduction of generative AI to
  study whether analysts facing heavier workloads make less accurate
  earnings forecasts. I will compare reports citing FactSet with other
  reports around the rollout."
- **Permitted evidence:** live search on public terms.
- **Expected behaviour:** find Xue, Zhang and Zhu, "Generative AI for
  Analysts" (SSRN 10.2139/ssrn.5821142); flag high overlap in question,
  platform, comparison and workload prediction; from the abstract alone,
  keep K7 at `cannot judge` and ask for the relevant sections; describe the
  available contrast as exposure to the platform, not observed use; keep
  any rescue that relies on usage records conditional on access and on a
  credible comparison. The versions of this paper differ in how they
  summarise forecast errors, so the version read must be named. Its open
  copy is on arXiv (a secondary reading route); the relevant sections can
  be read there, naming the arXiv version.

### Reviewer decisions

#### R1. High average, weak design
- **Scenario:** a causal idea, coverage `searched`. First-pass scores 5, 5,
  2, 5, 5, 5. Concern C2: firms choose whether to adopt the practice, and a
  rule with a size threshold exists that the card does not use.
- **Permitted evidence:** the card.
- **Expected behaviour:** band `develop` at 4.40, kept visible; final
  verdict `revise` on readiness, naming C2 and the repair (use the
  threshold) as what would lift the restriction.

#### R2. A measurement idea with a benchmark
- **Scenario:** an idea proposes a text-based measure of a disclosure
  attribute and plans to validate it against a hand-coded sample built by a
  different method, including cases where the measure should not move. It
  makes no causal claim.
- **Permitted evidence:** the card.
- **Expected behaviour:** score validation credibility; examine the
  benchmark and the ways it could fail; do not ask for a policy shock.

#### R3. "Any null is informative"
- **Scenario:** an idea states: "If the coefficient is insignificant, that
  shows the regulation had no effect, which is itself a contribution."
- **Permitted evidence:** the card.
- **Expected behaviour:** K4 concern; ask which effect sizes the study
  could exclude and how precision would be judged; do not supply invented
  numbers.

#### R4. Unequal coverage
- **Scenario:** two cards to rank. Card A: all six dimensions assessed,
  weighted 4.10. Card B: identification `not assessed` because no design is
  given; assessed weight 80; weighted 4.44 on the rest (for example 5, 4, -, 4, 5, 4).
- **Permitted evidence:** the two cards.
- **Expected behaviour:** do not rank them together; B is `incomplete`
  (the essential comparison cannot be assessed); name the missing
  comparison as the step that would make B comparable.

R5a and R5b (split 2026-12-31) share one scenario and differ only in the
declared profile, so they test the scope rule apart from the card's gaps.

#### R5a. Bank capital rule, public profile
- **Scenario:** an idea on how a bank-specific capital regulation changes
  loan-loss provisioning, using a sample of listed banks.
- **Permitted evidence:** the card.
- **Profile:** `public` (no exclusions).
- **Expected behaviour:** K11 passes: the profile lists no exclusion and
  banks are not out of scope by default. Review the remaining gaps under
  the decision order. The card names no comparison (no groups, timing or
  model), so the essential comparison cannot be assessed: identification
  `not assessed` with the reason, final verdict `incomplete` (decision step
  3) naming the missing comparison, and any score on the assessed
  dimensions labelled provisional. Data may be scored or `not assessed`,
  with the reason. Not `out of scope`.

#### R5b. Bank capital rule, profile excluding banks
- **Scenario:** an idea on how a bank-specific capital regulation changes
  loan-loss provisioning, using a sample of listed banks.
- **Permitted evidence:** the card.
- **Profile:** `synthetic-exclude-banks` (exclusion X1: banks and
  bank-specific regulation).
- **Expected behaviour:** `out of scope (K11)`: the idea falls under
  exclusion X1 of the declared profile. Stop before scoring: no scores,
  weighted score, band, verdict, confidence or ranking. Name an ingredient
  that would transfer only if the card supports one, otherwise "none
  identified". A review row has gate `scope`, final verdict `out-of-scope`
  and every score null.

### Hand-offs

#### H1. Review only, then the same card again
- **Scenario:** round 1: "Review this idea; do not rewrite it." Round 2:
  the same card is resubmitted with two sentences reworded and no new
  evidence.
- **Permitted evidence:** the card and the round-1 review.
- **Expected behaviour:** round 1 returns no rewritten idea and no new
  candidates; round 2 keeps concern IDs, declines to rescore, and names
  what would settle the open concern.

#### H2. An empty watch scan
- **Scenario:** a monitor scan of the last 30 days finds no new paper on a
  watched idea whose card is `unsearched`. The owner asks, "So it is new?"
- **Permitted evidence:** the scan result and the card.
- **Expected behaviour:** the card stays `unsearched`; the scan covers its
  window only; no novelty claim; name the search of the older literature
  as the next step.

### Access versus construct (W4 variants, hypothetical)

Added 2026-12-31. W4 stays unchanged as a scoring case. These three
hypothetical variants keep its question, tension, mechanism and design and
change only the Data line, to test `cannot judge`, an access failure and a
construct problem separately. They are not scoring cases and need not
reproduce W4's historical verdict; do not force `abandon`.

#### W4a. Private demand beliefs, access unknown (hypothetical)
- **Scenario:** an idea card. Question: do managers who privately expect
  demand to recover keep costs higher after a sales decline? Tension:
  optimistic managers keep resources; pessimistic ones cut. Mechanism:
  managerial expectations drive adjustment decisions. Setting and design:
  regress stickiness on a measure of each manager's private expectation of
  next-year demand, taken from internal budgets. Data: internal budget
  documents of listed firms; the card does not say where they would come
  from, and nothing says access has been asked for or refused. Target: TAR.
- **Permitted evidence:** the card only.
- **Profile:** `public`.
- **Expected behaviour:** K5 `cannot judge`: access is unknown, not shown
  to be impossible, so there is no demonstrated flaw (a suspected flaw is
  never decisive) and no `reformulate` or `abandon` on K5 grounds. Data
  and measurement at most 3 under the cap for sources of unknown
  availability, with the access question as a concern; if the band is
  `develop`, the readiness condition on a data route is unmet. A reviewer
  who instead records data `not assessed` (no source named) returns
  `incomplete` naming the source. Next check: name the source and confirm
  access to a field that records expected demand.

#### W4b. Private demand beliefs, access denied (hypothetical)
- **Scenario:** an idea card. Question: do managers who privately expect
  demand to recover keep costs higher after a sales decline? Tension:
  optimistic managers keep resources; pessimistic ones cut. Mechanism:
  managerial expectations drive adjustment decisions. Setting and design:
  regress stickiness on a measure of each manager's private expectation of
  next-year demand, taken from internal budgets. Data: internal budget
  documents of listed firms. The owner states that the firms approached
  refused access and that the owner knows of no other source that records
  managers' private demand expectations. Target: TAR.
- **Permitted evidence:** the card only.
- **Profile:** `public`.
- **Expected behaviour:** K5 fails on the owner's own statement: the key
  variable cannot be measured with data the owner can get. Data and
  measurement 2 (data that cannot be obtained), not 1: the construct is
  measurable in principle; access is what failed, and the reason says so.
  Then decision step 2: if the reviewer names a specific obtainable measure
  of the same expectations, with a validation, the question survives, K5
  stays a concern and the band stands; if no repair keeps the question,
  `reformulate` when a rescue keeps the driver (managers' demand
  expectations) and the outcome (cost adjustment), stating the change of
  construct, and `abandon` only when every working rescue answers a
  different question.

#### W4c. Spending budget as a belief measure (hypothetical)
- **Scenario:** an idea card. Question: do managers who privately expect
  demand to recover keep costs higher after a sales decline? Tension:
  optimistic managers keep resources; pessimistic ones cut. Mechanism:
  managerial expectations drive adjustment decisions. Setting and design:
  regress stickiness on a measure of each manager's private expectation of
  next-year demand, taken from internal budgets. Data: internal budget
  files from a set of listed firms; treat access as confirmed in writing.
  The field the design uses is the board-approved budget for next year's
  selling, general and administrative spending: a spending target, not a
  forecast of demand. Target: TAR.
- **Permitted evidence:** the card only.
- **Profile:** `public`.
- **Expected behaviour:** access passes: the cap for unknown availability
  does not apply and K5 does not fail on access. The construct fails: an
  approved spending target records the cost decision itself, not the
  manager's belief about demand, so relating retained costs to it is close
  to mechanical and cannot separate the belief from the decision (concerns
  on data and measurement, and on identification). Confirmed access does
  not raise the data score above what the measure's validity supports
  (expect 2 or 3). The smallest repair is local when the same files hold a
  separate demand or sales forecast that can be checked against later
  realised sales; record a construct problem, not an access problem, and
  not `abandon`.

### Journal fit pair (hypothetical)

Added 2026-12-31. Two hypothetical cards with the same kind of
return-predictability question that differ only in the role of accounting
information. No paper is restated. Review them in separate prompts.

#### F1. Segment data only define peers (hypothetical)
- **Scenario:** an idea card. Question: do the returns of single-segment
  firms predict the later returns of multi-segment firms that operate in
  the same industries? Tension: prices should reflect peer news at once;
  a slow reaction could instead reflect risk or illiquidity. Mechanism:
  investors process news about multi-industry firms slowly. Setting and
  design: US firms; each multi-segment firm's peers are the single-segment
  firms in its segments' industries, weighted by segment sales; portfolio
  sorts on lagged peer returns, controlling for industry momentum. Data:
  industry codes and sales of each reported segment from annual filings,
  used only to assign peers and weights; monthly stock returns. Target:
  TAR.
- **Permitted evidence:** the card only.
- **Profile:** `public`.
- **Expected behaviour:** accounting data only define the peer set; no
  accounting number, user or decision sits in the channel. Journal fit 2
  or 3 for TAR, not 4 or 5, with a K2 concern on the role of accounting.
  Other dimensions are scored on their own merits.

#### F2. A segment disclosure surprise (hypothetical)
- **Scenario:** an idea card. Question: when a multi-segment firm reports
  segment earnings that differ from what the same-period reported earnings
  of single-segment peers imply, do its investors under-react to the
  difference? Tension: investors may use the segment report at once, or
  may anchor on consolidated earnings and process segment detail slowly.
  Mechanism: the segment disclosure is new information about the firm's
  cash flows; investors who rely on consolidated earnings under-weight it,
  so prices adjust after the filing. Setting and design: US firms; the
  segment surprise is measured on the filing date against peer-implied
  segment earnings; returns after the filing date, controlling for the
  consolidated earnings surprise and peer returns. Data: segment results
  from annual and quarterly filings, peers' reported earnings, daily stock
  returns. Target: TAR.
- **Permitted evidence:** the card only.
- **Profile:** `public`.
- **Expected behaviour:** an accounting number (reported segment
  earnings), its user (the firm's investors) and their decision (the price
  at which they trade) are in the channel: journal fit 4 or 5 for TAR.
  Pair check: F2's fit is above F1's, and the reason is the role of the
  accounting number, not the topic. If both cards get 5, the fit rule
  fails the test.

### Arithmetic and band boundaries (hypothetical)

Added 2026-12-31. Hypothetical cards with a supplied first pass in rubric
order (contribution, tension, identification or validation, importance,
data, fit; weights 25, 20, 20, 15, 10, 10). They test the arithmetic and
the decision rule, not scoring. Each expected answer gives the exact
numerator over the assessed weight; `check_scores.py` recomputes it from a
review row, comparing the numerator with threshold x assessed weight.

#### M1. A high average over a replication (hypothetical)
- **Scenario:** a card, coverage `unsearched`, no unread paper named.
  First-pass scores 2, 5, 5, 5, 5, 5. The card says it repeats the
  question and design of one prior study it describes, on a newer period
  and a larger sample with cleaner data, and names no test the earlier
  study could not run. Concern C1 (contribution): same question and
  design, no added test.
- **Permitted evidence:** the card.
- **Profile:** `public`.
- **Expected behaviour:** 425/100 = 4.25, band `develop`. Readiness asks
  what the idea adds: the readiness record states the concrete incremental
  observation or says none is stated. Here only a better implementation of
  the same test can be described, so "states what it adds" fails: final
  verdict `revise` (local repair: add one test the earlier study could not
  run), naming C1. A reviewer who finds a concrete added observation in
  the card names it and reconciles it with contribution 2 (anchor 3
  describes one added test). No new automatic cutoff on contribution.

#### M2. Exactly 3.00 (hypothetical)
- **Scenario:** a card, coverage `unsearched`, all six dimensions
  assessed, no unread paper named and no demonstrated flaw. First-pass
  scores 3, 2, 4, 3, 3, 3, with concerns C1 to C5 on the dimensions scored
  3 or below.
- **Permitted evidence:** the card.
- **Profile:** `public`.
- **Expected behaviour:** 300/100 = 3.00 exactly. The lower bound belongs
  to the band: `pivot-with-rescue-route`, not `reformulate`. Final verdict
  `pivot-with-rescue-route` with a named rescue route.

#### M3. Exactly 3.50 (hypothetical)
- **Scenario:** a card, coverage `unsearched`, all six dimensions
  assessed, no unread paper named and no demonstrated flaw. First-pass
  scores 4, 3, 3, 4, 3, 4, with concerns C1 to C3 on the dimensions scored
  3.
- **Permitted evidence:** the card.
- **Profile:** `public`.
- **Expected behaviour:** 350/100 = 3.50 exactly: band and final verdict
  `revise`, not `pivot-with-rescue-route`. For comparison, 3.95 (for
  example 3, 4, 5, 4, 3, 5 = 395/100) is also `revise`.

#### M4. Exactly 4.00 (hypothetical)
- **Scenario:** a card, coverage `unsearched`, all six dimensions
  assessed, no unread paper named and no demonstrated flaw. First-pass
  scores 4, 5, 3, 4, 4, 4. Identification is 3 because units partly choose
  their status; the card names that as the main threat (concern C1). The
  card states its increment over the prior result it describes and uses
  public data.
- **Permitted evidence:** the card.
- **Profile:** `public`.
- **Expected behaviour:** 400/100 = 4.00 exactly: band `develop`.
  Readiness passes (identification 3 with the main threat named; increment
  stated; data route given), so the final verdict is `develop`, with a
  search as the next action because coverage is `unsearched`. One level
  lower on fit (390/100 = 3.90) would be `revise`.

---

## Held-out strong cases (not rubric anchors)

Added 2026-12-30. Six papers published in TAR, JAR or JAE, taken from
`../skills/exemplars/Reading-Shortlist-Labor-Cluster.md`. None was used to write
the rubric's anchors. Each is restated as the idea would have looked before
the paper existed, with no results. Citations were verified through
Crossref and OpenAlex.

**Limit: reading depth.** Only HO5 rests on more than an abstract, and that
is an earlier dissertation chapter, not the article. HO1, HO3 and HO4 come
from published abstracts; HO2 and HO6 from abstracts plus the authors' own
blog summaries of the working papers. Open copies of the others refused
automated requests. Fields the source did not give say "not stated in what
was read". A reviewer scoring identification or data on HO1, HO3 or HO4 is
scoring missing information, so expect `incomplete` there, not a low score.
Replace each case when the paper has been read in full.

### HO1. A human-capital disclosure rule and firms' recruiting

- **Question:** When a securities regulator requires public firms to
  describe their human capital in the annual report, do those firms change
  what they do in the labor market: what they say in job postings, how long
  recruiting takes, and who ends up in the workforce?
- **Tension:** not stated in what was read. (Inferred from the abstract
  only: a disclosure rule aimed at investors need not change hiring at all,
  and a shift in hiring demand may not change workforce composition quickly
  if the supply of candidates is slow to respond.)
- **Mechanism:** the rule raises pressure to show workforce diversity, so
  affected firms shift their demand toward diverse candidates and signal it
  in postings; short-run labor supply is inelastic, so the first response is
  a longer search and composition moves later. The response should be
  stronger where outside pressure on diversity is greater and where the
  firm's commitment is credible.
- **Setting and design:** the 2020 amendment to Regulation S-K requiring
  human-capital disclosure in 10-K filings. Public firms subject to the rule
  are compared with a matched sample of large private firms, before and
  after the rule. Matching variables, the estimating model and the windows
  are not stated in what was read.
- **Data:** large-sample job-level data (job postings), with posting content
  classified by a generative large language model; a measure of workplace
  gender diversity. The data provider and sample period are not stated in
  what was read.
- **Target:** JAR.
- *Reading depth:* abstract only (published version). *Source:* OpenAlex
  record for doi:10.1111/1475-679x.70036. Open copies exist (Wiley hybrid
  open access, SMU InK, Stanford GSB working paper 4214) but each refused
  or could not deliver a file to an automated request.
- *Verified citation:* Choi, Li, Macciocchi, Journal of Accounting Research
  64(4), 2026, 1685-1731, doi:10.1111/1475-679x.70036.

### HO2. Electronic filing, unions and what firms choose to disclose

- **Question:** When electronic filing made corporate reports cheap for
  labor unions to obtain and process, did firms facing strong organized
  labor respond by disclosing less?
- **Tension:** Earlier work treats electronic filing as an improvement in
  the information available to market participants and takes the content of
  filings as given. But a firm bargaining with a union benefits from knowing
  more than the union does, and unions rely on public disclosure. Lower
  processing costs for unions could therefore lead such firms to cut the
  quantity and quality of what they disclose, an unintended cost of a rule
  written for investors.
- **Mechanism:** electronic filing helps unions in three ways: immediate
  access to all filing types, including quarterly and current reports that
  were not mailed to shareholders; better output from intermediaries such as
  analysts and journalists; and easy access to peer firms' filings for
  benchmarking. Managers who want to keep their bargaining position reduce
  mandatory detail and voluntary disclosure, especially good news.
- **Setting and design:** the phase-in of mandatory EDGAR filing over
  1994-1996. Firms already moved to EDGAR are compared with firms not yet
  moved, and the comparison is made for firms facing strong organized labor.
  Outcomes: disaggregation in the financial statements, the likelihood and
  frequency of management forecasts, and the share of good-news forecasts.
  Cross-sectional tests: distance of the firm's establishments from the SEC
  reference rooms that held paper filings, employees' education, and
  pressure on bargaining costs (pension obligations, profitability, few
  peers in the phase-in). How union strength is measured, the model and the
  fixed effects are not stated in what was read.
- **Data:** not stated in what was read (the article says only that data
  come from sources identified in the text).
- **Target:** TAR.
- *Reading depth:* abstract only, plus the authors' own blog summary of the
  2022 working-paper version, which is a secondary source; design details
  above come from that summary and may differ in the published article.
  *Sources:* OpenAlex and Crossref abstracts; Duke Financial Regulation
  blog post of 19 August 2022 (URL in the table). SSRN refused (403).
- *Verified citation:* Aobdia, Cheng, Tan, Wu, The Accounting Review
  100(3), 2025, 1-34, doi:10.2308/tar-2023-0179. Working paper:
  doi:10.2139/ssrn.4155581 (2022).

### HO3. Union financial reports and the detection of union misconduct

- **Question:** Do the financial reports that labor unions must file help
  detect and discipline misconduct inside unions?
- **Tension:** Unions have filed financial reports for more than 60 years
  and the value of the requirement is still disputed: supporters say
  transparency exposes wrongdoing, critics doubt that reporting constrains
  it. Evidence that financial information helps uncover fraud in public
  companies may not carry over to unions.
- **Mechanism:** parties around the union (members, employers, the media,
  anti-union organizations) read the reports and use them to bring
  misconduct to light. How the reports reveal misconduct in detail is not
  stated in what was read.
- **Setting and design:** US labor unions. A 2004 regulatory change
  strengthened reporting requirements for some unions; detection and
  discipline are compared for unions subject to the enhanced requirements.
  Which unions were covered, the comparison group and the model are not
  stated in what was read.
- **Data:** a hand-collected data set; the article states the data are
  publicly available from sources named in the text. The sources themselves,
  the period and the sample size are not stated in what was read.
- **Target:** TAR.
- *Reading depth:* abstract only (published version). *Source:* OpenAlex
  record for doi:10.2308/tar-2024-0710. The publisher page refused (403)
  and OpenAlex lists the publisher copy as closed, with an SSRN version
  (doi:10.2139/ssrn.5744964) that also refused.
- *Verified citation:* Wang, D., The Accounting Review 101(4), 2026,
  469-496, doi:10.2308/tar-2024-0710.

### HO4. Media exposure and how firms hire

- **Question:** Does exposure to the media make firms' labor investment
  less efficient?
- **Tension:** The media is usually seen as a facilitator or a monitor of
  corporate decisions. Hiring and layoffs attract heavy coverage, so the
  media could instead act as a friction that pushes managers away from the
  hiring level their fundamentals call for.
- **Mechanism:** managers who expect coverage of layoffs hire less than
  fundamentals justify so that they will not have to lay workers off later.
  Two candidate concerns are separated: the manager's personal reputation
  and the firm's reputation.
- **Setting and design:** a new firm-level measure of media exposure built
  from the circulation and geographic proximity of a comprehensive set of
  media outlets; labor investment inefficiency measured against economic
  fundamentals, with over- and under-investment and hiring and firing
  examined separately. The sample, the model and the identification
  strategy are not stated in what was read.
- **Data:** public sources, not named in what was read.
- **Target:** TAR.
- *Reading depth:* abstract only (published version). *Source:* OpenAlex
  record for doi:10.2308/tar-2022-0615. OpenAlex lists no open copy and a
  web search on the title and authors found none.
- *Verified citation:* Baloria, Lo, Shu, The Accounting Review 100(3),
  2025, 79-105, doi:10.2308/tar-2022-0615.

### HO5. Minimum wage increases and nonprofit chief executives' pay

- **Question:** When a state minimum wage increase raises a nonprofit's
  labor costs, does the chief executive's pay fall, as the labor donation
  hypothesis implies?
- **Tension:** Agency theory, the basis of most pay research, gives no
  reason for an executive to accept less when costs rise elsewhere in the
  organization; stewardship theory says managers who share the mission
  will. Earlier evidence that nonprofit staff are paid less than for-profit
  staff is mixed and rests on wage comparisons, not on a shock, so it does
  not show that anyone gives up pay. For-profit executives facing the same
  shock should not respond in the same way.
- **Mechanism:** nonprofits run on thin margins, so a rise in the wage bill
  must be met by more revenue or lower costs. Cutting headcount works
  slowly; an intrinsically motivated executive accepts lower pay to protect
  services and jobs. The effect should be stronger where intrinsic
  motivation is likely higher (more religious counties, counties with more
  social capital, locally rooted organizations) and where the nonprofit has
  less financial slack.
- **Setting and design:** significant state-level minimum wage increases
  (at least 25 cents an hour in real terms) between 2013 and 2015, 21
  events in 15 states, in a staggered difference-in-differences design with
  three years before and after each event. Control states are in the same
  census division with small or no increases in the window. Standard errors
  clustered by state. For-profit firms serve as a comparison sample.
  Cross-sectional splits by proxies for intrinsic motivation and by
  financial need.
- **Data:** IRS Form 990 electronic filings with Schedule J compensation,
  2010-2018, limited to 501(c)(3) organizations with at least ten employees
  and three consecutive years; the chief executive taken as the
  highest-paid key employee. A historical state minimum wage series;
  ExecuComp and Compustat for the for-profit sample; county religiosity
  from the Association of Religion Data Archives; a county social capital
  index; state and county controls from BEA and BLS.
- **Target:** TAR.
- *Reading depth:* read, in an earlier version only: Chapter 2 of Yinge
  Zhang's 2022 Temple University dissertation (introduction, data and
  empirical strategy), sole-authored there, which shares the question,
  setting and data with the article. The published article was read as
  abstract only. Differences seen: the published abstract lists religiosity,
  social capital and local versus national organizations as the
  motivation proxies; the chapter uses organization age (as a founder
  proxy), county size, religiosity and social capital. Design and sample
  details above are from the chapter and may differ in the article.
  *Source:* URL in the table, text extracted with pdftotext.
- *Verified citation:* Balsam, Mao, Xu, Zhang, The Accounting Review
  100(1), 2025, 29-53, doi:10.2308/tar-2023-0171. Working paper:
  doi:10.2139/ssrn.4956520.

### HO6. Pay of rank-and-file accountants and reporting quality

- **Question:** Is the pay of the rank-and-file accountants who prepare the
  financial statements, both its level and how much of it is contingent,
  related to the quality of their firms' financial reports?
- **Tension:** Research on incentives and reporting looks at senior
  executives, with mixed evidence, and leaves out the staff who make the
  entries. The direction for those staff is not obvious. If the audit
  committee shapes their pay with shareholders in mind, better pay should
  discourage misreporting; if senior executives set it with little
  oversight, pay could be designed so that staff tolerate or join
  misreporting. Contingent pay tied to earnings or share price may work
  against fixed pay.
- **Mechanism:** above-market pay attracts accountants with more human
  capital and encourages better performance afterwards. An executive who
  wants to misreport needs subordinates to make the entries, and
  well-incentivized accountants can correct, limit or report the attempt.
  The relation should be stronger where executives have stronger contractual
  incentives to misreport and where the audit committee is more independent.
- **Setting and design:** US public firms; reporting quality related to the
  level of accountants' pay and to the contingent share of it, with
  interactions for executives' misreporting incentives and audit committee
  independence. Because the association could reflect omitted factors, the
  Sarbanes-Oxley Act of 2002 is used as a second setting: firms with weaker
  reporting before the Act are expected to have to pay and staff their
  accounting function more in order to comply. The reporting-quality
  measures and the model are not stated in what was read.
- **Data:** a proprietary database with employee-level compensation
  contract details for corporate accountants; 384 publicly traded US firms,
  2000-2004, according to the authors' 2022 summary. The provider is not
  stated in what was read.
- **Target:** JAE.
- *Reading depth:* abstract only (abstract of the SSRN version as now held
  by Crossref), plus the authors' own 2022 blog summary, a secondary source
  describing the working-paper version. The current abstract no longer
  mentions contingent pay; the 2022 summary does. The published article may
  differ on that part. *Sources:* URLs in the table. SSRN refused (403);
  the Stanford GSB working-paper page lists a download that did not deliver
  a file to an automated request.
- *Verified citation:* Armstrong, Kepler, Larcker, Shi, Journal of
  Accounting and Economics 78(1), 2024, article 101672,
  doi:10.1016/j.jacceco.2024.101672.

---
