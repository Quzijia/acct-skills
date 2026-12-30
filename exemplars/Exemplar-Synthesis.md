# Exemplar synthesis: what the 20 papers teach

This file summarizes patterns across the 20 exemplar cards in `exemplars/cards/`.
It feeds two skill files: `acct-idea-optimizer/references/idea-sources.md` and
`acct-idea-reviewer/references/rubric.md` (plus `kill-tests.md`).

Basis and limits: each paper's introduction, design and conclusion were read in
full and results mostly taken from the authors' own summaries. Judgments here
are the reader's. No literature search was done, so every idea seed in section
7 is unverified and may already exist.

## 1. The set at a glance

| # | Paper (short) | Outlet | Role | Cluster | Main idea source |
|---|---|---|---|---|---|
| 1 | Demand uncertainty and cost behavior | TAR 2014 | Calibration | Labor and costs | Inverted a textbook belief |
| 2 | Employment protection and cost stickiness | JAE 2013 | Calibration | Labor and costs | Borrowed theory and index |
| 3 | Immigration policy and misconduct | JAR 2025 | Calibration | Labor and costs | Rule change plus borrowed theory |
| 4 | Generative AI in financial reporting | JAR forthcoming | Calibration | Technology | New measure, validated |
| 5 | Beyond old boys' clubs | JAR 2026 | Calibration | Analysts | New data, reverses a prior result |
| 6 | Government-brokerage analysts | TAR forthcoming | Calibration | Analysts | Home institution plus recent theory |
| 7 | Analyst use of regulatory filings | Management Science 2021 | Near-calibration | Analysts | New data |
| 8 | Duration of patent examination | Management Science 2009 | Pattern | Patents | New data, resolves a conflict |
| 9 | Firm complexity and drift | Review of Accounting Studies 2022 | Pattern | Complexity | Follow-up to paper 10 |
| 10 | Complicated firms | JFE 2012 | Pattern | Complexity | Disclosure rule creates data |
| 11 | Technological links | JFE 2019 | Pattern | Complexity / patents | Borrowed measure in a known template |
| 12 | Board reforms worldwide | JFE 2017 | Pattern | Governance | Many rule changes, resolves a conflict |
| 13 | Build or buy | RFS 2025 | Pattern | Labor and costs | New data and measure |
| 14 | Quick or broad patents | RFS 2022 | Pattern | Patents | Known design, new treatment |
| 15 | Patent claims and scope | Research Policy 2019 | Pattern | Patents | New measure, released publicly |
| 16 | AI and the audit process | SSRN 2022 (probably RAST) | Pattern | Technology | New data plus interviews |
| 17 | Taxi rides and private meetings | Working paper 2026 | Pattern | Analysts | New data |
| 18 | Disrupted roadshows | Working paper 2025 | Pattern | Investor communication | Weather shock |
| 19 | What gets measured gets managed | NBER working paper 2022 | Pattern | Performance measurement | Rule change in home institution |
| 20 | Gender gap in patenting experiment | USPTO working paper 2022 | Pattern | Patents | Agency experiment |

"Calibration" means published or accepted in TAR, JAR or JAE. Only six of the
twenty qualify, so the reviewer's anchors rest on a small base.

## 2. Where the ideas came from

Counting every source a paper clearly drew on (a paper can count twice):

| Idea source | Papers | Count |
|---|---|---|
| New data or a new measure that makes something observable | 4, 5, 7, 8, 10, 13, 14, 15, 16, 17, 18, 20 | 12 |
| Theory or a measure borrowed from another field | 2, 3, 6, 9, 10, 11, 13 | 7 |
| A rule change or outside shock | 3, 4, 10, 12, 18, 19 | 6 |
| Conflicting or null prior findings | 5, 8, 12, 13, 17 | 5 |
| An institutional feature of one country | 2, 6, 17, 19 | 4 |
| Follow-up that extends a recent paper | 9, 11, 14 | 3 |
| Practitioner puzzle or interviews | 16, 18, 20 | 3 |
| Inverting a shared assumption | 1 | 1 |

What this means for `idea-sources.md`:

- **Put "new data or measure" first.** It is the most common source in this set,
  and it appears in three of the six calibration papers.
- **Sources work in pairs.** Every calibration paper combined two: data plus a
  prior result to overturn (5), a shock plus a theory (3), an institution plus a
  theory (6), a theory plus a measure (2), a model plus an inverted belief (1),
  a technology plus a validated measure (4). The optimizer should require each
  idea card to name two sources, one supplying the question and one supplying
  the means to answer it.
- **Follow-ups landed lower.** The pure extensions (9, 11) are in good journals
  but the one accounting example is outside the top three. Treat "extend paper
  X to setting Y" as a starting point that needs a second source.

## 3. What the six calibration papers have in common

These become the anchors for a score of 5 in `rubric.md`.

1. **A prediction that could go the other way, stated early.** Each gives the
   opposing argument its own paragraph in the introduction: visa holders may be
   more law-abiding (3); women may gain less (5); firing costs also discourage
   hiring (2); uncertainty should favor flexibility (1).
2. **A sign or pattern that simple rival stories cannot produce.** Optimism that
   reverses with market conditions (6); an effect for accounting roles and not
   engineering roles (3); a placebo cost category (1); equal use but unequal
   benefit (5).
3. **Tests built around named alternatives.** Not a list of generic robustness
   checks, but one test per rival explanation.
4. **A general question first, the setting second.** Paper 6 introduces China
   in its third paragraph. Paper 3 is about misconduct, with immigration as the
   lever.
5. **An economically meaningful size, stated in plain units** relative to a
   base rate.
6. **Candid limits.** Papers 3, 4 and 5 state what they cannot show.

A descriptive paper can qualify (4), but only because it validated a doubted
measure, shared it, and was first on an important change.

Era matters: papers 1 and 2 rely on cross-sectional association. The recent
ones (3, 5, 6) use shocks, tight fixed effects or reversals. The reviewer
should judge identification by current standards.

## 4. What kept other papers out of that group (reader's inference)

- An extension of a known result without a second source of novelty (9).
- A fourth entry in an established template, where the increment depends
  entirely on the new link (11).
- Association without an outside source of variation in a setting where one is
  now expected (16, 7).
- Purely exploratory analysis (8), acceptable in 2009 and harder now.

These become entries in `kill-tests.md`, each with a repair: add a second idea
source, find a shock, or find a pattern that rivals cannot explain.

## 5. Design recipes worth copying

| Recipe | Seen in | Use when |
|---|---|---|
| Treated and control share the main selection concern; treatment is exposure of the accounting function | 3 | A broad shock hits many firms |
| Placebo group and placebo outcome, each aimed at one rival story | 3, 1 | Concurrent events threaten the design |
| Hold access constant, compare returns across groups | 5 | A gap could be access or ability |
| Within-unit reversal when status changes | 6, 10 | Fixed differences between groups are the worry |
| Treatment intensity from a detail of the rule itself | 19 | A uniform rule meets different firms |
| Reviewer or examiner habits as an instrument | 14 | Cases are assigned without regard to quality |
| Random outside disruption of an unobserved activity | 18 | The activity cannot be measured |
| Validate a proxy by where it should and should not move | 17, 4 | The measure will be doubted |
| Plant known amounts in real data and test detection | 4 | A detection tool is the measure |
| Add the failures to a sample of successes | 8 | Only completed cases are usually observed |
| Own effect plus effect on rivals | 14 | You want a larger contribution from one design |
| Build a comparison portfolio from simple firms | 10 | Complexity is the construct |

## 6. How the introductions are built

- First paragraph: a general question or an accepted belief, not the setting.
- By the third paragraph: why the answer is not obvious.
- The headline number early, relative to a base rate.
- A concrete example carried through (the invented three-segment firm in 10,
  the two named analysts in 5, two regulators in 19, two real companies in 11).
- Contributions listed against two or three named literatures, with one
  sentence of increment each.
- A paragraph on what the result is not.

## 7. Clusters and unverified idea seeds

Clusters in the set:

1. **Labor and adjustment costs:** 1, 2, 3, 13 (and 16, 19 at the edges).
2. **Analysts and information acquisition:** 5, 6, 7, 17.
3. **Firm complexity and linked firms:** 9, 10, 11.
4. **Patents and examination:** 8, 14, 15, 20 (and 11).
5. **Technology in reporting and auditing:** 4, 16.

Seeds that come from combining clusters. All are hypothetical and unsearched;
run the literature searcher before investing in any of them.

- **Labor rules and reporting.** Paper 3 links the cost of job loss to
  misreporting; paper 2 links firing costs to cost behavior. Do changes in
  employment protection or residence rules for accounting staff affect
  reporting quality or internal control outcomes?
- **Uncertainty meets firing costs.** Paper 1 says uncertainty raises committed
  capacity; paper 2 says firing costs make capacity expensive to shed. Does the
  uncertainty effect weaken where dismissal is costly?
- **Performance measures and cost behavior.** Paper 19 shows a capital charge
  changes investment. Does it change cost stickiness or the fixed-variable mix?
- **Complexity built versus bought.** Paper 9 finds internally built segments
  are harder for investors; paper 13 explains when firms build. Is the
  information penalty larger where human-capital distance is greater?
- **Technology and the junior workforce.** Papers 16 and 4 show the technology
  entering audit and reporting. How does it change the cost structure and
  staffing flexibility of accounting functions, in the terms of cluster 1?
- **Analysts and complex or technology-linked firms.** Do analysts who read
  more filings (7) or meet managers (17, 5) close the gaps documented in 9, 10
  and 11?

## 8. Changes to make in the skill files

- `idea-sources.md`: reorder so new data and measures come first; add the
  two-source requirement; add the recipes in section 5 as prompts.
- `idea-card.md`: add two fields, "Second idea source" and "Pattern a rival
  story cannot produce".
- `rubric.md`: use section 3 as the description of a 5 on contribution, tension
  and identification; use section 4 for a 2 or 3.
- `kill-tests.md`: add "extension with no second source" and "association where
  a shock is now expected".
- `journal-lenses.md`: note that the set contains no experimental or purely
  analytical paper and only one auditing paper, so lenses for those must come
  from elsewhere.

## 9. Limits of this set

- Six calibration papers is thin, and three are from one journal.
- No tax, no experimental and no purely analytical exemplars; one auditing
  paper; one management-accounting paper in a top-three journal from the last
  decade is missing (the two cost-behavior papers are from 2013 and 2014).
- No rejected or weak ideas. The reviewer cannot be calibrated on good papers
  alone; section 8 of the build brief asks for at least five weak cases.
- Seven of the twenty are finance or innovation papers. They are useful for
  patterns but reflect different journal tastes.

## Note added 2026-12-30

A twenty-first card was added after this synthesis was written:
`cards/He-Tian-Yang-Zuo-2020-Asymmetric-Cost-Behavior-and-Dividend-Policy.md`
(Journal of Accounting Research 2020, calibration, labor and costs). It makes
seven calibration exemplars, four of them in JAR. It also combines two idea
sources (an accounting construct lent to a finance outcome, plus a borrowed
regression-discontinuity design on close union elections), consistent with
section 2. Its card notes that close union elections and wrongful-discharge
laws are now common shocks to labor adjustment costs, which affects the seed
"uncertainty meets firing costs" in section 7. See also
`Reading-Shortlist-Labor-Cluster.md` for further labor-cluster leads.
The counts and tables above have not been rewritten.
