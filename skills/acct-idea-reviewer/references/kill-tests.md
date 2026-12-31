# Kill Tests

Quick checks run before the full review. A failure does not end the review.
Each failure must come with a repair attempt; only a failure with no
plausible repair counts against the idea as a decisive flaw.

Report each test as `pass`, `fail`, or `cannot judge` (with what is missing).

| ID | Test: the idea fails if... | Repair to attempt |
|---|---|---|
| K1 | It re-estimates a known relation in a new country or period with no new mechanism. | Find what the new setting lets you observe or vary that the original could not, and make that the question. |
| K2 | It is a finance or economics result with an accounting label added. Accounting counts as central when the mechanism works through how accounting numbers are produced, used, audited or reported (cost behavior, earnings, forecasts, disclosure). It fails when accounting is only a sample split, filter or control with no channel. | Put accounting in the channel: a measurement rule, a disclosure, an auditor, a contract written on accounting numbers. |
| K3 | The prediction has no credible rival: no argument for the opposite sign or a null, **and** no second mechanism that predicts the same sign but a different timing, persistence, incidence or accounting number. | State the strongest argument for the opposite sign or a null, or the rival mechanism and the observation on which the two differ. If neither exists, the question is the wrong one; move to a margin where something is open. |
| K4 | A null result would teach nothing. The idea **passes** if it names a belief someone holds that a null would reject, **or** says where one force should dominate. It **fails** when it does neither: for example, two offsetting forces with no prediction of which wins where, so a null cannot be told apart from cancelling. It also fails when it treats any insignificant coefficient as an informative null. A two-sided argument by itself is tension, not a K4 failure. | Reframe so that a null rejects a belief someone holds; or name the subsample where one force should dominate. Then say what size of effect would matter to that belief or decision, in plain units, and how the threshold would be justified; if unknown, say what is needed to set it. |
| K5 | The key variable cannot be measured with data the owner can get. | Name a proxy that the owner's data contain and say how to validate it, or move to a setting where the variable is disclosed. |
| K6 | A confounding event coincides with the shock. | Find a control group exposed to the confound but not the treatment, a placebo outcome the confound would move, or a second shock at another date. |
| K7 | The closest paper already answers the question. | State the increment against that paper exactly. If none remains, change the question, the mechanism or the design. |
| K8 | The question has an obvious answer that nobody would doubt. | Find who would be surprised: a margin, a subgroup or a magnitude that is genuinely uncertain. |
| K9 | It extends paper X to setting Y with no second source of novelty. | Add a second idea source (see `../../acct-idea-optimizer/references/idea-sources.md`): new data, a borrowed theory, a rule change, or a conflicting finding that the extension resolves. |
| K10 | It relies on association only, where the field's current standard expects more (see the identification note in `rubric.md`). | Find a shock, a within-unit reversal, or a pattern that rival explanations cannot produce. |
| K11 | Out of scope: the idea falls under an exclusion listed in `../../acct-common/references/research-scope.md` or in the local field profile (`../../profile/field-profile.md`). With no exclusion listed, K11 passes. | None within scope. Report `out of scope` instead of a verdict, and name any ingredient that would transfer to an in-scope setting. |

## Notes on use

- **"Decisive" has one meaning.** Call a concern decisive only if resolving
  it would change the verdict; otherwise it is the main limitation. A kill
  test that fails with a plausible repair is a concern, not a decisive one.
- **K2 and accounting data.** K2 passes when reported accounting data is
  the core signal or measure of the idea (fundamental analysis, return
  prediction from financial-statement, segment or disclosure data), even
  with no disclosure channel. Corporate innovation (patents, R&D) is a
  topic these journals publish. Journal fit is scored in `rubric.md`.
- **Record overlapping failures once.** K1 and K9 overlap (K1 is about
  country or period; K9 about any extension of one paper). K3 and K8 overlap
  (K3: no opposing argument; K8: nobody would doubt the answer). Record the
  failure under whichever fits better, once.
- **What counts as a second source (K9).** A borrowed theory, measure or
  data set counts only if it changes what can be learned: a new mechanism, a
  newly observable construct, or a test the original could not run. A new
  variable dropped into an established template is not a second source.
- **K5 is about measurement, not sharing.** K5 fails when the variable
  cannot be measured with data the owner can get. A licence that forbids
  redistributing the data is not a K5 failure; note it under data and
  measurement as a sharing restriction to explain at submission.
- **K6 needs facts.** A confounding event must be named and dated from a
  source. "Something else might have happened" is not a K6 failure; it is a
  question for the identification lens. When a specific candidate confound
  is suspected but cannot be sourced this session, record K6 as
  `cannot judge`, name the candidate as an open question, lower confidence
  one level, and do not lower the identification score for it.
- **K11 ends the review.** An out-of-scope idea gets no scores, no band and
  no verdict. Report: `out of scope (K11)`, the reason in one sentence, and
  any ingredient that would transfer to an in-scope setting.
- **Supplied admissions.** When the statement itself says the relation is
  known ("as found for US firms"), K1 is judged from the statement and costs
  no confidence.
- **Background knowledge.** K1 and K8 may be judged from background
  knowledge stated as inference (see `rubric.md`, scoring rules). K7 needs a
  paper read, or a complete abstract for a provisional fail. K7 `cannot judge` under unsearched coverage has no separate
  confidence effect: the coverage condition in `calibration.md` already
  counts it.
- **K10 boundary.** A within-unit change chosen by the units, or one placebo
  aimed at the main rival, passes K10. Passing sets no floor on the
  identification score: score it by asking which competing explanation is
  still possible after the proposed test (the claim table in `rubric.md`).
  A placebo earns credit only for the rival it addresses. Pure
  cross-sectional association fails.
- **K4 and precision.** A precise estimate that rules out effects large
  enough to matter is informative; an imprecise estimate near zero leaves
  the question open. At idea stage ask for the planned interpretation only.
  Do not ask for, or supply, invented coefficients, base rates or power
  calculations. When K4 is a concern, name the group, subsample or
  precision statement that would make the null informative, so the repair
  is concrete. A K4 concern with a plausible repair does not cap tension;
  the cap applies only when no repair is plausible.
- **Stated question and testable question.** When the question an idea
  states differs from the only question its design can answer, judge K7 and
  contribution against the question the design can answer, and raise the
  mismatch as its own concern under identification.
- **A proxy for the treatment.** When treatment is observed only through a
  proxy or is inferred (a citation of a tool instead of its use, a launch
  date instead of access, a status inferred from observed behaviour), say
  so under identification and describe the contrast as
  exposure, not use. This is the main limitation, not a decisive concern,
  and it does not by itself hold identification below 4 when the idea
  plans tests that validate the inference (sign tests, reversals, placebo
  periods) and the data or setting is new. Say what would make the
  treatment direct. If a paper's account of an institutional fact differs
  from the primary source, report both and resolve neither.
- **K7 needs reading.** Four levels, by what was read:
  - A matching title warrants investigation; K7 is `cannot judge`.
  - A close abstract (one that shares the question, not only the construct
    or the setting) warrants a provisional warning; K7 is `cannot judge`
    and the paper is named as an unresolved overlap.
  - A complete abstract that itself states the same question, setting,
    design and result: record K7 as "provisional fail (from abstract;
    confirm by reading)". The paper is an unresolved overlap, the final
    verdict is `needs-literature-search`, and the action line says the idea
    is probably answered and to pause data collection until the paper is
    read. An abstract a tool paraphrased or cut short does not qualify.
  - A full K7 failure requires the question, setting, design and result
    read in the paper, and a sentence on why no incremental test survives.
  A paper that shares only the shock or the data and studies another
  outcome is a design lead at every level. Different versions of one paper
  are one paper; name the version read.
- **K8, K9 and topic currency.** A question that was open years ago and is
  restated with no new institutional change, data, technology or mechanism
  is K8 or K9 territory; `rubric.md` ("Topic today") caps its contribution
  at 3. The method, data or test design may still be worth carrying to
  another question.
- **K10 is judged by current standards.** Older calibration papers
  (`Banker-Byzalov-Plehn-Dujowich-2014-...`, `Banker-Byzalov-Chen-2013-...`)
  were published on cross-sectional association; recent ones (`Dai-...-2025`,
  `Du-Zhang-2026`, `Cao-...-2026`) use shocks, tight fixed effects or
  reversals. An idea proposed now is judged by the recent standard.
- **Experimental and analytical ideas.** K5 becomes "the manipulation or
  participant pool is not obtainable"; K6 and K10 become `N/A` for analytical
  ideas, replaced by "the result follows directly from an assumption".

## Evidence behind K9 and K10

All seven calibration exemplars combine two idea sources, and the pure
follow-up papers in the exemplar set appeared outside the top three
(`Barinov-Park-Yildizhan-2022-...` in Review of Accounting Studies;
`Lee-Sun-Wang-Zhang-2019-...` in a finance journal). See
`../../exemplars/Exemplar-Synthesis.md`, sections 2 and 4. Seven cases is a
small base; treat this as a strong heuristic, not a law.
