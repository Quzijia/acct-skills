# Review Report

Three forms. Choose by the request, and translate headings into the working
language.

| Form | Use when |
|---|---|
| Quick take | The question is casual: "is this worth doing", 值得做吗, "just the main problem", "no scores", "what should I check tomorrow" |
| Brief | A plain request to review an idea, or a bare idea card with no request (the default); a short review is asked for ("brief", "just the verdict", 简要, 只给结论); or several ideas are reviewed together |
| Detailed | The owner asks for a full review (完整评审), or for scores and their reasons |

All three rest on the same review: the kill tests, scores and decision
order are applied in full whichever form is printed, and the three forms
must give the same band, final verdict and basis. A shorter form prints
less; it does not judge less. The owner can ask for a longer form at any
time.

**Wording in every form.** Call a concern "decisive" only if resolving it
would change the verdict; otherwise call it the "main limitation". Say
"this is advice on whether to invest further work, not a prediction of
acceptance" once.

## Quick take

No scorecard, no section headings, no kill-test table, unless asked.

```text
{Action in plain words}
Verdict: {final verdict} ({band, when they differ}). {Stable / Band edge: ...}
1. {Deciding concern}: {smallest repair}
2. ...
Next check: {one check}; continue if {result}; stop or change if {result}
```

- **The action comes first:** one sentence saying what to do next, for
  example "Pause data collection; read Table 5 of {paper} first" or
  "Missing the comparison group". It is the instruction, not a summary of
  the idea.
- **At most three concerns:** those that decide the verdict, each with its
  smallest repair. If only one decides, give one. When asked for "just the
  main problem", give one.
- **In Chinese:** the action sentence comes first in Chinese and the
  English verdict label follows in brackets, for example
  "缺少对照组，先补反事实 [`incomplete`]".
- A line from the Details block appears only when it decides the verdict
  (an unresolved overlap, a missing item, a data cap that changes the
  band). Add "Worth keeping" when the rule below applies.
- Missing essential items: name them in the action line and ask at most two
  questions (`calibration.md`, step 3).

## Verdict block

Used by the brief and the detailed report. Each on its own line:

```text
Final verdict: {verdict} ({band, decision-order step and concern ID, when it differs from the band})
Score: {weighted score} (assessed weight {n} of 100){; provisional, with the reason}
Confidence: high / medium / low
Stability: Stable / Band edge: one level {up/down} on {dimension} changes the verdict to {x}
Next action: {one check}; continue if {result}; stop or change if {result}
```

For an `incomplete` idea, put the missing items first, before the verdict.
For a provisional K7 fail, the next action reads "Probably answered: pause
data collection and read {paper, part}".

## Details block

Shown in the detailed report. In the brief report and the quick take, show
only the lines that decide the verdict.

```text
Journal fit: {score} ({journal})
Topic today: live / crowded / dated ({basis}; verified / supplied / background knowledge)
Development potential: high / medium / low
Literature coverage: {label} ({date}); unresolved overlap: {paper, or "none"}
Missing items: {field: why essential; smallest answer}, or "none"
Inferred by reviewer: {field: inferred text}, or "none"
Data: {the cap line from rubric.md when the cap holds data at 3; otherwise omit}
Next commitment: {how far the evidence supports going (calibration.md, decision order)}
Condition to expand: {what would justify more}
Worth keeping: {method, data source or test design} -> {one direction to carry it to}
```

"Worth keeping" is required at `pivot-with-rescue-route` or below and when
"Topic today" is crowded or dated; otherwise omit it.

## Detailed report

### 1. The idea as reviewed

The idea restated in idea-card fields, with `not given` for missing fields
and "inferred by reviewer" on any field the reviewer filled. Method, target
journal, and literature coverage label.

### 2. Verdict

The verdict block, then the Details block, then one paragraph on the
deciding reasons. If the verdict is `develop` on `unsearched` or
`supplied-only` coverage, say here that the search comes first.

### 3. Kill tests

| Test | Result | Repair attempted |
|---|---|---|

Only failures, provisional failures and `cannot judge` need a repair entry;
passes may be grouped in one line.

### 4. Closest work and contribution

The closest-work table from `acct-literature-searcher`, or the supplied
papers, with coverage stated and the version and reading depth of each
paper. Then the increment in one sentence per close paper. Name any
unresolved overlap and the next source to read. If unsearched, say what
search would decide the contribution.

### 5. Tension and mechanism

The arguments for each sign; the channel step by step; the strongest
alternative explanation and what observation separates it.

### 6. Identification, data and measurement

The primary claim and its type; what the design identifies; which competing
explanation is still possible after the proposed test; what it cannot rule
out; and whether the data are obtainable and the measures valid. Method
adjustments for experiments and analytical ideas apply.

### 7. Concerns

One block per concern, ordered by severity:

```text
C1 (dimension): title
Claim attacked:
Basis:
Why it matters:
Smallest repair:
Type: demonstrated flaw / gap / open question
Weight: decisive (resolving it changes the verdict to {x}) / main limitation
```

### 8. Scorecard

| Dimension | Weight | Score | Basis (concern IDs) | What would raise it |
|---|---:|---:|---|---|

Then the weighted score, coverage and comparable calibration exemplar(s).
For data, give the measurement judgment, the access cap (or "none") and the
final score. For journal fit 5, point to the passage that names the
accounting number, its user and the decision.

### 9. What would change the verdict

The two or three repairs most likely to move the verdict, in priority order,
what would lift a readiness restriction, and the rescue route with what is
worth keeping if the verdict is `pivot-with-rescue-route` or below.
These are diagnoses, not a rewrite; development belongs to the optimizer.

## Brief report

Four blocks:

1. **Verdict:** the verdict block, plus any Details line that decides the
   verdict. For an `incomplete` idea, start with the missing item.
2. **Strengths:** the one or two that matter, with basis.
3. **Concerns:** kill-test failures with IDs, then the concerns that decide
   the verdict in short form: ID, claim attacked, smallest repair. The
   basis and reason may be one clause each.
4. **Next step:** the next action, with "Worth keeping" when it is
   required.

## Out-of-scope report

For a K11 idea, in place of everything above:

```text
out of scope (K11): {reason in one sentence}
Ingredient that would transfer to an in-scope setting: {from the card, or "none identified"}
```

No scores, band, verdict, confidence, stability line or ranking. Do not
invent a transferable ingredient when the card gives too little to name one.

## Re-review

Add a table at the top:

| Concern | Previous status | Now | What changed |
|---|---|---|---|

Then report only the sections affected by the change. Keep IDs; never
renumber. If the card is resubmitted with no new evidence, do not rescore:
say which concern is still open and what would settle it. A review request
does not license rewriting the idea.

**Evidence update on the same card.** When new evidence arrives (a search,
a filing, a read paper) for an unchanged card, keep the earlier review as
it was and add rows, not overwrite:

| Row | Scores (C, T, I, Imp, D, F) | Weighted (assessed weight) | Band | Final verdict |
|---|---|---|---|---|
| Earlier review ({date}) | | | | |
| Contribution only updated, other five held fixed | | | | |
| Current review on the current rubric | | | | |

Explain every score that changed in words, with its anchor. Keep coverage,
confidence, band and final verdict on separate lines. If the question, the
estimand or the population changes, it is a new card: give it a new ID and
a new search.
