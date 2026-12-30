# Next steps for Claude Code: use the 20 exemplar cards to build the skills

Read this file together with `ACCT-Skills-Build-Brief.md`. The build brief
defines the four skills. This file tells you how to use the exemplar material
that now exists, and what to change in the brief's instructions because of it.
Where the two files disagree, this file wins.

## 1. What has been added to the repository

The owner has unpacked a folder into the repository root:

```text
ACCT-Skills-Build-Brief.md
ACCT-Skills-Next-Steps.md        (this file)
exemplars/
  README.md                      index of the 20 cards
  Exemplar-Synthesis.md          patterns across the 20 papers
  cards/                         20 cards, one per paper
```

The cards and the synthesis were written by Claude in a chat session from the
owner's PDFs. Treat them as follows:

- Each card states its "reading coverage". Most are based on the paper's
  introduction, design and conclusion read in full, with detailed results taken
  from the authors' own summaries. Figures were not viewed.
- Sections titled "Reader's assessment" and "Reusable for accounting ideas"
  are opinion. The reuse ideas and the seeds in section 7 of the synthesis are
  unverified and no literature search was done. Never present them as novel.
- Do not rewrite the cards. If you find an error, add a dated note at the
  bottom of that card and tell the owner.

## 2. Before you start

1. Run `git status` and `git remote -v`. Work on branch `acct-v0.1`. Push only
   to `origin` (`Quzijia/acct-skills`), never to `upstream`.
2. Confirm that `exemplars/cards/` holds exactly 20 `.md` files and that
   `exemplars/Exemplar-Synthesis.md` exists. If not, stop and tell the owner.
3. Read `exemplars/Exemplar-Synthesis.md` in full, then all 20 cards.
4. Check section 0 (owner profile) of the build brief. If it is still blank,
   ask the owner once. The reading suggests, but the owner has not confirmed:
   - interests in five clusters: labor and adjustment costs, analysts and
     information acquisition, firm complexity, patents, and technology in
     reporting and auditing;
   - archival methods;
   - probable access to Chinese market data (CSMAR), since two exemplars use
     Chinese settings.
   Ask the owner to confirm or correct these and to name the one or two
   clusters the idea skill should focus on first.
5. Tell the owner which state the repository is in:
   - **State A:** the four `acct-*` skills do not exist yet. Follow the build
     brief from its section 2, applying the amendments in section 3 below as
     you write each file.
   - **State B:** the skills already exist. Apply section 3 below as edits.

## 3. Amendments to the build brief

### 3.1 `acct-idea-optimizer/references/idea-sources.md`

- Reorder the eight sources so that "new data or a new measure that makes
  something observable" comes first. It is the most common source in the
  exemplar set (12 of 20) and appears in three of the six top-three papers.
- Add a **two-source rule**: every developed idea must name two sources, one
  that supplies the question and one that supplies the means to answer it.
  State the evidence: all six calibration exemplars combined two sources, and
  the pure follow-up papers landed in lower-ranked outlets.
- Add the twelve design recipes from section 5 of the synthesis as prompts,
  each with a pointer to the card that illustrates it.
- For each of the eight sources, cite one or two exemplar cards by file name
  as illustrations, in place of invented hypothetical examples where a real
  one exists.
- Add a section "Owner's clusters" listing the five clusters and the cards in
  each, and instruct the optimizer to start its scan from the clusters the
  owner chose.

### 3.2 `acct-idea-optimizer/references/idea-card.md`

Add two fields to the card:

```text
Second idea source:
Pattern a rival explanation cannot produce:
```

### 3.3 `acct-idea-reviewer/references/rubric.md`

- Write the description of a score of 5 on "Contribution", "Tension and
  mechanism" and "Identification" from section 3 of the synthesis: an early,
  explicit counter-argument; a sign or pattern that simple rival stories
  cannot produce; one test per named alternative; a general question before
  the setting; an effect stated against a base rate; candid limits.
- Write the description of a 2 or 3 from section 4 of the synthesis.
- Add a note that identification is judged by current standards: the two
  older calibration papers rely on cross-sectional association, and the recent
  ones use shocks, tight fixed effects or reversals.
- Add a note that a descriptive paper can score highly only if it validates a
  doubted measure, is early on an important change, and shares its data.

### 3.4 `acct-idea-reviewer/references/kill-tests.md`

Add two tests, each with its repair:

- "An extension of paper X to setting Y with no second source of novelty."
  Repair: add a second idea source.
- "Association only, where an outside source of variation is now expected."
  Repair: find a shock, a reversal, or a pattern rivals cannot explain.

### 3.5 `acct-idea-reviewer/references/calibration.md` and `evaluation/`

- Use the six calibration exemplars as the strong cases in
  `evaluation/cases.md`: the cards for Banker, Byzalov and Plehn-Dujowich
  2014; Banker, Byzalov and Chen 2013; Dai and co-authors 2025; Blankespoor,
  deHaan and Li 2026; Du and Zhang 2026; Cao and co-authors 2026. For each,
  write the idea as it would have looked before the paper existed (question,
  tension, setting, design, data), without results.
- Add the Barinov, Park and Yıldızhan card and the Lee and co-authors card as
  "good but not top-three accounting" cases, to test whether the reviewer can
  separate tiers.
- The set has no weak ideas. Ask the owner for at least five, including their
  own rejected or abandoned ideas if they agree. Do not invent weak ideas and
  attribute them to anyone. If the owner has none, write clearly labelled
  synthetic weak cases, each failing one named kill test.
- Run the reviewer on all cases, record verdicts in `evaluation/results.md`,
  and adjust anchors and bands if strong and weak cases are not separated. Say
  what you changed and why.

### 3.6 `acct-common/references/journal-lenses.md`

Add a "Gaps in the exemplar set" note: no tax, experimental or purely
analytical papers; one auditing paper; the two management-accounting papers in
top-three journals are from 2013 and 2014. Lenses for those areas must come
from the journals' own pages and from further exemplars.

### 3.7 `exemplars/README.md`

Keep the index current if cards are added. New cards must use the same headings
as the existing ones and state their reading coverage.

## 4. Things to verify, not assume

Record the outcome of each check in `exemplars/README.md`.

- Whether "Is Artificial Intelligence Improving the Audit Process?" was
  published in Review of Accounting Studies, and its year and volume.
- Whether "What Gets Measured Gets Managed" has been published since the 2022
  working paper.
- The final publication details of the three forthcoming or early-view papers
  (Blankespoor and co-authors; Du and Zhang; Cao and co-authors).
- In the patent-office experiment card, the text and the technology-center
  table of the paper disagree on which center shows the large effect. Leave
  the card's warning in place.

## 5. First real use, after the skills pass their checks

1. Run the optimizer with the prompt "I have no idea yet; find me topics in
   my chosen cluster", using the owner profile.
2. It must return at least three idea cards, each with two named idea sources
   and its literature coverage marked.
3. Run the literature searcher on each card's closest-work table. Report
   overlap honestly; a forthcoming paper that answers the question is a
   finding.
4. Run the reviewer on the surviving cards.
5. The six seeds in section 7 of the synthesis may be used as inputs to step
   1. Each must pass through steps 3 and 4 before the owner is told it is
   worth pursuing.

## 6. Rules

- Do not invent papers, authors, findings, data sets or regulations.
- Do not copy text from papers or journal websites; summarize.
- Keep the owner's unpublished ideas out of web search queries in identifiable
  detail; search on public topic terms.
- Do not commit PDFs. `exemplars/inbox/` stays git-ignored.
- Commit in small steps: one commit for adding the exemplar folder, one per
  amended reference file or per skill, one for evaluation.

## 7. Done means

- All amendments in section 3 are applied and every file referenced by a
  `SKILL.md` exists.
- `evaluation/results.md` shows the reviewer separating strong from weak
  cases, or states plainly that it does not yet and why.
- The first-use run in section 5 has been completed once and its output shown
  to the owner.
- You have reported to the owner what was built, what was verified, what was
  not, and what remains open.
