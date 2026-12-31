# Idea Seed and Idea Card

Two formats. The **seed** is the default output of brainstorming: short
enough to compare three directions at a glance. The **card** is written for
the one idea the researcher chooses, or when a full card is asked for; it
is the reviewer's input.

## The seed (five lines)

```text
Question (one sentence: unit, population, outcome):
Tension (the two explanations, and the observation that would tell them apart):
Setting and data (the rule, event or institution; each source labelled licensed (name the database) / public (source) / other, availability unknown):
Why it may be new (what the short pass found and did not find; never "novel"):
First check (one cheap check; continue if ...; stop if ...):
```

Under each seed add one line, `Most likely to fail:`, naming the variable
most likely to fail and why (source, timestamp, unit or join key).

- Up to three seeds. Fewer is acceptable; say what is missing.
- The two-source rule, the status (lead / conditional design / pilot
  candidate), the kill-test screen and the search-effort rule are all
  applied before a seed is shown. They are not printed on it; they appear
  on the full card. A candidate with one useful source is not shown as a
  seed: list it as a lead in one line, with what would make it developable.
- "Why it may be new" reports the short pass honestly. A named unread paper
  that may answer the same question is written on this line as unresolved
  overlap. A seed is never cleared by a short pass.
- A detail that is not a verified fact (a date, a field, a disclosure
  duty) is marked "to verify" or hypothetical.
- When the researcher picks a seed, write its full card below. Nothing on
  the card may contradict the seed without saying what changed.

Hypothetical example of the form (no paper, rule or data set is implied):

```text
Question: Do firms that must explain a revised forecast in a filing revise later than firms that may revise without explanation?
Tension: Explanation duties raise the cost of each revision (later, fewer revisions) or discipline the first forecast (no delay, smaller revisions). Timing separates them: the first predicts a longer gap between the news and the revision, the second does not.
Setting and data: a hypothetical explanation duty that applies above a size threshold (to verify); public (the exchange's announcement site); other, availability unknown (time-stamped forecast revisions).
Why it may be new: a short pass found work on forecast accuracy under such duties, none on revision timing; three abstracts read, no full text. Partly searched.
First check: read the rule text and twenty announcements. Continue if the revision date and the news date are both printed; stop if only the filing date is observable.
Most likely to fail: the date the firm learned the news (not disclosed; inferred from the announcement text).
```

## The card

One card per chosen idea.

```text
Working title:
Status: lead / conditional design / pilot candidate (evidence for the status):
Research question (one sentence):
Claim type and what is learned if it succeeds:
Prior belief (whose; basis: supplied / verified / inferred / unknown):
Tension (opposite sign, or same sign with a different observable):
Mechanism:
Setting or shock:
Identification (who selects exposure; comparison; key assumption; narrowest claim supported):
Data and sample (licensed (name the database) / public (source) / other, availability unknown; period; rough size):
Main measures (and what they proxy for):
Variable most likely to fail (source; access; unit; timestamp; join key; validation):
Closest three to five papers (version and reading depth; what each already shows):
Incremental contribution over them:
Strongest alternative explanation:
Pattern a rival explanation cannot produce:
What we learn if the result is null:
So what (which group would change which decision or belief; status: supplied / verified / inferred / unknown):
What would make the first pilot fail (field, source, date, unit, join key; how failures and missing records are sampled):
Best-fit journal and why:
Biggest risk:
First idea source (supplies the question):
Second idea source (supplies the means; the test lost without it):
Literature coverage: searched / partly searched / supplied-only / unsearched (date checked)
Unresolved overlap (named unread paper, why it could remove the increment, or "none"):
Next decision (one check; what counts as success; what to do if it fails):
```

Optional hand-off block, for passing a card between tools. It repeats what
the prose says; it never replaces it, and a longer or fuller block earns
nothing at review:

```text
test_lost_without_means:
competing_prediction:
unsupported_assumption:
selection_risk:
data_status:
pilot_pass:
pilot_stop:
next_search:
coverage:
```

For exploratory work, leave unverified fields open and say so. The card
should make missing evidence easy to find; it should not make a preliminary
idea look like a finished study.

## How to fill each field

- **Working title:** plain words, no hype. Not for publication.
- **Status:** separate what the second source adds intellectually from
  proof that it exists and can be used:

  | Status | Evidence | What to write |
  |---|---|---|
  | Lead | A label, an unverified premise doing all the work, or no contrast survives the deletion test | The missing contrast and the one record or rule to request |
  | Conditional design | The contrast is distinct, but the document, variable, permission or timing is unverified | A short hypothetical comparison, its largest risk, the first check and a stopping condition; mark any longer illustration conditional |
  | Pilot candidate | A traceable example supports the key fields and an observable difference | The full pilot plan with its evidence limits; search before any claim of originality |

  A renamed field in the same file, two columns, two vendors or two labels
  do not by themselves make a second, independent source.
- **Research question:** one sentence naming the unit, the population and
  the outcome; general question first, setting second where possible
  ("Does X change Y? We use Z as the laboratory.").
- **Claim type:** causal effect, mechanism, measurement or descriptive
  finding, or prediction (`identification-menu.md`). Then what someone
  would learn if the study succeeds.
- **Prior belief:** the closest result or held belief, the uncertainty that
  remains, and the test that could resolve it. Mark an unsupported premise
  as provisional.
- **Tension:** the rival arguments in one or two sentences each
  (`tension-and-mechanism.md`): opposite signs, or the same sign with a
  different timing, persistence, incidence or number.
- **Mechanism:** the actor, the incentive or constraint, the use of
  accounting information and the observable response.
- **Setting or shock:** the rule, event or institution, with its date and
  scope verified or marked "to verify".
- **Identification:** who selects exposure, the comparison, the key
  assumption, the main threat with the planned answer, and the narrowest
  claim the design supports.
- **Data and sample:** every data source carries exactly one label:
  "licensed (name the database)" for a subscription database, naming the
  database itself and not only the platform that hosts it; "public
  (source)" for openly downloadable sources such as a regulator's or an
  exchange's site; or "other, availability unknown". Add "access not
  confirmed" to a licensed source unless the request or the field profile
  says the researcher can reach it. Then the period and rough size.
- **Main measures:** each measure and the construct it stands for, with the
  planned validation.
- **Variable most likely to fail:** its source, access status, unit,
  timestamp, join key and validation plan. Write "unknown" where unknown.
- **Closest three to five papers:** verified papers only, each with the
  version read and its reading depth (`read` / `abstract only`) and what it
  already shows. Exemplar cards count as supplied. If none verified, write
  "not yet searched" and list search terms.
- **Incremental contribution:** one sentence per close paper.
- **Strongest alternative explanation:** the rival story most likely to be
  raised first, and where it predicts something different.
- **Pattern a rival explanation cannot produce:** a sign, reversal, placebo
  or heterogeneity that the strongest alternative does not predict. If none
  exists yet, write "none yet" and treat it as the biggest risk.
- **What we learn if the result is null:** which belief it would reject,
  and what size of effect would matter (planned interpretation only).
- **So what:** the group (standard setters, regulators, investors,
  auditors, managers, researchers) and the decision or belief that would
  change, with its status. If an important user practice is inferred,
  write the one observation that would make it untenable. The reviewer
  scores importance from this line.
- **What would make the first pilot fail:** the exact field, source, date,
  unit and join key, or "unknown" for each. A public source does not
  guarantee that the field is observable. Sample failures and missing
  records as well as successes; keep one zero-event and one unidentifiable
  example for every measurement idea. A pilot reports two things
  separately: whether the measurement works (it can pass with a zero
  result) and whether the effect was observed.
- **Measurement ideas built on an accounting identity:** say what would
  still be learned by a reader who already knows the identity, and check
  whether one document already prints both values being compared. A
  validation target rebuilt from the same reported numbers is a consistency
  check, not independent validation.
- **Best-fit journal and why:** using
  `../../acct-common/references/journal-lenses.md`; name a fallback if fit is
  marginal.
- **Biggest risk:** the one thing most likely to kill the idea.
- **First and second idea sources:** identifier and name from
  `idea-sources.md` (S1 to S8), with one phrase each. For the second, say
  which test is lost without it. A candidate with one source is a lead, not
  a seed or a card.
- **Literature coverage:** one label from
  `../../acct-common/references/evidence-and-privacy.md`, with the date.
- **Unresolved overlap:** any named paper that might answer the same
  question and has not been read in the relevant part, with the reason it
  could remove the increment. It stays on the card until read. A paper that
  shares only a shock, data set or setting and studies another outcome is a
  design lead: list it under closest papers, not here.
- **Next decision:** one cheap check, what result means continue, and what
  to do if it fails.

## Rules

These hold for seeds and cards alike.

- No results. A seed or a card describes a planned study.
- Every paper named is verified, supplied, or marked unverified.
- Every illustrative detail that is not a verified fact is marked
  hypothetical.
- Neither carries a score. Scoring belongs to the reviewer.
