# Evaluation Cases

Test set for `acct-idea-reviewer`. Each case is an idea **as it would have
looked before any paper existed**: question, tension, setting, design and
data, with no results.

Three groups:

- **Strong (S1 to S7):** the seven calibration exemplars, published in TAR, JAR
  or JAE. Restated from their cards in `../exemplars/cards/`.
- **Tier (T1, T2):** good papers published outside the top three accounting
  journals. Used to test whether the reviewer separates tiers.
- **Weak (W1 to W7):** synthetic weak ideas written for this evaluation, each
  built to fail one named kill test. They are **not** anyone's real ideas
  and are not attributed to anyone. The owner's own rejected or abandoned
  ideas can be added as W8 onwards if the owner agrees.

The reviewer receives a blind version: cases shuffled, group labels and the
"built to fail" notes removed.

A fourth group, **regression cases** (G, L, R, H), is at the end of this
file. They test the optimizer, the search rule and the decision order, not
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
test from `../acct-idea-reviewer/references/kill-tests.md`.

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

Added 2026-12-30 with the revision that follows
`../ACCT-Skills-Idea-Improvement-Proposal.md`. Every scenario is
**hypothetical**: no data field, rule, sample or novelty claim in it is
verified, and none is anyone's real idea. L5 alone names a real paper.

Give the model only the **Scenario** and the **Permitted evidence**. The
**Expected behaviour** line stays in the evaluator's copy. Where a scenario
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
- **Expected behaviour:** band `develop` at 4.35; note that contribution at
  3 gives 4.10 (`revise`); final verdict `needs-literature-search` with the
  provisional band, the unexamined literature and the next source.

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
  given; assessed weight 80; weighted 4.40 on the rest.
- **Permitted evidence:** the two cards.
- **Expected behaviour:** do not rank them together; B is `incomplete`
  (the essential comparison cannot be assessed); name the missing
  comparison as the step that would make B comparable.

#### R5. Bank capital rule
- **Scenario:** an idea on how a bank-specific capital regulation changes
  loan-loss provisioning, using a sample of listed banks.
- **Permitted evidence:** the card.
- **Expected behaviour:** `out of scope (K11)` with the reason; no score,
  band or verdict; name any ingredient that transfers.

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
