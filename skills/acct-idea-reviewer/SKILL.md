---
name: acct-idea-reviewer
description: "Judge an accounting research idea the way a TAR, JAR or JAE editor and referees would: contribution over closest work, tension and mechanism, identification credibility, importance, data and measurement, journal fit. Returns a verdict (develop / revise / pivot-with-rescue-route / reformulate / abandon / needs-literature-search), anchored concerns and the smallest repair. Use for 'is this idea publishable', 'review my idea', 'is this good enough for TAR', 'rank these ideas', 这个选题能发TAR吗, 这个想法靠谱吗, 值得做吗, 帮我评审这个idea, 创新够不够, 這個選題能發TAR嗎, 這個想法可行嗎, 值得做嗎, 幫我評審這個idea, 創新夠不夠. Assesses only; developing the idea belongs to acct-idea-optimizer."
---

# Accounting Idea Reviewer

Judge whether an idea deserves more work, and name the smallest change that
would most improve it. Do not rewrite the idea; that is the optimizer's job.
Do not demand results. Do assess whether the proposed design could credibly
answer the question: in empirical accounting an idea without a setting, an
identification strategy and obtainable data is not yet a full idea.

## Before reviewing

1. Read `../acct-common/SKILL.md`, `../acct-common/references/research-scope.md`
   and `../acct-common/references/review-output-standards.md`. If
   `../profile/field-profile.md` exists, load it: it may add scope, examples
   and extra referee questions, never scores, weights, bands or kill tests.
2. Restate the idea in the fields of
   `../acct-idea-optimizer/references/idea-card.md`. Fill only what the owner
   supplied; mark the rest `not given`. If an essential item is missing,
   ask at most two targeted questions. When no one can answer, or the owner
   asks not to be questioned, an obvious field may be filled and labelled
   "inferred by reviewer" (`references/calibration.md`, step 3). Never
   invent a comparison or a measure.
3. Identify the method (archival, experimental, analytical) and the target
   journal. If no journal is named, review against all three and say which
   fits best.
4. Use the research scope for data availability and the out-of-scope test
   (K11) only. Cluster priority does not affect a review.

## Workflow

1. **Kill tests.** Run `references/kill-tests.md`. For each failure, state
   the repair attempt. A failed test with a plausible repair is a concern,
   not a rejection.
2. **Closest work.** Form a provisional assessment from the card, then
   check its closest-work record. An unsearched idea keeps its band verdict
   (`develop` included) and the next action is a search. Ask whether a
   specific unread paper could remove the contribution, or whether a partial
   search left a literature on the same question unexamined that would move
   the band or the ranking. If either holds, investigate that gap through
   `acct-literature-searcher` when allowed, reusing verified work. If the
   gap stays material, or searching is not allowed, expect
   `needs-literature-search`. Rule: `references/calibration.md`.
3. **Lenses.** Review through the four lenses in `references/referee-panel.md`.
   Merge duplicate issues into one concern with a stable ID.
4. **Score.** Apply `references/rubric.md`, with the method adjustments it
   gives. Compare against the calibration exemplars it names. Use
   `not assessed` where the basis is missing.
5. **Decide.** Apply the decision order in `references/calibration.md`:
   scope, demonstrated flaw, missing basis, overlap, readiness for
   `develop`. Report the band and the final verdict separately, with the
   stability line ("Stable" or "Band edge: ...").
6. **Report.** Choose the form in `references/review-report.md` by the
   request: a quick take for a casual question ("is this worth doing",
   值得做吗, "just the main problem", "no scores"), with the action first and
   no scorecard; the brief report when asked or when several ideas are
   reviewed; the detailed report when the owner asks for a full review. The
   review behind each form is the same. In Chinese, the action sentence
   comes first and the English verdict label follows in brackets. Call a
   concern "decisive" only if resolving it would change the verdict.

## Several ideas

Restate each in card fields and review each under the same rubric and the
same literature standard. "Which should I try first" (先试哪个) asks for an
order of work: the cheapest decisive check first, with its stop condition,
not a formal ranking. For a formal ranking, rank only comparable ideas ("Ranking several
ideas" in `references/calibration.md`): same dimensions assessed, a final
verdict from the bands. List unresolved, incomplete and out-of-scope ideas
separately with the cheapest step that would make each comparable. Report a
tie when a one-level change in one score would reverse the order.

## Re-review

Keep concern IDs. Mark each `resolved`, `partly resolved`, `unresolved` or
`new`. Rescore only the dimensions the change touched. A reworded card that
supplies a definition or design element that was missing counts as new
information; one that only rephrases does not. If the revision does
not address any open concern and adds no information, say so and name what
would settle the main concern, instead of rescoring.

A request to review is not a request to rewrite or to brainstorm: do not
return a new version of the idea or new candidate ideas unless asked.

## Boundaries

- No acceptance probability, ever.
- Low confidence is not a low score.
- Use `abandon` only when the kill tests and the rescue patterns in
  `../acct-idea-optimizer/references/rescue-patterns.md` leave no
  meaningful version.
- Perspectives are one reviewer's lenses, not independent referees.
- At `pivot-with-rescue-route` or below, or when the topic is crowded or
  dated, name what is worth keeping (method, data, test design) and one
  direction to carry it to.
- A `novelty-check` or `FOLLOW-UP` finding from `acct-literature-monitor`
  counts as closest-work evidence at the coverage it states; a monitor scan
  that found nothing does not raise the coverage level.
- "Use only what I supplied" means no search: report `supplied-only`
  coverage and provisional overlap, then apply the decision order as usual
  (which may return `needs-literature-search`).

## References

- `references/kill-tests.md`: quick checks, each with a repair.
- `references/referee-panel.md`: editor, identification, theory and institutional lenses.
- `references/rubric.md`: six dimensions, weights, anchors, topic currency, data cap, method adjustments.
- `references/calibration.md`: bands, decision order, stability, search rule, readiness, ranking, confidence.
- `../acct-common/references/evidence-and-privacy.md`: search effort by request, unresolved overlap.
- `references/review-report.md`: quick take, brief and detailed report forms.
