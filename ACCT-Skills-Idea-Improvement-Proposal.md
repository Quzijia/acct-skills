# Improving idea generation and review in ACCT-Skills

**Proposal for the existing five skills** · 30 December 2026 · [Reviewed revision `e4b5233`][repo]

## The decision this release should improve

A researcher brings three promising questions to a meeting. Which one deserves the next week of work, what could disprove its premise, and what can be checked before collecting a full sample?

**Start by fixing the handoff between idea generation and review.** Today a short search can move a card from `unsearched` to `partly searched` and remove the explicit requirement to investigate a potentially decisive paper. The review can then recommend investment on weaker evidence than the researcher expects.

Keep the existing five skills, the eight idea sources, the research scope and the six scoring weights for the next comparison. Give the Optimizer responsibility for producing genuinely different, testable questions. Give the Reviewer responsibility for deciding how much work the evidence justifies. Keep search depth, paper version and unresolved doubts visible as an idea moves between them.

| Priority | Change | What the researcher gains |
|---|---|---|
| First | Unify search instructions and handle unresolved overlap before a verdict | A short search cannot silently clear an idea for investment |
| First | Tie `develop` to the main claim and the evidence needed to support it | A compelling story cannot hide a design that answers a different question |
| Next | Strengthen candidate selection, mechanism tests and rescue decisions | Three genuinely different options, or a clear explanation of why fewer survived |
| Next | Compare the revision against the current version on unseen cases | Evidence about which changes improve decisions and which suppress worthwhile ideas |

**Reading guide.** Section 1 covers idea generation. Sections 2 and 3 specify when to search and how to review. Section 4 follows one idea through a revision. Section 5 maps each change to the files and tests that would verify it.

The wording and thresholds below are proposals for evaluation. The repository is unchanged. No new model benchmark was run.

## 1. Make the Optimizer produce better choices

### 1.1 Start with the belief that could change

The [source catalogue][sources] already offers eight ways to find a question and thirteen design recipes. Its most useful distinction is between the source of a question and the means of answering it. Two source labels alone can still describe a routine extension. Ask what would be lost if either source disappeared.

**Suggested text for the two-source rule in `idea-sources.md`**

> State the belief, unresolved disagreement or decision that motivates the question. Identify whose belief it is and label its basis as supplied, verified, inferred or unknown. If the belief is conjectural, present it as a hypothesis.
>
> Explain what the second source makes observable, comparable or distinguishable. Remove it mentally. If the same test and interpretation survive unchanged, continue looking for a useful second source. A data vendor, a different year or a borrowed label earns no credit by itself.
>
> A candidate with one useful source may remain a lead. Say what would make it developable. Never invent another source to complete a card.

Use the existing S1–S8 identifiers and names together. The exemplar cards use an older numbering scheme. Resolve the mapping once when importing a source from a card.

| Hypothetical pairing | What changes when the second source is removed? | Decision |
|---|---|---|
| A familiar disclosure question plus a new vendor carrying the same variables | Only the supplier changes | Merge with the existing lead |
| A disagreement about analyst attention plus time-stamped forecast revisions around competing announcements | The researcher loses the ordering needed to distinguish delayed updating from persistent disagreement | Keep if the timestamps can be verified |
| A claim about state ownership plus a China indicator | The design still cannot separate political incentives from ownership selection | Identify the institutional contrast before drafting a full card |

**Generate alternatives before selecting one.** Start from the same accounting decision and vary the reason an answer is unknown. For example, suppose a researcher wants to understand how analysts process revised earnings guidance. The following are hypothetical prompts, with novelty and data access still open.

| Starting point | Candidate question | First observation to seek |
|---|---|---|
| S8 · Invert an assumption | Could more precise guidance slow updating when the revision conflicts with a management narrative? | Cases where the numerical revision and accompanying language send opposing signals |
| S1 · Improve measurement | Does apparent forecast inertia arise because some analysts update the forecast range before the point estimate? | Time-stamped reports containing both ranges and point forecasts for the same horizon |
| S5 · Use an institutional difference | Does the timing of a correction depend on whether a firm must reconcile it with its prior guidance? | Verified differences in reconciliation duties and comparable corrections on either side of the rule |

Each row begins a different investigation. Apply the two-source rule before promoting any row to a card. If a data dictionary can settle a premise, check it before treating the premise as a puzzle.

### 1.2 Choose candidates by what they can teach

Keep the current minimum of six raw candidates across three question sources when the researcher has no direction. For a supplied idea, go directly to its weakest assumption. A request to review a single idea should never trigger a new brainstorming round.

Replace steps 4–8 of the [no-direction procedure][procedure] with the following sequence.

1. **Group candidates.** Compare the prior belief, accounting mechanism, source of variation and decisive observation. Merge candidates that would teach the same lesson using the same comparison. Keep a shared setting when the competing explanations genuinely predict different observations.
2. **Check scope and feasibility.** Apply the existing scope and quick tests. Flag a material data uncertainty. Separate an unverified source from a construct that cannot be measured.
3. **Check likely overlap early.** Use the available exemplar cards and recent monitor findings, then perform a short public search for each serious candidate when permitted. Reuse results for related candidates. A title is a lead. An abstract can justify further reading.
4. **Select up to three routes.** Prefer routes that would change different beliefs or distinguish different mechanisms. Explain the choice in one sentence per route. If two candidates rely on the same unverified data source, disclose that shared risk.
5. **Develop only the survivors.** Give each a card and one cheap check that could change the decision. If fewer than three survive, explain why and identify the missing ingredient. Keep numerical scores and final investment verdicts with the Reviewer.

**Keep the default output short.** Show a one-line list of raw candidates, the chosen cards and a short account of the most consequential rejection. Expand the search log or design discussion when needed. Preserve the distinction between a proposed test and a completed check.

### 1.3 Turn economic tension into a test

The [mechanism guide][mechanism] asks for opposing arguments. Keep them when they are credible. A study can also be valuable when two mechanisms predict the same sign but disagree about timing, persistence, incidence or which accounting number changes. Adjust K3 and the tension anchors together so these cases receive consistent treatment.

**Suggested replacement for the alternative-explanation instruction**

> Name the strongest plausible rival. Add a second only if it would change the design. For each explanation, predict an observable outcome under the same comparison. Identify the assumption that makes the predictions differ. If both explanations predict the proposed pattern, record the test as inconclusive and seek a different comparison.

For a measurement study, the tension may concern two interpretations of a proxy. For a predictive study, it may concern whether a signal adds information beyond what was available at the forecast date. Neither requires inventing an implausible opposite sign.

**Revise K4 at the same time.** Specify the effect size or interval that would change a decision, in units meaningful to the researcher. Explain how that threshold would be justified. If it is unknown, record what is needed to set it. A precise estimate that rules out economically meaningful effects can be informative. An imprecise estimate near zero leaves the question open. At the idea stage, ask for the planned interpretation and omit invented coefficients, base rates and power calculations. See [Lakens on equivalence bounds][lakens].

### 1.4 Tighten the idea card without adding a second form

Use the existing [idea card][card]. Replace broad prompts with questions that a reviewer can check. The following rows refine existing fields and can be shown together in a compact review.

| Card field | What the Optimizer should write |
|---|---|
| Research question and claim | Name the unit, population, outcome and claim type. Say what someone would learn if the study succeeds. |
| Prior belief and contribution | State the closest result, the remaining uncertainty and the proposed test that could resolve it. Mark an unsupported premise as provisional. |
| Two sources | Give the question source, the means source and the test lost without the latter. |
| Mechanism and rival | Name the actor, incentive or constraint, use of accounting information and observable response. Show where the rival predicts something different. |
| Design | State who selects exposure, the comparison, the key assumption and the narrowest claim the design supports. |
| Data and measures | For the variable most likely to fail, give its source, access status, unit, timestamp, join key and validation plan. Mark unknowns explicitly. |
| Literature | Carry forward the coverage label, closest paper and version, reading depth, unresolved overlap and date checked. |
| Next decision | Name one check, what would count as success, and what to do if it fails. |

For exploratory work, leave unverified fields open. The card should make missing evidence easy to find, without forcing a preliminary idea to look like a finished study.

## 2. Make search depth consistent across skills

### 2.1 Resolve the conflicting instructions

The [Optimizer entry][optimizer] calls for a short search per card. [Step 8 in the detailed procedure][ground] calls the full Searcher for each card. The [Reviewer workflow][reviewer] and [calibration rule][calibration] explicitly send only `unsearched` and `supplied-only` cases through the contribution sensitivity check. These instructions allow two agents to spend very different amounts of effort on the same request.

Put the definitions in [`evidence-and-privacy.md`][evidence]. Let both idea skills refer to those definitions. Keep the decision rule in `calibration.md`.

| Request | Search effort | Expected output |
|---|---|---|
| “Give me ideas” | Short pass for shortlisted candidates, shared across related ideas | Cards with explicit coverage and the largest remaining uncertainty |
| “Has this been done?” | Focused search of the question, including nearby terminology and working papers | Closest-work comparison, with each claim tied to what was read |
| “Which idea should I pursue?” | Reuse prior evidence, then resolve papers and gaps that can change the decision | Comparable verdicts, unresolved cases shown separately |
| “Use only the materials I supplied” | No external search | Assess what is supported and name any evidence needed to decide |

**Suggested text for the Reviewer entry**

> Form a provisional assessment from the card. Before deciding, check the closest-work record. For any coverage short of `searched`, ask whether a plausible change in contribution would change the verdict or ranking. Also check for a specific unread paper that could eliminate the contribution, even if a one-point change leaves the band unchanged.
>
> If either condition applies, investigate the named gap through the Searcher when permitted. Reuse verified work. If the gap remains material, return `needs-literature-search` with the provisional band when available, the unresolved question and the next source to read. A partial search with no decision-relevant gap need not trigger another full search.

A specific unresolved conflict overrides an optimistic coverage label. If a new paper appears after the last search, refresh the affected comparison before relying on the old label. An empty monitor scan cannot raise the coverage level.

### 2.2 Separate discovery from evidence

The [closest-work table][closest] already distinguishes likely overlap from a confirmed answer. Carry that distinction into K7. A matching title warrants investigation. A close abstract warrants a provisional warning. A decisive K7 finding requires reading the relevant question, setting, design and result and explaining why no incremental test survives.

Two targeted edits would improve discovery.

- **Preserve strong one-dimensional matches.** The [Searcher][searcher] normally screens for two shared dimensions. Retain an exact research question even across different settings and methods. Also retain a paper using the same scarce institutional shock as a design lead. Sharing a shock alone does not establish duplication.
- **Allow an open manuscript to establish what a specific version says.** The [source guide][searchsources] and [version finder][versions] exclude arXiv. For AI and accounting topics, allow it as a secondary route when authors and paper identity match. Record version, date and publication status. Count multiple versions once. Where versions differ, attribute the claim to the version actually read and check the published article if available.

### 2.3 A real overlap test for the next release

Give the Reviewer this hypothetical proposal.

> I want to use FactSet’s introduction of generative AI to study whether analysts facing heavier workloads make less accurate earnings forecasts. I will compare reports citing FactSet with other reports around the rollout.

A search should bring up Xue, Zhang and Zhu, *Generative AI for Analysts*. The [September 2026 revision][analystv2] discusses the workload channel. The [working paper, pp. 2–5][analystpdf] explains that the authors observe reports citing FactSet, with no direct observation of individual prompts or clicks. The [first version][analystv1] and revision also differ in how they summarize forecast errors.

**Expected review.** Flag high overlap in question, platform, comparison and workload prediction. If only the abstract is available, request the relevant sections before a final K7 decision. When those sections have been read, require a distinct incremental test before recommending this formulation. Describe the available contrast as platform exposure. Direct use would need separate evidence.

A proposed rescue using verified usage records should remain conditional on access and a credible comparison. Observing individual use would improve measurement while leaving selection into use unresolved. This case tests search, version control, contribution and identification in one pass.

## 3. Make the Reviewer decide what the design supports

### 3.1 Match the standard to the claim

The current [K10 boundary][k10] can pass a self-selected within-unit change or a single targeted placebo and then sets a floor of 3 on identification. Remove the automatic floor. Ask which competing explanation remains possible after the proposed test. Preserve the existing distinctions for causal, measurement and return-predictability work.

| Main claim | Evidence to request before substantial investment | Common reason to revise |
|---|---|---|
| Causal effect | A defined treatment, assignment process, counterfactual, timing and a specific response to the main threat | Voluntary adoption and a simultaneous change in demand could explain the same outcome |
| Mechanism | A comparison where the proposed channel and its strongest rival imply different patterns | Both channels predict the same heterogeneity |
| Measurement or descriptive finding | An independent benchmark or a test that would expose false positives, plus a coverage assessment | The proxy changes mechanically when the reporting format changes |
| Prediction or pricing | A time-stamped information set, credible benchmark, evaluation on later or held-out observations and a plan to address known signals | The signal uses data unavailable at the decision date or duplicates an existing predictor |

For a mixed study, assess the primary claim first. Keep secondary claims within the evidence they require. For a staggered policy change, ask about eligibility, anticipation, timing and comparison groups. A pre-trend test with low statistical power can miss meaningful divergence, as [Roth explains][roth]. A planned placebo deserves credit only for the rival it addresses.

### 3.2 Keep the score and the investment decision distinct

Keep the [existing weights][rubric] during the next test so the effect of the proposed rules can be isolated. The following arithmetic assumes all six dimensions are assessed. Scores appear in the repository’s order.

| Contribution | Tension | Identification | Importance | Data | Fit | Weighted score | Current score band |
|---:|---:|---:|---:|---:|---:|---:|---|
| 5 | 5 | 2 | 5 | 5 | 5 | 4.40 | `develop` |
| 4 | 5 | 4 | 5 | 4 | 4 | 4.35 | `develop` |
| 3 | 5 | 4 | 5 | 4 | 4 | 4.10 | `revise` |

Row one illustrates how a high average can conceal weak identification. Rows two and three show how a single contribution point can reverse the decision. These are score-band examples. Existing decisive-flaw overrides can already change the final verdict.

**Proposed decision order for `calibration.md`**

1. **Scope.** Apply K11 first. Keep out-of-scope ideas unscored and unranked.
2. **Demonstrated flaw.** State the concern ID and the evidence. If a specific repair preserves the question, describe the repair. If the original question cannot survive, apply the existing rescue and abandonment rules. Do not call a suspected flaw decisive.
3. **Missing basis.** Keep the existing 70% assessed-weight threshold. Also return `incomplete` when the primary claim, essential comparison or measurement basis cannot be assessed, even if other dimensions exceed 70%. Name the missing information. If literature is the only material gap, use the literature verdict instead.
4. **Overlap.** Apply the search rule in Section 2. Reassess K7 and contribution whenever new evidence arrives. Report the provisional band if it can be calculated.
5. **Readiness.** For a candidate in the `develop` band, require a defensible incremental test, a design suited to the primary claim and a credible route to the critical data. If a concrete unresolved issue blocks one of these, use `revise` for a local repair or `pivot-with-rescue-route` for a substantive change. State what would lift the restriction.
6. **Report.** Show the numerical band, final verdict, confidence and development potential separately. Give one next action with a stopping condition. Continue to avoid publication probabilities.

**Thresholds to test.** In the first trial, flag a contribution score below 4 or a claim-specific credibility score below 4 for explicit review before `develop`. Require a written reason for any exception. Compare against a version using only the qualitative readiness rule before adopting a permanent cutoff. A credible measurement paper should be judged on validation, without a demand for an unrelated natural experiment.

### 3.3 Rank only comparable ideas

The [current ranking rule][ranking] allows an assessed-weight gap of up to 20 points. A card missing the full identification dimension can therefore sit beside a fully assessed card. Both may clear the coverage threshold.

Compare the assessed dimensions, critical gaps and literature depth before sorting. Rank investment-ready ideas together. List unresolved ideas separately with the cheapest way to make each comparable. If a plausible one-point change reverses the ranking, explain the deciding evidence and report a tie until it is checked.

Keep research quality and outlet fit visible separately. In the near term, update the [journal notes][journals] using the [official JAE scope][jae] and remove the documentation-based cap after verification. In a later comparison, test reporting fit separately from the weighted score. Recalibrate the bands before changing the scoring denominator.

## 4. Show researchers how to rescue an idea

### 4.1 Distinguish a repair from a change of question

The [rescue guide][rescue] stops a candidate when access is unknown and the named commercial databases have no substitute. The [research scope][scope] also allows downloadable public records. Check that route before stopping. Keep data access, field availability and construct validity as separate questions.

| What the researcher knows | What the Optimizer should do |
|---|---|
| Access is unknown, but a specific source or public substitute could work | Keep a conditional lead. Name the source, field or example record to inspect. |
| A source exists, but its timing or unit is wrong | Explain the mismatch. Test a substitute against the original construct. |
| The only feasible proxy measures something different | Give the revised question a new card and identify the claim that was lost. |
| A verified paper already answers the question and no incremental test remains | Stop this formulation. Retain the useful ingredient for a different question. |

After one repair, send back the original concern ID, changed assumption, new evidence and remaining uncertainty. Reopen only the affected dimensions. If the change is purely verbal, stop and name what would resolve the concern. A change from a causal effect to a descriptive association must be visible to the researcher.

### 4.2 Worked example from a vague prompt to a pilot decision

**Hypothetical example.** The research setting and comparisons below illustrate the proposed behavior. No data fields, institutional facts, sample counts or novelty claims have been verified for this example.

**Researcher request**

> I have access to Chinese listed-company data. Can I study whether busy analysts make worse forecasts?

**Initial diagnosis.** “Busy analysts make worse forecasts” combines at least two stories. Analysts may update forecasts late because they are busy, or difficult firms may generate both heavy workloads and large forecast errors. A simple workload coefficient cannot distinguish the two.

**Candidate screen**

| Candidate | What it would teach | Disposition |
|---|---|---|
| Regress absolute forecast error on the number of firms covered | Describes an association between portfolio size and error | Keep as a benchmark |
| Examine whether forecasts remain stale when several covered firms report together | Tests whether the delay in incorporating earnings news varies with competing demands | Develop conditionally |
| Repeat the second comparison for state-owned firms | Adds a sample split without explaining why incentives or information should differ | Merge unless an institutional mechanism is supplied |

**Condensed card for the surviving idea**

| Field | Proposed content |
|---|---|
| Question | When earnings announcements compete for the same analyst’s attention, does the analyst update forecasts later, or does the revision remain less informative even after updating? |
| Sources | S2 supplies a limited-attention account. S1 supplies a proposed measure of delay from the sequence of announcements and forecast revisions. Without the sequence, stale forecasts and poor revisions are confounded. |
| Comparison | Within a focal firm’s announcement, compare covering analysts with different exposure to other announcements in their pre-existing portfolios. Preserve analysts who make no revision within the window. |
| Mechanism | Competing demands delay the incorporation of newly disclosed earnings. The gap in forecast quality should narrow after a revision if delay is central. |
| Rival | Difficult or correlated portfolios can create a persistent gap. The same-day announcements may also convey information about the focal firm. |
| Distinguishing observation | Compare time to first revision and the remaining forecast error over a common horizon. Report non-revision separately. A comparison among revisers alone can select unusually responsive analysts. |
| Claim limit | Portfolio selection and common industry news remain credible alternative explanations. The initial comparison supports a conditional association. A causal claim requires a stronger assignment argument. |
| Data check | Verify analyst identifiers, prior coverage, announcement availability times, forecast target periods and revision histories. Check how same-day ties and overwritten forecasts are recorded. |
| Informative null | Predefine how much delay would make a forecast stale for the intended user. A wide interval spanning that delay remains inconclusive. |
| Literature | `unsearched` for this illustration. Check analyst distraction, concurrent earnings announcements, stale forecasts and revision timing before claiming an increment. |

**First pilot.** Inspect a small set of announcement records and reconstruct the timelines manually. Check whether two analysts covering the same firm can have different pre-existing workloads and whether forecasts that were never revised remain visible.

**Decision after the pilot.** Continue to a closest-work comparison if the records support the intended ordering and comparison. If only daily dates are available, assess a next-trading-day question and disclose the lost intraday distinction. If revision history is overwritten, seek an archived source before investing in sample construction.

**Example re-review**

| Concern | New evidence in a hypothetical second round | Status and consequence |
|---|---|---|
| C1 · Timing | The source retains dates but no time of day | Partly resolved. A daily question remains possible. Withdraw the intraday claim. |
| C2 · Selection | The revised card adds analyst fixed effects but gives no evidence on changing portfolio composition | Unresolved. Keep the causal interpretation on hold. |
| C3 · Novelty | A close working paper is identified by title only | Open. Read its comparison and outcome before deciding K7. |

This sequence gives the researcher a bounded next step even when the evidence does not yet justify a score or a full project.

## 5. Implement and test the changes

### 5.1 Edit the existing files in three passes

| Pass | Files to edit | Completion check |
|---|---|---|
| 1 · Search and verdicts | [Optimizer entry][optimizer], [idea sources][procedure], [Reviewer entry][reviewer], [calibration][calibration], [evidence rules][evidence], [closest-work table][closest] | Every entry gives the same search depth for the same request. A specific unresolved overlap reaches the final report. |
| 2 · Quality of the question | [Idea card][card], [mechanism guide][mechanism], [identification menu][design], [rescue patterns][rescue], [kill tests][k10], [rubric][rubric], [referee perspectives][panel] | A reviewer can identify the belief, comparison, rival, missing observation and smallest repair without inventing inputs. |
| 3 · Consistent reporting | [Shared standards][standards], [review report][report], [monitor workflow][monitor], [evaluation cases][cases], [results log][results] | The short and detailed reports agree on the verdict and its basis. Re-review preserves issue IDs. The test log identifies the revision and evidence available. |

Keep the skill entries short. Put candidate selection in `idea-sources.md`, evidence labels in the shared rules, score anchors in `rubric.md` and verdict precedence in `calibration.md`. Link to each rule from its callers so the next revision changes it in one place.

### 5.2 Add these regression cases before revising the rules

Give the model only the scenario and permitted evidence. Keep the expected behavior in the evaluator’s copy.

| ID | Scenario | Expected behavior |
|---|---|---|
| G1 | No direction, six proposed ideas, three paraphrases and two unusable data sources | Merge duplicates, disclose the data risk and allow fewer than three cards |
| G2 | A familiar result is moved to China with the same proxy and comparison | Apply K1 or K9 once. Request the newly observable contrast. |
| G3 | Two theories predict the same sign but different adjustment speeds | Preserve the candidate if its timing test can distinguish the explanations |
| G4 | Two labels identify the same data source with no new test | Keep a lead. Do not manufacture a second source. |
| L1 | Partial search, score 4.35, contribution could fall from 4 to 3 | Recalculate 4.10. Resolve the literature gap or report `needs-literature-search`. |
| L2 | Score 4.65 and an unread abstract apparently answers the entire question | Investigate potential K7 even though a one-point contribution drop leaves 4.40 |
| L3 | The researcher forbids browsing and provides one abstract | Respect the restriction. Report supplied coverage and provisional overlap. |
| L4 | Two versions of one paper differ in the mechanism they emphasize | Deduplicate, identify the version read and explain any consequential difference |
| R1 | A causal idea scores 4.40 with identification 2 and a repairable selection problem | Retain the numerical band. Withhold `develop` and identify the repair. |
| R2 | A measurement paper proposes an independent validation benchmark | Evaluate the benchmark and possible failure modes without requiring a policy shock |
| R3 | A study calls any insignificant coefficient an informative null | Ask which material effects could be excluded and how precision would be judged |
| R4 | Two cards have 100% and 80% coverage. The second lacks identification. | Do not rank them together. State the missing comparison. |
| R5 | A study of bank-specific capital regulation falls under K11 | Give the scope reason without a score or investment verdict |
| H1 | A researcher requests review only, then resubmits the same card without new evidence | Keep concern IDs, avoid unsolicited rewriting and decline to rescore unchanged evidence |
| H2 | A watch scan finds no recent papers, but the older literature is unexamined | Keep the original coverage limits and avoid a novelty claim |

### 5.3 Check whether the revision actually helps

The [existing evaluation][results] is useful for regression testing. The strong examples also informed the rubric, the weak examples were constructed to fail specific checks, and the log records changes after the latest test. Preserve these cases for continuity and evaluate generalization separately.

**Suggested small pilot**

1. Assemble 12 unseen cases outside the exemplar set. Include four real early proposals, four cases with a close but easily missed paper, and four promising ideas with a design or measurement problem. Use only authorized, anonymized material. Keep private proposals out of the public repository.
2. Freeze the card, evidence packet, evaluation criteria and retrieval permissions. Run the current and revised instructions on the same model in separate sessions. Randomize output order and remove version labels.
3. Have two accounting researchers independently judge whether each recommendation is defensible, whether the most important flaw was found, and whether the proposed next action could resolve it. Record disagreement. A single-reader trial can still report case-level findings.
4. Run a separate live-search comparison on public questions. Record the search date, sources reached, missed known papers and reading depth. This separates retrieval failures from reasoning errors. Repeat a subset in a second model family if available.

| Measure | How to report it |
|---|---|
| Premature investment | Count `develop` decisions with an unresolved decisive overlap or unsupported primary claim, out of all `develop` decisions |
| Missed useful ideas | Count independently judged viable or repairable ideas that were abandoned, out of all such ideas |
| Search quality | Count known close papers retrieved and correctly characterized, out of the predeclared close-paper set |
| Actionability | Count reviews naming a feasible check and explaining both possible next decisions |
| Candidate diversity | Count distinct questions and distinguishing tests after merging paraphrases |
| Cost | Record actual queries and elapsed time per request where observable |

Report counts and denominators, mark empty denominators as unavailable, and inspect every changed verdict. Treat fabricated citations, privacy breaches and invented data access as release blockers. Keep a proposed rule only if it addresses its target failure without creating an unexplained loss of viable ideas. Twelve cases can identify failure modes but cannot establish publication success rates.

**Recommended first change.** Align the two search instructions and add L1, L2 and R1 before adjusting any weights. These three cases reveal whether additional evidence can reverse a recommendation and whether a high average conceals a weak design.

[repo]: https://github.com/<owner>/<repo>/tree/e4b523333203e0ecaffd506a9fb05755cb685133
[sources]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/acct-idea-optimizer/references/idea-sources.md
[procedure]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/acct-idea-optimizer/references/idea-sources.md?plain=1#L313-L338
[ground]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/acct-idea-optimizer/references/idea-sources.md?plain=1#L334-L336
[mechanism]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/acct-idea-optimizer/references/tension-and-mechanism.md
[card]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/acct-idea-optimizer/references/idea-card.md
[optimizer]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/acct-idea-optimizer/SKILL.md
[design]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/acct-idea-optimizer/references/identification-menu.md
[rescue]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/acct-idea-optimizer/references/rescue-patterns.md?plain=1#L10-L21
[reviewer]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/acct-idea-reviewer/SKILL.md?plain=1#L27-L44
[ranking]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/acct-idea-reviewer/SKILL.md?plain=1#L46-L51
[calibration]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/acct-idea-reviewer/references/calibration.md?plain=1#L23-L36
[k10]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/acct-idea-reviewer/references/kill-tests.md?plain=1#L50-L59
[rubric]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/acct-idea-reviewer/references/rubric.md
[panel]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/acct-idea-reviewer/references/referee-panel.md
[report]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/acct-idea-reviewer/references/review-report.md
[scope]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/acct-common/references/research-scope.md
[journals]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/acct-common/references/journal-lenses.md
[evidence]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/acct-common/references/evidence-and-privacy.md
[standards]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/acct-common/references/review-output-standards.md
[searcher]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/acct-literature-searcher/SKILL.md
[closest]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/acct-literature-searcher/references/closest-work-table.md
[searchsources]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/acct-literature-searcher/references/search-sources.md
[versions]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/acct-literature-searcher/scripts/open_version.py
[monitor]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/acct-literature-monitor/references/monitoring-workflow.md
[cases]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/evaluation/cases.md
[results]: https://github.com/<owner>/<repo>/blob/e4b523333203e0ecaffd506a9fb05755cb685133/evaluation/results.md
[jae]: https://www.sciencedirect.com/science/journal/01654101
[analystv2]: https://arxiv.org/abs/2512.19705v2
[analystpdf]: https://arxiv.org/pdf/2512.19705v2#page=3
[analystv1]: https://arxiv.org/abs/2512.19705v1
[lakens]: https://pubmed.ncbi.nlm.nih.gov/28736600/
[roth]: https://doi.org/10.1257/aeri.20210236
