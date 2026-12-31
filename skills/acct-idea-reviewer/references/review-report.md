# Review Report

The structure the owner receives. Use the detailed report by default. Use the
brief report only when the owner asks for a short answer ("brief", "just the
verdict", 简要, 只给结论). Translate headings into the working language.

## Detailed report

### 1. The idea as reviewed

The idea restated in idea-card fields, with `not given` for missing fields.
Method, target journal, and literature coverage label.

### 2. Verdict

Each on its own line:

```text
Band: {band} ({weighted score}; assessed weight {n} of 100)
Final verdict: {verdict} ({decision-order step and concern ID, if it differs from the band})
Journal fit: {score} ({journal})
Development potential: high / medium / low
Confidence: high / medium / low
Literature coverage: {label} ({date}); unresolved overlap: {paper, or "none"}
Missing items: {field: why essential; smallest answer}, or "none"
Next action: {one check}; continue if {result}; stop or change if {result}
Next commitment: {how far the evidence supports going (calibration.md, "Next commitment")}
Condition to expand: {what would justify more}
```

For an `incomplete` idea, put the missing items first, before the band, so
the reason for withholding a verdict is as visible as the number.

Then one paragraph on the deciding reasons. If the verdict is `develop` on
`unsearched` or `supplied-only` coverage, say here that the search comes
first. Say "this is advice on whether to invest further work,
not a prediction of acceptance" once.

### 3. Kill tests

| Test | Result | Repair attempted |
|---|---|---|

Only failures and `cannot judge` need a repair entry; passes may be grouped
in one line.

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
out; and whether the data are obtainable and the measures valid. Method adjustments
for experiments and analytical ideas apply.

### 7. Concerns

One block per concern, ordered by severity:

```text
C1 (dimension): title
Claim attacked:
Basis:
Why it matters:
Smallest repair:
Type: demonstrated flaw / gap / open question
```

### 8. Scorecard

| Dimension | Weight | Score | Basis (concern IDs) | What would raise it |
|---|---:|---:|---|---|

Then the weighted score, coverage and comparable calibration exemplar(s).
For data, give the measurement judgment, the access cap (or "none") and the
final score. For journal fit 4 or 5, point to the passage that names the
accounting number, its user and the decision.

### 9. What would change the verdict

The two or three repairs most likely to move the verdict, in priority order,
what would lift a readiness restriction, and the rescue route if the verdict
is `pivot-with-rescue-route` or below.
These are diagnoses, not a rewrite; development belongs to the optimizer.

## Out-of-scope report

For a K11 idea, in place of sections 2 to 9:

```text
out of scope (K11): {reason in one sentence}
Ingredient that would transfer to an in-scope setting: {from the card, or "none identified"}
```

No scores, band, verdict, confidence or ranking. Do not invent a
transferable ingredient when the card gives too little to name one.

## Brief report

Five blocks:

1. **Verdict:** final verdict, with the band in brackets whenever the two
   differ and the reason in a few words; weighted score and assessed
   weight; development potential; confidence.
2. **Strengths:** the one or two that matter, with basis.
3. **Concerns:** kill-test failures with IDs, then the decisive concerns in
   short form: ID, claim attacked, smallest repair. The basis and reason may
   be one clause each.
4. **Literature coverage:** the label, what was not checked, and any
   unresolved overlap by name.
5. **Next step:** the single check most likely to change the verdict, with
   what result means continue and what result means stop, and the next
   commitment. For an `incomplete` idea, start block 1 with the missing
   item.

The brief and the detailed report must give the same band, final verdict
and basis.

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
