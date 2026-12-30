# Idea Card

The optimizer's output and the reviewer's input. One card per idea.

```text
Working title:
Research question (one sentence):
Claim type and what is learned if it succeeds:
Prior belief (whose; basis: supplied / verified / inferred / unknown):
Tension (opposite sign, or same sign with a different observable):
Mechanism:
Setting or shock:
Identification (who selects exposure; comparison; key assumption; narrowest claim supported):
Data and sample (CSMAR / WRDS (which database) / public (source) / other, availability unknown; period; rough size):
Main measures (and what they proxy for):
Variable most likely to fail (source; access; unit; timestamp; join key; validation):
Closest three to five papers (version and reading depth; what each already shows):
Incremental contribution over them:
Strongest alternative explanation:
Pattern a rival explanation cannot produce:
What we learn if the result is null:
So what (which group would change which decision or belief):
Best-fit journal and why:
Biggest risk:
First idea source (supplies the question):
Second idea source (supplies the means; the test lost without it):
Literature coverage: searched / partly searched / supplied-only / unsearched (date checked)
Unresolved overlap (named unread paper, or "none"):
Next decision (one check; what counts as success; what to do if it fails):
```

For exploratory work, leave unverified fields open and say so. The card
should make missing evidence easy to find; it should not make a preliminary
idea look like a finished study.

## How to fill each field

- **Working title:** plain words, no hype. Not for publication.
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
- **Data and sample:** every data source carries exactly one label: "CSMAR",
  "WRDS (which database)" for Compustat, CRSP, I/B/E/S or Audit Analytics,
  "public (source)" for openly downloadable sources such as EDGAR or a
  regulator's site, or "other, availability unknown". Then the period and rough size.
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
  change. The reviewer scores importance from this line.
- **Best-fit journal and why:** using
  `../../acct-common/references/journal-lenses.md`; name a fallback if fit is
  marginal.
- **Biggest risk:** the one thing most likely to kill the idea.
- **First and second idea sources:** identifier and name from
  `idea-sources.md` (S1 to S8), with one phrase each. For the second, say
  which test is lost without it. A candidate with one source is a lead, not
  a card.
- **Literature coverage:** one label from
  `../../acct-common/references/evidence-and-privacy.md`, with the date.
- **Unresolved overlap:** any named paper that might answer the question
  and has not been read in the relevant part. It stays on the card until
  read.
- **Next decision:** one cheap check, what result means continue, and what
  to do if it fails.

## Rules

- No results. A card describes a planned study.
- Every paper named is verified, supplied, or marked unverified.
- Every illustrative detail that is not a verified fact is marked
  hypothetical.
- The card does not carry a score. Scoring belongs to the reviewer.
