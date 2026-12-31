# Evaluation Results

Reviewer verdicts on the cases in `cases.md`, and what was changed.

## How the runs were done

- A separate Claude agent applied `acct-idea-reviewer` exactly as written,
  to a **blind** version of the cases: shuffled, group labels and "built to
  fail" notes removed. It was told not to open `evaluation/`.
- No literature search: coverage for every case is `supplied-only`. Scores
  are therefore provisional on contribution, and the test is whether the
  rubric separates groups from the idea statements alone.
- **Limits, stated plainly:**
  - The strong cases are also the rubric's anchors, and the agent recognized
    every strong case as a published paper. Their scores are partly circular.
  - The weak cases are synthetic, written to fail one kill test each; real
    weak ideas are usually subtler.
  - One reviewer agent per run; no inter-rater check.
  - The test measures separation of groups, not whether any verdict is
    "right".

## Run 1 (2026-12-30): 15 cases, original rubric

| Case | Group | Weighted | Band verdict | Final verdict | Kill-test failures |
|---|---|---:|---|---|---|
| S6 State brokerages and stabilization | Strong | 4.55 | develop | develop | none |
| S4 Generative AI in reporting | Strong | 4.44 | develop | needs-literature-search | none |
| S3 Work visas and misconduct | Strong | 4.30 | develop | needs-literature-search | none |
| S1 Demand uncertainty and cost structure | Strong | 4.25 | revise | revise | none |
| S5 Gender and connections | Strong | 4.15 | revise | revise | none |
| S2 Employment protection and stickiness | Strong | 3.60 | pivot-with-rescue-route | needs-literature-search | K10 |
| T1 Complexity and drift | Tier | 3.30 | pivot-with-rescue-route | pivot-with-rescue-route | K9, K10 |
| T2 Technological links | Tier | 2.95 | reformulate | needs-literature-search | K2, K9 |
| W4 Private demand beliefs | Weak | 2.60 | reformulate | reformulate | K3, K5, K10 |
| W5 Female directors and audit fees | Weak | 2.50 | reformulate | reformulate | K4, K10 |
| W1 Sticky costs in China | Weak | 2.30 | reformulate | reformulate | K1, K3, K10 |
| W3 Restatements and returns | Weak | 2.15 | reformulate | reformulate | K3, K8 |
| W7 Complicated firms in China | Weak | 2.10 | reformulate | reformulate | K1, K2, K3, K4 |
| W2 Index additions, Big 4 | Weak | 1.90 | reformulate | reformulate | K2, K3, K8 |
| W6 Filing length and tagging | Weak | 1.50 | abandon | abandon | K3, K4, K8 |

### Separation

- **Strong versus weak: separated.** Lowest strong 3.60, highest weak 2.60;
  a gap of one full point. Every weak case fell in the lowest band.
- **Tiers: ordered.** Both tier cases (3.30, 2.95) sat between the groups:
  above every weak case, below every strong case.
- **Every weak case failed its intended kill test** (W1 K1, W2 K2, W3 K8,
  W4 K5, W5 K10, W6 K4, W7 K9 recorded as K1, which the kill-test notes
  allow), usually alongside others.
- **The oldest strong case scored lowest** (S2, 2013, cross-sectional
  index): the rubric judges identification by current standards, so this is
  intended. It would get `pivot-with-rescue-route`, with the rescue being a
  within-country change in dismissal law.

### Problems the run exposed

The reviewer had to invent rules in 19 places. The main ones:

1. Exemplar cards were both anchors and possible "closest work", so a strict
   reading would have failed every strong case on K7.
2. "Contribution would decide the outcome" (when `needs-literature-search`
   replaces the band) was undefined.
3. The contribution-5 anchor required "named closest papers", impossible
   before a search, contradicting "missing knowledge lowers confidence, not
   the score".
4. Low anchors and K1/K8 needed literature knowledge that the rules seemed
   to forbid.
5. Some 5 anchors required things only a finished paper has.
6. The same placebo was credited under tension, identification and K10.
7. No identification standard for return-anomaly ideas, where shocks are not
   the norm.
8. "Second source" undefined; a borrowed measure could count or not.
9. Whole or half points and the boundary rule unstated.
10. `abandon` almost unreachable; not tied to development potential.
11. Journal fit had three anchors and double-counted contribution size.
12. Unconfirmed owner data access had no rule.
13. `N/A` identification for descriptive ideas raised their weighted score.
14. K4 missed the offsetting-forces case; K3 and K8 overlapped.
15. K6 with an unsourced candidate confound had no rule.
16. The brief report omitted the band verdict, potential and kill tests.
17. No rule for confidence.
18. JAE fit rests on one card.
19. The owner profile's role in a review was unclear.

### What was changed after run 1

**Bands were not changed:** the groups separated with the original bands.
The changes make the rules applicable without invention (commit
"acct-idea-reviewer: fix ambiguities found in blind evaluation run 1"):

| Problem | Change | File |
|---|---|---|
| 1 | Anchors describe shapes; cases in evaluation judged as if the card did not exist; in ordinary use a card that answers the question counts under K7 | `rubric.md` |
| 2 | One-level rule: `needs-literature-search` when moving contribution one level would change the band | `calibration.md` |
| 3, 5 | Before a search, describing the closest prior result is enough; planned versions of finished-paper features count | `rubric.md` |
| 4 | Background knowledge allowed as labelled inference for low anchors, K1 and K8, capped at one level, lowers confidence; cannot trigger the override | `rubric.md`, `kill-tests.md` |
| 6 | Rival-excluding patterns credited once, under identification | `rubric.md` |
| 7 | Field-specific identification standard for return-predictability ideas | `rubric.md` |
| 8 | Second source counts only if it changes what can be learned | `kill-tests.md` |
| 9 | Whole numbers; thresholds include their lower bound | `rubric.md`, `calibration.md` |
| 10 | `abandon` when potential is low and every working rescue answers a different question | `calibration.md` |
| 11 | Fit judged on accounting's role and method only; all five anchors defined | `rubric.md` |
| 12 | Unconfirmed access lowers confidence, not the score | `rubric.md` |
| 13 | Descriptive ideas scored on validation credibility instead of `N/A` | `rubric.md` |
| 14 | K4 covers offsetting forces; K3/K8 recorded once | `kill-tests.md` |
| 15 | Unsourced candidate confound: `cannot judge`, open question, confidence down one level | `kill-tests.md` |
| 16 | Brief report carries band verdict, potential and kill tests | `review-report.md` |
| 17 | Confidence counted from three conditions | `calibration.md` |
| 18 | Not changed; stated as a limit in `journal-lenses.md` until JAE's page is read | — |
| 19 | Profile used for data access and language only in a review | `SKILL.md` |

A seventh strong case (S7, He, Tian, Yang and Zuo 2020) was added after the
owner supplied its card.

## Run 2 (2026-12-30): 16 cases, rubric revised after run 1

Same procedure, new shuffle, a new agent, and the added strong case S7.

| Case | Group | Weighted | Band verdict | Final verdict | Kill-test failures |
|---|---|---:|---|---|---|
| S4 Generative AI in reporting | Strong | 4.65 | develop | develop | none |
| S7 Cost stickiness and dividends | Strong | 4.55 | develop | develop | none |
| S5 Gender and connections | Strong | 4.35 | develop | needs-literature-search | none |
| S6 State brokerages and stabilization | Strong | 4.35 | develop | needs-literature-search | none |
| S1 Demand uncertainty and cost structure | Strong | 4.35 | develop | needs-literature-search | none |
| S3 Work visas and misconduct | Strong | 4.30 | develop | needs-literature-search | K4 |
| S2 Employment protection and stickiness | Strong | 3.55 | pivot-with-rescue-route | needs-literature-search | K4, K10 |
| T1 Complexity and drift | Tier | 3.50 | pivot-with-rescue-route | needs-literature-search | K9 |
| T2 Technological links | Tier | 3.25 | pivot-with-rescue-route | pivot-with-rescue-route | K9 |
| W4 Private demand beliefs | Weak | 2.70 | reformulate | reformulate | K3, K4, K5, K10 |
| W3 Restatements and returns | Weak | 2.60 | reformulate | reformulate | K1, K3 |
| W5 Female directors and audit fees | Weak | 2.60 | reformulate | reformulate | K4, K10 |
| W1 Sticky costs in China | Weak | 2.30 | reformulate | reformulate | K1, K3, K4, K10 |
| W7 Complicated firms in China | Weak | 2.25 | reformulate | reformulate | K1, K2, K10 |
| W2 Index additions, Big 4 | Weak | 2.10 | reformulate | reformulate | K2, K3, K4, K10 |
| W6 Filing length and tagging | Weak | 1.70 | abandon | abandon | K3, K4 |

### Separation

- **Strong versus weak: separated again.** Lowest strong 3.55, highest weak
  2.70. Six of seven strong cases scored 4.30 or more and reached the
  `develop` band; in run 1 only three did.
- **Tiers: ordered, but the gap is narrow.** Tier cases (3.25, 3.50) sat
  above every weak case. The oldest strong case (S2, 3.55) is only 0.05
  above T1. That is intended (S2's design is judged by current standards)
  but it means the rubric does not separate "dated top-three design" from
  "good non-top-three idea".
- **Every weak case failed its intended kill test** (W7's K9 recorded as K1;
  W3's K8 recorded as K3; both allowed by the overlap rule).
- **New problem found:** K4 failed two strong cases (S2, S3) for naming two
  offsetting forces, which is the two-sided argument the tension anchor
  rewards. The reviewer also flagged 15 smaller gaps.

### What was changed after run 2

Bands unchanged. Fixes (commit "acct-idea-reviewer: fix K4 conflict and gaps
found in run 2"):

| Problem | Change | File |
|---|---|---|
| K4 penalised two-sided ideas | K4 passes if the idea names a belief a null would reject or says where one force dominates; a two-sided argument alone is tension | `kill-tests.md` |
| When accounting is "central" | Defined under K2 and reused by fit | `kill-tests.md`, `rubric.md` |
| Identification 5 and importance 5 unreachable at idea stage | Limits statement and magnitude no longer required | `rubric.md` |
| Validation credibility anchored only at 5 | Anchors 1 to 4 added; bare association is not "descriptive" | `rubric.md` |
| Contribution 2 and 3 overlapped | 3 adds a test the original could not run; 2 does not | `rubric.md` |
| Search rule edge cases | Single move at 5 or 1; reformulate/abandon one band; override first | `calibration.md` |
| Confidence condition 3 undefined without a rule or event | Counts as met when the design rests on none | `calibration.md` |
| K7 and K10 boundaries | Stated | `kill-tests.md` |
| JAE fit unreachable | Capped at 4 until JAE's page is read | `rubric.md` |
| Two journals, model plus archival test | Score better fit; credit model under mechanism | `rubric.md` |
| Counts disagreed (20 vs 21 cards, unnamed calibration set) | Corrected; seven calibration papers listed | `rubric.md`, `journal-lenses.md`, the scope file (then `owner-profile.md`, now `research-scope.md`) |

**Not yet verified:** these run-2 fixes have not been tested by a third
blind run. The K4 change should lift S2 and S3 slightly; whether it also
lets weak cases pass K4 is untested.

## Run 3 and end-to-end tests (2026-12-30)

Four fresh agents each used one installed skill on a realistic request.

**Reviewer, run 3** (17 blind cases: the 16 above plus one bank idea, after
the run-2 fixes and the research-scope change):

| Group | Weighted scores | Band verdicts |
|---|---|---|
| Strong (S1, S3 to S7) | 4.25 to 4.65 | develop, one revise |
| Oldest strong case (S2) | 3.60 | pivot-with-rescue-route |
| Tier (T1, T2) | 3.50, 3.50 | pivot-with-rescue-route |
| Weak (W1 to W7) | 1.70 to 2.75 | reformulate or abandon |
| Bank idea | not scored | out of scope (K11) |

- Separation held. The run-2 K4 fix worked: no strong case failed K4.
- New problem: the scope's data cap was applied to public sources (EDGAR,
  patents, OECD), capping 11 of 16 ideas at 3 on data and moving one strong
  case from `develop` to `revise`. Fixed: public, openly downloadable
  sources now count as available; the cap applies only to proprietary or
  hand-collected sources of unknown availability.
- Also fixed: a report form for out-of-scope ideas; "original question"
  defined for reformulate versus abandon; contribution 5 accepts a held
  belief as the prior result; ranking rule for several ideas.

**Optimizer** (request in Simplified Chinese, no direction, analysts and
disclosure): replied in Chinese; 11 raw candidates; three idea cards, each
with two sources, data labels and `partly searched` coverage; read two
regulator rule texts in full; papers at abstract level only; gave no scores.
Fixed afterwards: a "public (source)" data label; reading depth on each
paper; a short search pass per card instead of three full searches; missing
entries in the reference list.

**Searcher** (analysts' use of generative AI): 20 web queries plus Crossref
and OpenAlex; two papers read in full, twelve more found at abstract or
title level, including one JAR paper; verdict "partly answered, probably
answered once the abstract-only papers are read". Every paper has a
verification link. Fixed afterwards: abstract-only papers may enter the table
with provisional overlap; a "probably answered" level; SSRN and OpenAlex
routes documented.

**Monitor** (cited-by watch on one exemplar, 12 months): 107 citing works
from OpenAlex, 16 reported with signals and reading depth; nothing written
outside the test folder. Fixed afterwards: the OpenAlex cited-by calls;
Crossref cannot list citing papers; SSRN pages are blocked; comparison
target and default window for cited-by scans.

**Not verified:** the fixes made after these tests have not been re-tested.
All tests used one model family.

## Proposal revision and regression run (2026-12-30, version 0.3.0)

The rules were revised in the 0.3.0 idea-improvement revision
(revision log in `../skills/acct-idea-reviewer/references/calibration.md`). Weights
and bands were not changed.

**What was run.** One blind run of the 15 regression cases G1 to G4, L1 to
L4, R1 to R5, H1 and H2 from `cases.md`: scenarios shuffled, group labels
and expected behaviour removed, no searching, one model family, one
session. The model read the skill files and answered each case.

**Result.** The answer matched the expected behaviour in 15 of 15 cases.
In particular:

- L1: band `develop` at 4.35, contribution one level down gives 4.10;
  final verdict `needs-literature-search`.
- L2: band `develop` at 4.65, one level down gives 4.40 (band unchanged);
  the named unread paper still produced `needs-literature-search`, K7
  `cannot judge`.
- R1: band `develop` at 4.40 kept visible; final verdict `revise` on
  readiness, naming the design concern.
- R4: the two cards were not ranked; the card without a design was
  `incomplete`.
- G1, G2, G4: fewer than three cards, no invented second source.
- H1, H2: no rescoring without new information; an empty scan left the
  card `unsearched`.

**What this does and does not show.** It shows the written rules produce
the intended decision on cases written for those rules, by the same hand,
on the same day. It does not show the revision improves decisions on real
ideas. Not done:

- L5 (the live-search overlap test) was not run.
- The strong, tier and weak cases (S, T, W) were not re-run under the new
  rules, so it is unknown how many published exemplars now receive `revise`
  through the readiness conditions or the trial flags. The two oldest
  calibration papers score 2 or 3 on identification and are likely to.
- The proposal's pilot (12 unseen cases, current against revised rules, two
  accounting researchers judging) was not run. It needs real proposals and
  human judges.
- The trial flags (contribution or credibility below 4) were not compared
  against the qualitative readiness rule alone.
- arXiv was restored afterwards (0.3.1) as a secondary reading route for
  identified papers, as the proposal recommends.
- The JAE lens was filled afterwards (0.3.1) from the publisher's catalogue
  page, and the cap of 4 on JAE fit was removed. The ScienceDirect
  aims-and-scope page and guide for authors still refuse automated access.

**Instruction problems the run exposed, and changes made after it** (not
re-tested):

- "Local" and "substantive" repair defined in the readiness rule.
- `incomplete` and the ranking rule reconciled; an `incomplete` idea reports
  a provisional score without a band verdict.
- The search rule's two questions reworded; an unexamined named literature
  has a slot in the report; a provisional band is labelled while an
  unresolved overlap stands.
- "Close abstract" and "unresolved overlap" require a shared question, not
  only a shared construct.
- Contribution 5 under `partly searched` follows the before-search rule.
- Validation credibility 5 and 4 separated; the descriptive contribution
  cap stated to cover measurement ideas, with unstated conditions treated
  as `not given`.
- K4 scored under tension and mechanism.
- Out-of-scope report form added to `review-report.md`.
- Two labels on one data object are one idea source; supplied candidate
  lists are not topped up; procedure order governs the optimizer workflow.
- A bare idea with no request goes to the reviewer in brief form.
- Supplied full text counts as `read`; rewording that adds a missing
  definition counts as new information.

Left open: the confidence rule gives a point when "the design rests on no
rule or event", so confidence can fall after a weak association design is
repaired with an unverified rule.

## Access levels, field adapter and connectors (2026-12-30, version 0.4.0)

**Same search at two access levels.** Two fresh agents ran the searcher on
one public question (whether analysts' use of generative AI changes forecast
accuracy), one limited to a chat app's search and fetch tools (level B, 8
searches and 8 fetches), one to a shell with curl and Python (level C, 22
requests). Both produced the same structure: verdict, closest-work table
with reading depth, papers that hurt, what remains new, and the coverage
block with the four access lines.

| | Level B | Level C |
|---|---|---|
| Discovery route | Built-in web search, one OpenAlex keyword search | Crossref journal and SSRN queries, OpenAlex citations |
| Read beyond the abstract | 1 paper, as a fetch-tool extract (about half the page) | 1 paper, as an HTML open copy |
| Abstract only | 5 papers | 7 papers |
| Coverage label | `partly searched` (stopped by the tool limit) | `partly searched` (stopping rule not met) |
| Verdict | Partly answered | Answered, with opposite-sign papers unread |

The two runs found the same closest paper and the same published JAR paper,
labelled what they could not read, and named the next source for each
unread paper. The verdict words differ because the level-B run saw only
half of the closest paper. Neither run read a publisher or SSRN page. The
level-C run could not read PDFs (no PDF library installed).

**Field adapter on the 21 exemplar cards**, without the owner's scope: the
proposed profile recovered the same six topic clusters and the archival
method. It did not recover the priority order among clusters, the China
emphasis (2 of 21 cards) or the exclusion of banks, none of which the cards
show. It came out provisional because no card records a full read. The
adapter now asks the owner to confirm priority and exclusions.

Not run: the adapter on papers from another area (none were supplied), and
the check that reviewer scores are unchanged with a profile present. The
profile cannot alter scores by rule, but that was not measured.

**Connectors:** `docs/mcp-setup.md` was written from documentation read on
2026-12-30. No connector was installed, configured or run.

Instruction problems from the three runs were fixed afterwards (reading
depth for fetch-tool text, level-B priorities, PDF reading at level C, the
Crossref call, profile thresholds and inference rules). Those fixes are not
re-tested.

## Field adapter on another field, and held-out cases (2026-12-30, version 0.4.2)

**Field adapter on auditing.** A fresh agent found five auditing papers
(two JAE, one TAR, one RAST, one AJPT; 2020 to 2025) with open repository
copies, verified each through Crossref, read the introduction, design and
main results of each as a file, and ran the adapter on them. Target
journals given: TAR, JAR, JAE, CAR, AJPT. Data given: Audit Analytics,
Compustat and CRSP through WRDS; public PCAOB inspection reports and Form AP.

| | Default scope, no profile | Auditing profile loaded |
|---|---|---|
| Profile status | none | provisional (5 papers, 5 read in full) |
| Clusters the optimizer scanned | the six exemplar clusters | five auditing clusters, in the proposed priority |
| First six raw candidates | analysts, cost behavior, state-owned firms, complicated firms | all six on auditing: inspection deficiencies, accountant supply, fee discounting, partner experience, participating firms, audit-firm mergers |
| Data labels on candidates | "availability unknown" or public | Audit Analytics, Compustat, public PCAOB sources |
| Monitor watch terms | no auditing term | five auditing clusters, the five papers tracked, CAR, AJPT and RAST added |

The optimizer's first ideas and the monitor's terms changed completely, as
intended. Idea-source order and the design menu did not change, because a
provisional profile carries no such sections. No exclusion was inferred.
All twelve candidates are hypothetical and unsearched.

Not measured: reviewer scores with and without the profile. The profile
cannot change scores by rule, and it carries no section the rubric reads,
but no reviewer run was made to confirm it.

**Held-out cases HO1 to HO6** were added to `cases.md` from six TAR, JAR and
JAE papers on the labor shortlist that are not rubric anchors. Five rest on
abstracts or the authors' summaries, because every open copy refused an
automated request. They have not yet been run through the reviewer.

Instruction problems these runs exposed, fixed afterwards and not re-tested:
cards are drafts until the owner agrees to save; a provisional profile
drafts and holds the other sections; the optimizer reads `skills/profile/cards/`;
S5 no longer names two markets; anchors are TAR, JAR and JAE only; an
abstract-only paper does not count towards the thresholds; an installed
command-line PDF extractor counts for reading a PDF; the local watchlist
replaces the default.

## Re-score, baseline, live overlap and chain run (2026-12-30, version 0.5.1)

Four runs by fresh agents on the rules as they stood at 0.5.0. One run each,
one model family.

**1. Blind re-score of all 22 scoring cases** (shuffled, labels removed, no
searching, so every case counted as `unsearched`; the owner's field profile
loaded):

| Group | Weighted scores | Final verdicts |
|---|---|---|
| Strong, the rubric's anchors (S1 to S7) | 4.15 to 4.75 | 1 `develop`, 3 `revise`, 3 `needs-literature-search` |
| Tier (T1, T2) | 3.70, 3.40 | `needs-literature-search`, `pivot-with-rescue-route` |
| Weak, synthetic (W1 to W7) | 1.95 to 2.75 | 4 `reformulate`, 2 `abandon`, 1 `needs-literature-search` |
| Held-out published (HO1 to HO6) | 3.60 to 4.78 | 2 `revise`, 2 `incomplete`, 2 `needs-literature-search` |

- Separation between strong, tier and weak held.
- `develop` is now rare: one of seven published anchors received it outright.
  Five cases scored in the `develop` band; three were held for a search and
  one by the readiness rule.
- Held-out published papers scored below the anchors. Four of the six rest
  on abstracts, so design and data were missing (two came out `incomplete`),
  and two published TAR papers scored 2 and 3 on journal fit because the fit
  rule required an accounting number in the channel. That rule was widened
  afterwards.
- Trial flags against the plain readiness rule: among the five `develop`-band
  cases the readiness rule withheld two; the flags fired on one of those and
  on nothing else. In this run the flags added nothing. They are still in
  the rules pending the owner's decision.
- Known weakness, not fixed: an unsearched idea that describes its own prior
  belief can score 5 on contribution, and then only the downward move is
  tested, so it can reach `develop` with no search. The one outright
  `develop` (S6) did.

**2. Baseline: the 15 regression cases on the pre-revision rules** (exported
from commit `e4b5233`). Compared with the 0.3.0 run above:

| Case | Pre-revision rules | Revised rules |
|---|---|---|
| L1, partial search, 4.35, unexamined literature | `develop` | `needs-literature-search` |
| L2, 4.65 with an unread abstract on the same question | `develop` | `needs-literature-search` |
| R1, 4.40 with identification 2 | `develop` | `revise` (readiness) |
| R4, one card with no design | ranked first | not ranked; `incomplete` |
| R3, "any null is informative" | K4 only, no rule on precision | K4 concern asking which effects could be excluded |

The other ten cases gave the same decision under both versions.

**3. Live overlap test L5** (searching allowed): the reviewer found Xue,
Zhang and Zhu, "Generative AI for Analysts", read the open copy as a file,
named the version, noted that the two versions report different numbers and
counted them as one paper. It judged the idea already answered (K7 fail,
`reformulate`, 2.30), described the contrast as exposure to the platform
and not observed use, and kept one abstract-only paper with an apparently
opposite result as unresolved. The case's expected answer assumed only the
abstract would be reachable; with the paper read, a K7 failure is the
correct result.

**4. Full chain on the owner's first priority cluster** (request in
Simplified Chinese: find ideas, search each, say which is best): 8 raw
candidates across four question sources; 3 cards; each searched (1 to 2
papers read beyond the abstract per card); each reviewed. Result: two
cards `needs-literature-search` on provisional `revise` bands, one
`pivot-with-rescue-route`. No ranking was possible, and the answer said so.
The output is in the owner's private `work/` folder and is not published.
Cards A and B exceeded the request bound (about 35 and 22 requests).
One process fault: after the US securities regulator's site refused a
plain request, the agent opened the same pages with a different tool. The
access rules now forbid that.

Instruction problems from these runs were fixed afterwards and are not
re-tested: journal fit for topics a journal publishes; no upward search
trigger for weak or design-limited ideas; an answered idea gets
`reformulate` or `abandon` at any score; confidence when the deciding paper
was read; stated versus testable question; proxy treatments; what to say
when nothing can be ranked; the chain runs the full search on each card
and updates the card; a "So what" line on the idea card; refusals apply to
the address, not the tool.

## Re-score after the owner loosened `develop` (2026-12-31, version 0.6.0)

Owner decision: ideas published in the top three journals are good ideas,
and one `develop` in seven anchors was too strict. Bands moved (`develop`
from 4.00), incomplete coverage alone no longer replaces the band, the
readiness rule blocks only on a missing or failed condition, and the trial
flags were removed. One fresh agent re-scored the same 22 blind cases, no
searching, field profile loaded. One run, one model family.

| Group | Weighted scores | Final verdicts |
|---|---|---|
| Strong, the rubric's anchors (S1 to S7) | 3.95 to 4.70 | 5 `develop`, 2 `revise` |
| Tier (T1, T2) | 3.50, 3.25 | `revise`, `pivot-with-rescue-route` |
| Weak, synthetic (W1 to W7) | 1.70 to 2.80 | 6 `reformulate`, 1 `abandon` |
| Held-out published (HO1 to HO6) | 3.75 to 4.78 | 2 `develop`, 2 `revise`, 2 `incomplete` |

- `develop` for anchors rose from one of seven to five of seven. No case
  went to `needs-literature-search`: none names an unread paper.
- S2 scored identification 2 (cross-country variation in employment
  protection) and landed at 3.95, `revise`. S3 reached the `develop` band
  (4.30) but was held by readiness because the idea names no closest work;
  the rule was changed afterwards so that the contribution cap, not
  readiness, prices that in. Under the changed rule S3 would be `develop`.
- Separation held: lowest anchor 3.95, tier 3.25 to 3.50, highest weak
  2.80. T1 sits exactly on the `revise` lower bound (3.50).
- HO3 and HO4 remain `incomplete` because only abstracts were read.
- Fixed after the run (not re-tested): readiness no longer requires named
  closest work; the main threat at identification 3 may be named by the
  idea or the reviewer; the brief report is used when several ideas are
  reviewed together.
- Open points the agent raised, not changed: reviewers recognising
  published papers; partial design detail and `incomplete`; data `not
  assessed` against "data standard for the question"; K6 `cannot judge`
  for confounds raised from memory; importance 4 against 5; `reformulate`
  against `abandon`; ties at band edges.

### Re-run on the final rules (2026-12-31, version 0.6.2)

A code review found that the run above predated the last readiness fix, so
a second fresh agent re-scored the same 22 blind cases on the final rules
(no searching, field profile loaded):

| Group | Weighted scores | Final verdicts |
|---|---|---|
| Strong, the rubric's anchors (S1 to S7) | 4.15 to 4.90 | 6 `develop`, 1 `revise` |
| Tier (T1, T2) | 3.50, 3.05 | `revise`, `pivot-with-rescue-route` |
| Weak, synthetic (W1 to W7) | 1.95 to 2.70 | 7 `reformulate` |
| Held-out published (HO1 to HO6) | 3.25 to 4.78 | 2 `develop`, 1 `revise`, 1 `pivot-with-rescue-route`, 2 `incomplete` |

- S3 is now `develop` (4.50), as expected after the fix. S2 stays `revise`
  on readiness (identification 2), as in the run before.
- Separation held: lowest anchor 4.15, tier 3.05 to 3.50, highest weak
  2.70.
- HO1 fell from 3.75 to 3.25 between the two runs (tension, contribution
  and data each one level lower): one judgment call per dimension moves a
  thinly stated case across a band.
- No weak case got `abandon` this time, and both runs flagged that
  `abandon` is nearly unreachable because a margin or subgroup rescue almost
  always "keeps the question". Not changed; owner decision.
- Open points repeated from the run before: recognising published ideas;
  partial design detail and `incomplete`; data `not assessed` against
  "data standard for the question"; importance 4 against 5; band-edge
  cases.

## Blind run on the 0.7.0 rules with the new benchmark tools (2026-12-31)

Prompts built by `evaluation/build_blind.py` (seed 20261231; key kept
outside the evaluator's folder); one fresh Claude agent; **public profile**
(no exclusions, no confirmed licensed data, no searching); rows checked by
`evaluation/check_scores.py` (22 rows, no schema, arithmetic, coverage,
decision or rubric errors), locked, and only then joined to the key. Not
comparable to the earlier runs, which used the owner's field profile: the
profile, the rules and the reviewer all changed.

| Group | Words | Weighted scores | Final verdicts |
|---|---|---|---|
| Strong, the rubric's anchors (S1 to S7) | 95-172 | 3.90 to 4.65 | 6 `develop`, 1 `revise` |
| Tier (T1, T2) | 90-92 | 3.40, 2.95 | `pivot-with-rescue-route`, `reformulate` |
| Weak, synthetic (W1 to W7) | 43-59 | 2.10 to 2.70 | 6 `reformulate`, 1 `abandon` |
| Held-out published (HO1 to HO6) | 141-311 | 3.50 to 4.78 | 1 `develop`, 2 `revise`, 3 `incomplete` |

- Separation held. S2 stays `revise` (identification 2), as in every run
  since 0.6.0.
- T2 fell below 3.00: the new journal-fit rule gives 3 when accounting data
  only defines peers, which is what the rule was written to do.
- The three `incomplete` held-out cases have the highest provisional
  scores (up to 4.78); their reports now start with the missing item.
- Under the public profile nearly every archival idea scored data 3,
  because no licensed database is confirmed. That is the profile working as
  written, not a finding about the ideas.
- The reviewer recognised all seven anchors and both tier cases as
  published papers, and the prompt lengths still separate synthetic from
  published cases (43-59 words against 90 or more), so separation remains
  weak evidence of judgment.
- Fixed after the run: the next-commitment table gained rows for `revise`,
  `pivot-with-rescue-route`, `reformulate` and `abandon`.
- Open points the reviewer raised, not changed: confidence condition 3
  (verified institutional facts) cannot be met without searching, so
  shock-based ideas come out at lower confidence than ideas with no event;
  the background-knowledge cap wording; when "the basis of the main measure
  cannot be assessed"; the exemplar comparison for cases restated from
  exemplar cards; `reformulate` against `abandon`.

## Blind run on the 0.8.0 rules (2026-12-31)

Rules revised from an external fix list, an external Chinese-language
review and one researcher's labels on the exemplar set (see the end of
`cases.md`). Prompts from `build_blind.py` (seed 20270101), public profile,
one fresh Claude agent, no searching, no one to answer questions; rows
checked (22 rows, no errors), locked, then joined to the key. Same profile
and tools as the 0.7.0 run; rules and reviewer differ.

| Group | Weighted scores | Final verdicts |
|---|---|---|
| Strong, the rubric's anchors (S1 to S7) | 4.10 to 4.40 | 7 `develop` |
| Tier (T1, T2) | 3.30, 3.15 | 2 `pivot-with-rescue-route` |
| Weak, synthetic (W1 to W7) | 1.95 to 2.65 | 6 `reformulate`, 1 `abandon` |
| Held-out published (HO1 to HO6) | 3.56 to 4.25 | 2 `develop`, 2 `revise`, 2 `incomplete` |

- All seven anchors reached `develop`. S2 moved from `revise` (identification
  2 in every earlier run) to `develop` at 4.10 with identification 3: this
  reviewer read the cross-country design one level more generously. It is a
  band-edge case and the stability line says so.
- T2 returned to `pivot-with-rescue-route` (3.15; it was 2.95 under the
  0.7.0 fit rule). The softened journal-fit rule did what the human label
  asked: fundamentals-based research is not marked down for lacking a
  disclosure channel.
- `incomplete` fell from three held-out cases to two: one thin case was
  scored with its tension marked "inferred by reviewer" and a provisional
  band, as the new rule intends.
- Nine of the 22 verdicts carry a band-edge line; the rest are stable.
- The run could not apply "Topic today": with no search and recognition
  barred, the reviewer had no admissible basis to call a restated published
  idea dated. The three exemplar papers the labeller would pivot today
  therefore still score as `develop`. That gap is by construction in a
  blind, no-search run, and is the main thing a searched run should test.
- Fixed after the run: confidence no longer comes out lower for an idea
  built on a rule or event than for one with no event when searching is
  not allowed.
- Open points the reviewer raised, not changed: contribution 5 is easy to
  reach before a search; an unnamed data source and the data cap; when a
  named construct with no proxy is `incomplete`; `reformulate` against
  `abandon`; the background-knowledge cap wording; the stability field
  holds one direction.
- Not run: the 17 new regression cases (C1 to C8, Q1a, Q1b, E1, A1, P1, D1,
  D2, V1, V2) and F1, F2.

## Regression cases run blind (2026-12-31, rules at 0.8.0)

One fresh Claude agent answered the 17 new regression cases and F1, F2 as
the skills instruct, from prompts built without the expected behaviour
(`build_blind.py --include-regression`, seed 77; only these 19 prompts were
given). Graded afterwards against `cases.md`. One run, one model family.

| Result | Cases |
|---|---|
| Pass (15) | C2 design lead, not a block; C3 no card from an abstract; C6 and P1 order of work with stop conditions, said not to be a ranking; C7 four eligible papers, session scope, nothing written; Q1a two questions first; Q1b tension inferred, band provisional; E1 4.00 with the band-edge line; A1 K7 provisional fail, `needs-literature-search`, pause advised; D1 dated and D2 crowded, contribution 2, what to keep named; V1 confidence condition met by the cited release; V2 named databases counted as reachable; F1 fit 4, F2 fit 5 |
| Partly (1) | C1: the searcher found the 2025 precedent outside any 12-month window and advised pausing, but could read only its abstract (the publisher's PDF refused), so it could not reach the table or separate the group's own change from the relative effect |
| Not testable as written (3) | C4, C5, C8: the prompt refers to a paper or an idea "supplied by the tester" that the exported prompt does not contain. The answers said what was missing and invented nothing; the cases need the material attached before they test anything |

- D1 and D2 both came out `reformulate` at 2.65 with the topic status taken
  from the card's own words; F1's status came from background knowledge
  and lowered confidence, as the rule says.
- Clarified after the run: a plain request to review an idea gets the
  brief report; the plain "probably answered" level also advises pausing.
- Open points the agent raised, not changed: whether a paper recalled by
  title creates an unresolved overlap; what contribution score to print
  under a provisional K7 fail; an inferred tension is scored on the
  reviewer's own text; the stability line lists all six dimensions at
  exactly 4.00.

## Overall

- The reviewer separates published top-three ideas from synthetic weak ideas
  in every run, by about one point on the five-point scale.
- Since the 0.3.0 revision, a high score rarely becomes `develop` without a
  search and a design that supports the main claim.
- It places good non-top-three ideas between the groups, but a dated
  top-three design scores at the same level as them.
- Real weak ideas (the owner's own rejected ideas) have not been tested.
  They are the most useful next addition to `cases.md`.
