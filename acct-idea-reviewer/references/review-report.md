# Review Report

The structure the owner receives. Use the detailed report by default. Use the
brief report only when the owner asks for a short answer ("brief", "just the
verdict", 简要, 只给结论). Translate headings into the working language.

## Detailed report

### 1. The idea as reviewed

The idea restated in idea-card fields, with `not given` for missing fields.
Method, target journal, and literature coverage label.

### 2. Verdict

Verdict, weighted score with assessed coverage, development potential, and
confidence, each on its own line. Then one paragraph on the deciding reasons.
Say "this is advice on whether to invest further work, not a prediction of
acceptance" once.

### 3. Kill tests

| Test | Result | Repair attempted |
|---|---|---|

Only failures and `cannot judge` need a repair entry; passes may be grouped
in one line.

### 4. Closest work and contribution

The closest-work table from `acct-literature-searcher`, or the supplied
papers, with coverage stated. Then the increment in one sentence per close
paper. If unsearched, say what search would decide the contribution.

### 5. Tension and mechanism

The arguments for each sign; the channel step by step; the strongest
alternative explanation and what observation separates it.

### 6. Identification, data and measurement

What the design identifies, the main threats, what it cannot rule out, and
whether the data are obtainable and the measures valid. Method adjustments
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

### 9. What would change the verdict

The two or three repairs most likely to move the verdict, in priority order,
and the rescue route if the verdict is `pivot-with-rescue-route` or below.
These are diagnoses, not a rewrite; development belongs to the optimizer.

## Brief report

Five blocks:

1. **Verdict:** verdict (with the band verdict in brackets if
   `needs-literature-search` replaced it), weighted score and assessed
   weight,
   development potential, confidence.
2. **Strengths:** the one or two that matter, with basis.
3. **Concerns:** kill-test failures with IDs, then the decisive concerns in
   short form: ID, claim attacked, smallest repair. The basis and reason may
   be one clause each.
4. **Literature coverage:** the label and what was not checked.
5. **Next step:** the single repair most likely to change the verdict.

## Re-review

Add a table at the top:

| Concern | Previous status | Now | What changed |
|---|---|---|---|

Then report only the sections affected by the change. Keep IDs; never
renumber.
