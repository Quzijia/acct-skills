# Build brief: accounting research skills (4-skill first version)

You are working in a private repository that started as a clone of
`mikubaka88/CCFA-Skills` (MIT licensed). That project is a family of 18 skills
for computer-science conference papers. Your job is to rebuild a small part of
it as a skill family for **accounting research aimed at The Accounting Review
(TAR), Journal of Accounting Research (JAR) and Journal of Accounting and
Economics (JAE)**.

The owner's main difficulty is **coming up with research ideas**. The idea
skills are therefore the product; everything else exists to support them.

## Setup (done once by the owner, in PowerShell on Windows)

The private repository is `https://github.com/Quzijia/acct-skills`. The GitHub
command-line tool (`gh`) is not installed on this machine and is not required;
plain `git` is enough.

```powershell
git --version
cd D:\MyFiles\acc-skills
git clone https://github.com/mikubaka88/CCFA-Skills.git .
git remote rename origin upstream
git remote add origin https://github.com/Quzijia/acct-skills.git
git push -u origin HEAD
git remote -v
```

Notes for the owner:

- If `git --version` fails, install Git for Windows from
  `https://git-scm.com/download/win` and reopen PowerShell.
- The folder must be empty for `git clone ... .` to work.
- The first push opens a browser window; sign in to GitHub as `Quzijia`.
- Afterwards `origin` must point to `Quzijia/acct-skills` and `upstream` to the
  original project.
- Then save this file in the folder, run `claude`, and say: "Read
  ACCT-Skills-Build-Brief.md and follow it. Show me your plan before the first
  commit."

Notes for Claude Code:

- If the steps above have not been done, stop and walk the owner through them
  rather than improvising. Do not use `gh` unless the owner has installed it.
- Start by running `git remote -v` and `git status`. Push only to `origin`.
  Never push to `upstream`.
- This is a Windows machine. Use commands that work in the shell you are given,
  and check file encodings are UTF-8 when writing Chinese text.

## 0. Owner profile (the owner fills this in before you start)

If any line below is still blank when you begin, ask the owner once, in a
single question, then record the answers in `acct-common/references/owner-profile.md`.

```text
Area (financial reporting / audit / tax / managerial / other):
Method (archival / experimental / analytical / mixed):
Data access (e.g. WRDS, Compustat, CRSP, Audit Analytics, CSMAR, hand-collected):
Home market or institutional setting of special interest:
Topics already worked on:
Topics to avoid:
Working language for outputs (English / Chinese / both):
```

## 1. Scope

Build exactly four skills. Do not port the other fourteen.

| New skill | Built from | Purpose |
|---|---|---|
| `acct-common` | `ccf-common` (heavily reduced) | Shared rules: evidence, privacy, who owns which deliverable |
| `acct-idea-optimizer` | `ccf-idea-optimizer` | Turn a vague direction, or no direction at all, into concrete idea cards |
| `acct-idea-reviewer` | `ccf-idea-reviewer` | Judge an idea the way a top-three editor and referees would |
| `acct-literature-searcher` | `ccf-literature-searcher` | Find the closest papers and report what each one already does |

Out of scope for this version: writing, research design execution, figures,
response letters, submission checks, the configurator web app, the preferences
and continuity scripts, the `agents/openai.yaml` files, the plugin manifests.

## 2. Before changing anything

1. Read these source files in full, because you are adapting their design:
   - `ccf-idea-reviewer/SKILL.md` and everything in `ccf-idea-reviewer/references/`
   - `ccf-idea-optimizer/SKILL.md` and everything in `ccf-idea-optimizer/references/`
   - `ccf-literature-searcher/SKILL.md` and its `references/`
   - `ccf-common/SKILL.md`, `ccf-common/references/privacy-and-evidence.md`,
     `ccf-common/references/review-output-standards.md`
2. Work on a branch named `acct-v0.1`.
3. Keep `LICENSE` unchanged. Add a `NOTICE.md` stating that this work is adapted
   from `mikubaka88/CCFA-Skills` under the MIT license.
4. Write a short plan and show it to the owner before the first commit.

## 3. Design to keep from the source

These are the parts of the original that make it work. Preserve them.

- **Thin entry, deep references.** `SKILL.md` is a short workflow (aim for under
  120 lines). Domain knowledge lives in `references/*.md` and is loaded only when
  a step needs it.
- **Judging and developing are separate.** The reviewer assesses and names the
  smallest repair; it does not rewrite the idea. The optimizer develops; it does
  not score. If the two hand work back and forth, each round must resolve a
  concern or add information, otherwise stop and name what would settle it.
- **Evidence discipline.** Never invent a paper, a result, a data set, or a
  referee opinion. Read the relevant part of a paper before claiming overlap.
  Mark literature coverage as searched, partly searched, supplied-only, or
  unsearched. Unsearched novelty is uncertain, not low.
- **Anchored criticism.** Each concern gets a stable ID and states the exact
  claim it attacks, the basis, why it matters, and the smallest repair. IDs
  survive across revisions.
- **Separate quality, potential and confidence.** Low confidence is not a low
  score.
- **Rescue routes.** A weak idea gets a concrete reformulation where one exists.
  Use "abandon" only when no meaningful version remains.

## 4. Design to change for accounting

### 4.1 Identification and data are part of the idea

The source reviewer is concept-only and excludes experiments. Do not carry that
over. In empirical accounting an idea without a setting, an identification
strategy and obtainable data is not yet an idea. The reviewer still must not
demand results, but it does assess whether the design could credibly answer the
question. For analytical papers, replace this with model tractability and
whether the assumptions drive the result. For experiments, replace it with
whether the manipulation isolates the construct and the participant pool fits.

### 4.2 Remove the source's plumbing

- Remove the `metadata.ccf_skill_controls` block and every reference to handoff
  modes, task modes, preferences, the configurator and continuity scripts.
- Remove the rule that `ccf-humanization` runs first.
- Frontmatter keeps only `name` and `description`. Write each description so it
  triggers on natural phrasing in English and Chinese (for example "is this idea
  publishable", "help me find a topic", "这个选题能发TAR吗", "帮我找研究想法").
- Replace every `ccf-` name and every CS venue reference.

## 5. File plan

```text
acct-common/
  SKILL.md
  references/
    evidence-and-privacy.md
    review-output-standards.md
    journal-lenses.md
    owner-profile.md
acct-idea-optimizer/
  SKILL.md
  references/
    idea-sources.md
    tension-and-mechanism.md
    identification-menu.md
    idea-card.md
    rescue-patterns.md
acct-idea-reviewer/
  SKILL.md
  references/
    rubric.md
    calibration.md
    referee-panel.md
    review-report.md
    kill-tests.md
acct-literature-searcher/
  SKILL.md
  references/
    search-sources.md
    closest-work-table.md
exemplars/
  README.md
  inbox/            (git-ignored; owner drops PDFs here)
  cards/            (one markdown card per paper)
evaluation/
  cases.md
  results.md
README.md
NOTICE.md
```

After the new skills are complete and checked, delete the unused `ccf-*`
folders, `assets/`, `demo/`, `docs/`, `tools/`, the plugin folders and the old
READMEs in one separate commit, so the deletion is easy to review or undo.

## 6. Content specification

Write the content yourself from the specifications below. Treat every statement
about journals and the literature as a starting heuristic to verify, not as fact.

### 6.1 `acct-idea-optimizer/references/idea-sources.md` (most important file)

A systematic procedure for generating ideas when the owner has none. For each
source, give the questions to ask, where to look, and one worked illustration
that is clearly marked as hypothetical.

1. **Rule changes as shocks.** New or amended accounting standards, securities
   regulation, audit regulation, tax law, stock-exchange rules, enforcement
   changes. Ask: who was treated, who was not, when, and was the timing
   plausibly unrelated to the outcome?
2. **New data.** Newly disclosed items, newly digitised records, text, audio,
   regulatory filings, platform data. Ask: what construct can now be measured
   that earlier papers had to proxy?
3. **Conflicting findings.** Two credible papers that disagree. Ask: what
   condition would make both right?
4. **Borrowed theory.** A prediction from economics, finance, psychology or
   sociology that has not been tested where accounting information is the
   mechanism.
5. **Practitioner puzzles.** Something preparers, auditors, analysts or
   regulators do that current theory does not explain.
6. **Institutional features of the owner's home market.** Use
   `owner-profile.md`. The feature must teach something general, not only
   replicate a known result in another country.
7. **Future-research sections and editor calls.** Recent review articles,
   conference discussant remarks, special-issue calls.
8. **Assumption inversion.** A belief most papers in an area share. Ask: where
   would it fail?

End the file with a procedure: scan the sources against the owner profile,
produce at least six raw candidates across at least three different sources,
merge duplicates, then develop the strongest three into idea cards.

### 6.2 `tension-and-mechanism.md`

Replaces the source's `problem-method-blueprint.md`. Cover:

- **Tension.** Why the prediction is not obvious. State the argument for a
  positive effect and the argument for a negative or null effect. If no credible
  opposing argument exists, the idea lacks tension.
- **Economic mechanism.** The channel, in terms of the standard forces:
  information asymmetry, agency conflict, contracting, proprietary costs,
  litigation and reputation, monitoring, incentives, attention limits.
- **Alternative explanations.** List them and state what observation would
  separate each from the proposed mechanism.
- **Cross-sectional predictions.** Where the effect should be stronger or
  weaker if the mechanism is right.
- **The "so what".** Who changes a decision or a belief if the result holds:
  standard setters, regulators, investors, auditors, managers, or researchers.

### 6.3 `identification-menu.md`

A neutral menu, with the main threat to each design and what makes it
believable: difference-in-differences around a rule change (including staggered
adoption concerns), regression discontinuity at a threshold, instrumental
variables, matched samples, within-firm changes, event studies, structural
estimation, laboratory and field experiments, analytical models. Include
construct validity of the main measures. Do not present any design as
automatically acceptable.

### 6.4 `idea-card.md`

```text
Working title:
Research question (one sentence):
Tension (why it could go either way):
Mechanism:
Setting or shock:
Identification:
Data and sample (source, period, rough size, is it obtainable by the owner):
Main measures (and what they proxy for):
Closest three to five papers (with what each already shows):
Incremental contribution over them:
Strongest alternative explanation:
What we learn if the result is null:
Best-fit journal and why:
Biggest risk:
Literature coverage: searched / partly searched / supplied-only / unsearched
```

### 6.5 `acct-idea-reviewer/references/rubric.md`

Six dimensions, scored 1 to 5, weights sum to 100. Keep the source's rules on
"not assessed", weighted coverage and separate confidence.

| Dimension | Weight | Question |
|---|---:|---|
| Contribution over closest work | 25 | What do we learn that the closest papers do not already show? |
| Tension and economic mechanism | 20 | Is the prediction non-obvious, and is the channel well reasoned? |
| Identification credibility | 20 | Could this design separate the mechanism from the alternatives? |
| Importance of the question | 15 | Who would change a belief or a decision? |
| Data and measurement | 10 | Are the data obtainable and do the measures capture the construct? |
| Journal fit | 10 | Does it match what the target journal publishes? |

Rewrite the 1 to 5 anchors in accounting terms. Adjust the method-specific
dimensions for experimental and analytical ideas as described in 4.1.

### 6.6 `calibration.md`

Start with the source's bands (4.3 and above: develop; 3.7 to 4.3: revise;
3.0 to 3.7: pivot with a rescue route; below 3.0: reformulate or abandon) and
its override rule for a single decisive flaw. Add `needs-literature-search` as a
verdict when contribution is decisive and not yet grounded. State clearly that
a verdict is about whether to invest further work, not a prediction of
acceptance. Revise the bands after the evaluation in section 8.

### 6.7 `referee-panel.md`

Four lenses, reported in one consolidated review, and labelled honestly as
perspectives of one reviewer rather than independent referees:

- **Editor:** contribution, the "so what", fit, would this be desk-rejected?
- **Identification referee:** endogeneity, selection, confounding events,
  measurement error, what the design cannot rule out.
- **Theory referee:** tension, mechanism, whether the hypotheses follow.
- **Institutional lens:** is the description of the rule, the practice or the
  market accurate, and would a practitioner recognise it?

### 6.8 `kill-tests.md`

Quick checks run before the full review. Each failure must come with a repair
attempt before the idea is dropped.

- It is a known relation re-estimated in a new country or period with no new
  mechanism.
- It is a finance or economics result with an accounting label added.
- The prediction has no credible opposing argument.
- A null result would teach nothing.
- The key variable cannot be measured with data the owner can get.
- A confounding event coincides with the shock.
- The closest paper already answers the question.
- The question has an obvious answer that nobody would doubt.

### 6.9 `acct-common/references/journal-lenses.md`

Before writing this file, fetch the current aims-and-scope and editorial policy
pages for TAR, JAR and JAE, and base the file on them, with the links and the
date you read them. Summarise in your own words; do not copy passages. Also add
one short lens each for archival, experimental and analytical work. Mention
Contemporary Accounting Research and Review of Accounting Studies only as
fallback outlets. If you cannot reach a page, say so in the file rather than
writing from memory.

### 6.10 `acct-literature-searcher`

Sources to search: the three target journals' published and forthcoming lists,
SSRN, recent programmes of major accounting conferences, and Google Scholar
forward citations of the closest known paper. Output is the closest-work table:

| Paper (year, outlet, link) | Question | Setting and design | What it already shows | Overlap with the idea | What remains new |
|---|---|---|---|---|---|

Working papers count. A forthcoming paper that answers the question is a
finding, and must be reported even though it is unwelcome.

### 6.11 Exemplar bank

`exemplars/README.md` explains the workflow: the owner places PDFs of published
top-three papers in `exemplars/inbox/`; you read each and write one card to
`exemplars/cards/` using the idea-card fields plus "how the introduction states
the contribution" and "where the idea appears to have come from" (which of the
eight sources in 6.1). Summarise in your own words and never copy text from the
papers. The optimizer consults these cards as patterns. Add `exemplars/inbox/`
to `.gitignore` so PDFs are never committed.

## 7. Rules for you while building

- Do not invent papers, authors, findings, regulations or data sets. Every
  illustration that is not a verified real example is labelled hypothetical.
- Do not copy text from the journals' websites or from papers.
- Keep the owner's unpublished ideas private: never include them in web search
  queries in identifiable detail; search on public topic terms only.
- Do not push to any remote other than the owner's private repository. Before
  the first push, run `git remote -v` and confirm with the owner.
- Commit in small steps with clear messages: one commit per skill, one for the
  exemplar scaffolding, one for evaluation, one for the cleanup deletion.

## 8. Checks before you call it done

1. Every `SKILL.md` has valid frontmatter with `name` and `description`, and
   every file it references exists.
2. `grep -ri "ccf" acct-* exemplars evaluation README.md` returns nothing except
   the attribution in `NOTICE.md`.
3. Build `evaluation/cases.md` with the owner: at least five ideas from
   published top-three papers (stated as they would have looked before the paper
   was written) and at least five weak ideas, including the owner's own rejected
   ones if they agree. Run the reviewer on all of them and record verdicts in
   `evaluation/results.md`. If the reviewer does not separate the two groups,
   revise the rubric anchors and the bands, and say what you changed.
4. Run the optimizer once from an empty prompt ("I have no idea, help me find a
   topic") using only the owner profile, and confirm it returns at least three
   idea cards drawn from at least three different idea sources, each with its
   literature coverage stated.
5. Write a `README.md` covering what the four skills do, how to install them,
   three example prompts, and the known limits.
6. Report to the owner: what was built, what was verified, what was not, and
   what you would build next.
