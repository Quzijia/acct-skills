# Idea Sources

A systematic way to generate accounting research ideas when the researcher
has none, or to widen a vague direction. The eight sources are ordered by how
often they appear in the exemplar set (`../../exemplars/Exemplar-Synthesis.md`,
section 2). Each comes with questions to ask, where to look, and real
exemplar cards that illustrate it.

Every example below is either a real exemplar card (named by file in
`../../exemplars/cards/`) or labelled **hypothetical**. The exemplars'
"Reusable for accounting ideas" sections are unverified opinion: use them as
prompts, never as novel ideas.

## Source names and the card numbering

The cards label sources with an earlier numbering. This
file uses names, ordered differently. Use this table to translate:

| Name used here | Number in the cards | Count in exemplar set |
|---|---|---|
| S1 New data or new measure | source 2 | 12 of the first 20 cards |
| S2 Borrowed theory or measure | source 4 | 7 |
| S3 Rule change or outside shock | source 1 | 6 |
| S4 Conflicting or null findings | source 3 | 5 |
| S5 Institutional feature of one market | source 6 | 4 |
| S6 Practitioner puzzle | source 5 | 3 |
| S7 Future-research sections, follow-ups and editor calls | source 7 | 3 |
| S8 Assumption inversion | source 8 | 1 |

## The two-source rule

Every developed idea names **two** sources: one that supplies the question
and one that supplies the means to answer it. Use the S1 to S8 identifier
and name together. When importing a source from an exemplar card, translate
its number once with the table above.

**The question source.** State the belief, unresolved disagreement or
decision that motivates the question. Say whose belief it is and label its
basis as supplied, verified, inferred or unknown. If the belief is
conjectural, present it as a hypothesis.

**The means source.** Explain what it makes observable, comparable or
distinguishable. Then remove it mentally. If the same test and the same
interpretation survive unchanged, it is not a second source; keep looking.
A data vendor, a different year or a borrowed label earns no credit by
itself. Two labels attached to one object (a data set and a variable inside
it) are one source. Standard data counts as a means source only when the
field used gives an observation the earlier tests lacked.

A candidate with one useful source may remain a **lead**. Say what would
make it developable. Never invent another source to complete a card.

| Pairing (hypothetical) | What changes when the second source is removed? | Decision |
|---|---|---|
| A familiar disclosure question plus a new vendor carrying the same variables | Only the supplier changes | Merge with the existing lead |
| A disagreement about analyst attention plus time-stamped forecast revisions around competing announcements | The ordering needed to tell delayed updating from persistent disagreement is lost | Keep, if the timestamps can be verified |
| A claim about state ownership plus a China indicator | The design still cannot separate political incentives from selection into ownership | Find the institutional contrast before drafting a card |

**Generate alternatives before selecting one.** Start from the same
accounting decision and vary the reason an answer is unknown. Hypothetical
prompts for "how do analysts process revised earnings guidance" (novelty
and data access open):

| Starting point | Candidate question | First observation to seek |
|---|---|---|
| S8 Assumption inversion | Could more precise guidance slow updating when the revision conflicts with management's narrative? | Cases where the number and the accompanying language point opposite ways |
| S1 New data or new measure | Does apparent forecast inertia arise because some analysts update the range before the point estimate? | Time-stamped reports with both a range and a point forecast for one horizon |
| S5 Institutional feature of one market | Does the timing of a correction depend on whether the firm must reconcile it with prior guidance? | Verified differences in reconciliation duties, and comparable corrections on each side |

Each row starts a different investigation. Apply the rule above before
promoting any row to a card. If a data dictionary can settle a premise,
check it before treating the premise as a puzzle.

Evidence: all seven calibration exemplars combine two sources, for example a
shock plus a theory (`Dai-Dong-Shroff-Tan-2025-...`), an institution plus a
theory (`Cao-He-Wang-Yin-2026-...`), data plus a prior result to overturn
(`Du-Zhang-2026-...`), a model plus an inverted belief
(`Banker-Byzalov-Plehn-Dujowich-2014-...`), an accounting construct lent to
another field's outcome plus a borrowed design (`He-Tian-Yang-Zuo-2020-...`). The pure follow-ups in the set
landed outside the top three (`Barinov-Park-Yildizhan-2022-...`,
`Lee-Sun-Wang-Zhang-2019-...`). Seven cases is a small base; treat the rule
as a strong heuristic.

A single source is a starting point. Before writing a card, find the
second, or keep the candidate as a lead.

---

## S1. New data or a new measure

Something becomes observable that earlier papers had to proxy or assume.

**Ask:**
- What construct does everyone discuss but nobody measures directly?
- What activity happens but leaves no public record (meetings, reading,
  drafting, internal review)? Does any log, location trace, transcript or
  administrative file record it?
- What has been newly disclosed, digitised or released (by a regulator, an
  exchange, a vendor, a freedom-of-information request)?
- Can a doubted measure be validated, for example by planting known amounts
  or checking where it should and should not move?

**Where to look:** regulators' and exchanges' data releases; new fields in
vendor databases (check the vendor's documentation); text of filings,
transcripts and comment letters; résumé and job-posting data; location and
transaction data; the data listed in `../../acct-common/references/research-scope.md`.

**Exemplars:** `Gibbons-Iliev-Kalodimos-2021-...` (server logs reveal analyst
reading), `Choy-Hope-2026-...` (taxi trips reveal private meetings, validated
against events), `Blankespoor-deHaan-Li-2026-...` (a validated detector of
AI-written text), `Marco-Sarnoff-deGrazia-2019-...` (a simple text measure,
released publicly), `Fedyk-Hodson-Khimich-Fedyk-2022-...` (résumés measure an
unreported input).

**Pair it with:** a prior result the new measure can overturn (S4), or a
theory whose central prediction could not be tested before (S2).

## S2. Borrowed theory or measure

A prediction or measure from economics, finance, psychology, sociology or
labor economics that has not been tested where accounting information is the
mechanism.

**Ask:**
- Which mature theory names a force (hold-up, adjustment costs, limited
  attention, organization capital) whose accounting consequence nobody has
  tested?
- Which recent theory paper makes a two-sided prediction an accounting
  setting could test?
- Which measure from another field (technological closeness, occupation
  mix, a country index) could proxy an accounting construct?
- Does accounting information sit inside the mechanism, or only on the
  outcome label? If only the label, see kill test K2.

**Where to look:** recent theory papers in economics and finance journals;
handbook chapters; labor and innovation economics measures with public data.

**Exemplars:** `Banker-Byzalov-Chen-2013-...` (labor-economics index for
adjustment costs), `Cao-He-Wang-Yin-2026-...` (first test of a recent theory
of intervention), `Dai-Dong-Shroff-Tan-2025-...` (hold-up applied to
reporting), `Lee-Sun-Wang-Zhang-2019-...` (innovation-economics measure).

**In reverse:** lend an accounting construct to explain an outcome in
another field, for example cost stickiness explaining dividend policy
(`He-Tian-Yang-Zuo-2020-...`).

**Pair it with:** a rule change that moves the theory's key variable (S3), or
a home-market institution where the force is unusually strong (S5).

## S3. Rule change or outside shock

New or amended accounting standards, securities, audit or tax regulation,
exchange rules, enforcement changes, and rules in unrelated policy areas that
touch accounting staff or users. Also outside events (weather, disruptions)
that move an activity at random.

**Ask:**
- Who was treated, who was not, and when?
- Was the timing plausibly unrelated to the outcome?
- Does a detail of the rule (a threshold, a uniform parameter, a phase-in)
  create different intensity across firms?
- What else changed at the same time (kill test K6)?
- Is there a group exposed to the same confounds but not the treatment?

**Where to look:** standard setters' and regulators' announcement pages;
staggered adoption across states, provinces or countries; rules in
immigration, labor, competition or tax law that touch accounting functions.
Verify dates and scope from the official text.

**Exemplars:** `Dai-Dong-Shroff-Tan-2025-...` (visa cap cut, accounting roles
versus other roles), `He-Liao-Wang-2022-...` (staggered performance-measure
reform; a uniform parameter creates intensity), `Fauver-Hung-Li-Taboada-2017-...`
(board reforms across 41 countries), `Gustafson-Henry-Pisciotta-Kim-2025-...`
(weather disrupts an unobserved activity).

**Pair it with:** a borrowed theory that predicts the sign (S2).

## S4. Conflicting or null findings

Two credible papers disagree, or a known null result may be wrong.

**Ask:**
- What condition would make both papers right?
- Did the null come from a setting where the effect could not appear (no
  variation, wrong population, only successful cases observed)?
- Does a new measure or design hold constant the thing that differed?

**Where to look:** review articles; the "contrary to" sentences in
introductions; single-country studies with opposite signs.

**Exemplars:** `Du-Zhang-2026-...` (holding access constant reverses a known
gender gap), `Fauver-Hung-Li-Taboada-2017-...` (cross-country panel explains
mixed single-country results), `Harhoff-Wagner-2009-...` (adding failed cases
resolves a conflict), `Beaumont-Hebert-Lyonnet-2025-...` (reconciles two
acquisition findings).

**Pair it with:** new data (S1) that removes the reason for the conflict.

## S5. Institutional feature of one market

A feature of one market (any market the scope or the field profile allows)
that creates variation or a sharper test, including a comparison between
two markets: the same activity under different rules (for example,
disclosed versus undisclosed meetings, state versus private intermediaries). The feature must teach something general, not only
replicate a known result in another country (kill test K1).

**Ask:**
- What general question does this feature let us answer better than
  anywhere else?
- Which theory predicts something here that is hard to test in the United
  States?
- Can the paper open with the general question and introduce the country as
  the laboratory?
- Does a contrast between two markets' rules (disclosed versus undisclosed,
  mandatory versus voluntary) isolate a mechanism?

**Where to look:** Chinese and US regulators' and exchanges' rules; state-ownership
and intervention practices; rules that differ by region or ownership type;
the data the request or the field profile says the researcher can reach.

**Exemplars:** `Cao-He-Wang-Yin-2026-...` (state-controlled brokerages; China
introduced in the third paragraph), `He-Liao-Wang-2022-...` (performance
measure reform for state-owned firms), `Choy-Hope-2026-...` (contrast with
mandatory disclosure of site visits).

**Pair it with:** a general theory (S2) with a two-sided prediction.

## S6. Practitioner puzzle

Something preparers, auditors, analysts or regulators do that current theory
does not explain, or a universal practice with no evidence behind it.

**Ask:**
- What practice is universal but untested ("everyone does roadshows")?
- What do practitioners claim (for example, near-total automation) that data
  could check?
- What would interviews with partners or regulators predict, and can the
  predictions shape the tests?

**Where to look:** practitioner surveys and reports; regulator speeches and
inspection reports; interviews; trade press (as a lead, never as evidence).

**Exemplars:** `Fedyk-Hodson-Khimich-Fedyk-2022-...` (partner interviews shape
tests), `Gustafson-Henry-Pisciotta-Kim-2025-...` (a universal practice),
`Pairolero-et-al-2022-...` (a live policy puzzle), and the practitioner claim
opening `Blankespoor-deHaan-Li-2026-...`.

**Pair it with:** new data (S1) or a shock (S3) that makes the practice
measurable.

## S7. Future-research sections, follow-ups and editor calls

Questions that published authors, discussants or editors say are open.

**Ask:**
- Which recent top-three paper lists open questions, and which of them does
  the researcher's data reach?
- Which follow-up would add a second source rather than only a new setting
  (kill test K9)?
- Is there a current journal call, conference theme or registered-report
  round (see `../../acct-common/references/journal-lenses.md`)?

**Where to look:** conclusions of recent papers in the three journals;
conference discussant remarks; journal calls for papers.

**Exemplars:** `Blankespoor-deHaan-Li-2026-...` (lists open questions and
shares data), `He-Liao-Wang-2022-...` (flags an unstudied later reform),
`Barinov-Park-Yildizhan-2022-...` and `Hegde-Ljungqvist-Raj-2022-...` (follow-ups).

**Caution:** many readers see the same list. Check the literature first; a
follow-up without a second source tends to land below the top three.

## S8. Assumption inversion

A belief most papers in an area share. Ask where it would fail.

**Ask:**
- What do textbooks, consultants and papers all assert?
- Under what condition does the opposite hold, and why did the old belief
  look right (a distinction the literature blurs)?
- Can a small model derive the reversal?

**Where to look:** textbook statements; the "it is well known that" sentences
in introductions; standard setters' basis-for-conclusions documents.

**Exemplar:** `Banker-Byzalov-Plehn-Dujowich-2014-...` (uncertainty leads to
more rigid, not more flexible, cost structures; variance versus downside
risk explains the old belief).

**Pair it with:** a model or borrowed theory (S2) that delivers the reversal.

---

## Design recipes

Prompts for the "means" half of an idea. Each is illustrated by a card in
`../../exemplars/cards/`.

| # | Recipe | Use when | Card |
|---|---|---|---|
| R1 | Treated and control share the main selection concern; treatment is exposure of the accounting function | A broad shock hits many firms | `Dai-Dong-Shroff-Tan-2025-...` |
| R2 | Placebo group and placebo outcome, each aimed at one rival story | Concurrent events threaten the design | `Dai-Dong-Shroff-Tan-2025-...`, `Banker-Byzalov-Plehn-Dujowich-2014-...` |
| R3 | Hold access constant, compare returns across groups | A gap could be access or ability | `Du-Zhang-2026-...` |
| R4 | Within-unit reversal when status changes | Fixed differences between groups are the worry | `Cao-He-Wang-Yin-2026-...`, `Cohen-Lou-2012-...` |
| R5 | Treatment intensity from a detail of the rule itself | A uniform rule meets different firms | `He-Liao-Wang-2022-...` |
| R6 | Reviewer or examiner habits as an instrument | Cases are assigned without regard to quality | `Hegde-Ljungqvist-Raj-2022-...` |
| R7 | Random outside disruption of an unobserved activity | The activity cannot be measured | `Gustafson-Henry-Pisciotta-Kim-2025-...` |
| R8 | Validate a proxy by where it should and should not move | The measure will be doubted | `Choy-Hope-2026-...`, `Blankespoor-deHaan-Li-2026-...` |
| R9 | Plant known amounts in real data and test detection | A detection tool is the measure | `Blankespoor-deHaan-Li-2026-...` |
| R10 | Add the failures to a sample of successes | Only completed cases are usually observed | `Harhoff-Wagner-2009-...` |
| R11 | Own effect plus effect on rivals | You want a larger contribution from one design | `Hegde-Ljungqvist-Raj-2022-...` |
| R12 | Build a comparison portfolio from simple firms | Complexity is the construct | `Cohen-Lou-2012-...` |
| R13 | Close-vote regression discontinuity (for example, union elections) to shift a cost of adjustment | The construct is chosen by firms, but a narrow vote moves it | `He-Tian-Yang-Zuo-2020-...` |

Check each recipe against `identification-menu.md` for its main threat.
Examiner-assignment and staggered designs have drawn methodological criticism
since some of these papers were published.

## Clusters

No cluster set is built in. Take the clusters, and their priority, from
the first of these that applies:

1. **The request.** A topic, rule, data set or area named in the request,
   including a one-off scope statement ("this time I work on ..."), which
   governs for the session and is not saved.
2. **The field profile** (`../../profile/field-profile.md`): its cluster
   priority, with its cards in `../../profile/cards/` when that folder has
   any. A request for "my top cluster" scans the first priority cluster
   only; otherwise scan the first three.
3. **Neither.** Ask one question: which area and method (for example
   auditing, archival). If the conversation cannot wait for an answer, or
   the researcher says to go ahead, use the exemplar set in
   `../../acct-field-adapter/references/starter-profiles.md` and say in the
   first line of the output that it is only an example (cost behavior and
   capital markets), not a view about what the researcher should study.

The starter profiles in that file (auditing, tax, managerial accounting,
financial reporting and disclosure, experimental and behavioral work) give
public topic clusters, typical data sources and typical designs for an
area. Use one when the request names the area and nothing more; say which
starter was used. A starter is a starting point, not evidence: it cites no
paper and clears nothing.

Whatever the clusters, the exemplar cards in `../../exemplars/cards/`
remain a source of designs and of second idea sources, and the scope's
exclusions and data rules still apply. Check any candidate against recent
work before developing it.

The synthesis's section 7 lists six cross-cluster idea prompts (it calls
them seeds; they are not seeds in the `idea-card.md` format) drawn from
the exemplar set. They are unverified and unsearched, and they belong to
the exemplar set's own clusters. They may enter step 2 of the procedure as
raw candidates,
but none may be called worth pursuing before it has passed
`acct-literature-searcher` and `acct-idea-reviewer`.

---

## Procedure: from no idea to three seeds

1. **Read the research scope.** Area, method, data, markets, exclusions,
   cluster priority, working assumptions; then the field profile and any
   one-off scope statement in the request.
2. **Scan the sources.** For the clusters chosen under "Clusters" above,
   run the questions of each source, starting with S1. Use the cluster's
   cards, when it has any, as the starting point.
   Write each raw candidate in one line: question, then the two sources
   (question source + means source).
3. **Produce at least six raw candidates across at least three different
   sources** (counting the question source). Drop any that fall under an exclusion in the
   scope or the field profile, or that use a method the scope rules out.
   Flag any that rest on data of unknown availability.
4. **Group candidates.** Compare the prior belief, the accounting
   mechanism, the source of variation and the decisive observation. Merge
   candidates that would teach the same lesson with the same comparison,
   whatever their wording. Keep two candidates in one setting when their
   competing explanations predict different observations.
5. **Check scope and feasibility.** Apply the scope and the quick tests K1,
   K2, K3, K5, K9, K10 and K11 from
   `../../acct-idea-reviewer/references/kill-tests.md`, with their repairs.
   This is a screen, not a score. Flag a material data uncertainty, and keep
   apart "the source is unverified" and "the construct cannot be measured".
6. **Check likely overlap early.** Use the exemplar cards and the latest
   monitor report, then, when searching is allowed, a short public search
   for each serious candidate (effort: "Give me ideas" in
   `../../acct-common/references/evidence-and-privacy.md`). Reuse results
   across related candidates. A title is a lead; an abstract can justify
   further reading; neither clears a candidate.
7. **Select up to three routes.** Prefer routes that would change different
   beliefs or separate different mechanisms. Say in one sentence each why
   it was chosen. If two routes rest on the same unverified data source,
   disclose that shared risk.
8. **Write the survivors as seeds** (`idea-card.md`), each with its
   variable most likely to fail. Steps 2 to 7 are applied silently: the
   two sources, the status and the coverage label are worked out for every
   seed and shown when asked or on the full card. If fewer than three
   survive, say why and name the missing ingredient; do not pad the list.
9. **Write the full card** only for the seed the researcher chooses, or
   for every survivor when full cards were asked for, using
   `tension-and-mechanism.md` and `identification-menu.md`. The card
   carries its status, two sources, coverage label, any unresolved overlap
   and one cheap check that could change the decision.
10. **Offer the next step.** Offer the full card for a chosen seed and
    `acct-idea-reviewer` for a card. Scores and investment verdicts stay
    with the reviewer; a full `acct-literature-searcher` run is for an idea
    the researcher chooses to pursue.

The order of this procedure governs; the workflow in `../SKILL.md` lists
what each step applies. When the researcher supplies the candidates, they
count as the raw list: group and screen them, and do not top the list up
unless asked. If the researcher says a data source is not available to
them, treat it as unavailable, not as "unknown".

A supplied idea skips steps 2 to 4: go directly to its weakest assumption.
A request to review one idea never starts a new brainstorming round.

## Which to try first: an order of work

When the request asks for directions and which to try first ("give me
three directions and tell me which to try tomorrow", 明天先试哪个), do not
run a full search on every seed and do not rank them.

1. **Share one first pass.** Run a single short search pass across the
   seeds, reusing each result for every seed it bears on. Coverage stays
   `partly searched`.
2. **Order by information value.** Put first the check that is cheapest
   and most decisive: the one whose result would stop a seed, or settle
   something several seeds depend on (a shared data source, a rule date, a
   named unread paper). A check that only refines a seed comes later.
3. **Give each step a stop condition.** For each seed in the order: the
   check, what it costs in rough terms (an hour of reading, twenty
   records), "continue if", and "stop if".
4. **Say what the order is.** State in one sentence that this is an order
   of work, chosen by what is cheapest to learn first, and not a ranking
   of the ideas' merit. Where the evidence on the seeds is uneven, say so
   and do not imply the first is the best.

A formal comparison ("which is the better paper", "rank these") goes to
`acct-idea-reviewer`, which judges every idea under the same evidence
standard and shows unresolved cases separately.

**Default output is short:** the seeds (or the requested card) and a short
account of the most consequential rejection. Expand the raw candidates,
the search log, the two sources or the design discussion when asked.
Always keep a proposed test apart from a completed check.
