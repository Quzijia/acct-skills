# Worked Example: from a vague prompt to a pilot decision

**Hypothetical throughout.** The setting and comparisons illustrate the
intended behaviour. No data field, institutional fact, sample count or
novelty claim in this file has been verified. Do not reuse it as an idea
that has been checked.

## Request

> I have access to Chinese listed-company data. Can I study whether busy
> analysts make worse forecasts?

## Initial diagnosis

"Busy analysts make worse forecasts" joins at least two stories. Analysts
may update late because they are busy; or difficult firms may produce both
heavy workloads and large forecast errors. A workload coefficient cannot
tell the two apart.

## Candidate screen

| Candidate | What it would teach | Disposition |
|---|---|---|
| Regress absolute forecast error on the number of firms covered | An association between portfolio size and error | Keep as a benchmark |
| Examine whether forecasts stay stale when several covered firms report together | Whether the delay in using earnings news varies with competing demands | Develop conditionally |
| Repeat the second comparison for state-owned firms | A sample split with no stated reason why incentives or information differ | Merge, unless an institutional mechanism is supplied |

## Condensed card for the surviving idea

| Field | Content |
|---|---|
| Question | When earnings announcements compete for one analyst's attention, does the analyst update later, or does the revision stay less informative even after updating? |
| Claim type | Mechanism, on a conditional association. |
| Sources | S2 Borrowed theory or measure supplies a limited-attention account. S1 New data or new measure supplies a measure of delay from the sequence of announcements and revisions. Without the sequence, stale forecasts and poor revisions are confounded. |
| Comparison | Within one firm's announcement, compare covering analysts whose pre-existing portfolios expose them differently to other announcements. Keep analysts who make no revision in the window. |
| Mechanism | Competing demands delay the use of newly disclosed earnings. If delay is central, the quality gap narrows after a revision. |
| Rival | Difficult or correlated portfolios create a persistent gap. Same-day announcements may also carry information about the focal firm. |
| Distinguishing observation | Time to first revision, and the remaining forecast error over a common horizon. Report non-revision separately; a comparison among revisers alone selects unusually responsive analysts. |
| Narrowest claim supported | A conditional association. Portfolio selection and common industry news remain possible. A causal claim needs a stronger assignment argument. |
| Variable most likely to fail | Revision timing: verify analyst identifiers, prior coverage, announcement times, forecast target periods and revision histories; check how same-day ties and overwritten forecasts are recorded. All unknown here. |
| Informative null | Define in advance how much delay makes a forecast stale for its user. A wide interval that spans that delay is inconclusive. |
| Literature | `unsearched` in this illustration. Before claiming an increment, check analyst distraction, concurrent earnings announcements, stale forecasts and revision timing. |
| Next decision | The pilot below. |

## First pilot

Inspect a small set of announcement records and rebuild the timelines by
hand. Check whether two analysts covering the same firm can have different
pre-existing workloads, and whether forecasts that were never revised stay
visible.

## Decision after the pilot

- The records support the ordering and the comparison: continue to a
  closest-work comparison with `acct-literature-searcher`.
- Only daily dates exist: assess a next-trading-day question and tell the
  researcher the intraday distinction is lost.
- Revision history is overwritten: look for an archived source before
  building a sample.

## Example re-review

| Concern | New evidence in a second round | Status and consequence |
|---|---|---|
| C1 Timing | The source keeps dates but no time of day | Partly resolved. A daily question remains possible. Withdraw the intraday claim. |
| C2 Selection | The revised card adds analyst fixed effects but no evidence on changing portfolio composition | Unresolved. Keep the causal reading on hold. |
| C3 Novelty | A close working paper is known by title only | Open. Read its comparison and outcome before deciding K7. |

The sequence gives the researcher a bounded next step even when the evidence
does not yet justify a score or a full project.
