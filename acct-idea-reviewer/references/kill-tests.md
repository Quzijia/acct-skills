# Kill Tests

Quick checks run before the full review. A failure does not end the review.
Each failure must come with a repair attempt; only a failure with no
plausible repair counts against the idea as a decisive flaw.

Report each test as `pass`, `fail`, or `cannot judge` (with what is missing).

| ID | Test: the idea fails if... | Repair to attempt |
|---|---|---|
| K1 | It re-estimates a known relation in a new country or period with no new mechanism. | Find what the new setting lets you observe or vary that the original could not, and make that the question. |
| K2 | It is a finance or economics result with an accounting label added: accounting information plays no role in the mechanism. | Put accounting in the channel: a measurement rule, a disclosure, an auditor, a contract written on accounting numbers. |
| K3 | The prediction has no credible opposing argument. | State the strongest argument for the opposite sign or a null. If none exists, the question is the wrong one; move to a margin where the sign is open. |
| K4 | A null result would teach nothing. | Reframe so that a null rejects a belief someone holds (a standard setter's assumption, a theory's prediction, practitioners' claims). |
| K5 | The key variable cannot be measured with data the owner can get. | Name a proxy that the owner's data contain and say how to validate it, or move to a setting where the variable is disclosed. |
| K6 | A confounding event coincides with the shock. | Find a control group exposed to the confound but not the treatment, a placebo outcome the confound would move, or a second shock at another date. |
| K7 | The closest paper already answers the question. | State the increment against that paper exactly. If none remains, change the question, the mechanism or the design. |
| K8 | The question has an obvious answer that nobody would doubt. | Find who would be surprised: a margin, a subgroup or a magnitude that is genuinely uncertain. |
| K9 | It extends paper X to setting Y with no second source of novelty. | Add a second idea source (see `../../acct-idea-optimizer/references/idea-sources.md`): new data, a borrowed theory, a rule change, or a conflicting finding that the extension resolves. |
| K10 | It relies on association only, where an outside source of variation is now expected. | Find a shock, a within-unit reversal, or a pattern that rival explanations cannot produce. |

## Notes on use

- **K1 and K9 overlap.** K1 is about country or period; K9 is about any
  extension of one paper. Record the failure under whichever fits better,
  once.
- **K6 needs facts.** A confounding event must be named and dated from a
  source. "Something else might have happened" is not a K6 failure; it is a
  question for the identification lens.
- **K7 needs reading.** A K7 failure requires a paper read in the relevant
  part. A title that looks close is a lead, and the test is `cannot judge`.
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
