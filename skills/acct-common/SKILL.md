---
name: acct-common
description: "Shared rules for the accounting research skills: evidence discipline, privacy of unpublished ideas, review-output standards, journal lenses for TAR, JAR and JAE, the research scope, and which skill owns which deliverable. Load before acct-idea-optimizer, acct-idea-reviewer, acct-literature-searcher, acct-literature-monitor, acct-paper-to-card or acct-field-adapter. Also use for 'how do the accounting skills work together', 会计研究技能规则, 证据规范, 會計研究技能規則, 證據規範."
---

# Accounting Research: Shared Rules

Every accounting skill reads this file first. It is short on purpose: load a
reference only when the step in front of you needs it.

## Who owns what

| Request | Owner | Does not do |
|---|---|---|
| "Help me find a topic", "develop this idea", 帮我找研究想法 | `acct-idea-optimizer` | Score ideas |
| "Is this publishable", "review my idea", 这个选题能发TAR吗 | `acct-idea-reviewer` | Rewrite the idea |
| "Has this been done", "find closest papers", 有没有人做过, 撞车没有, 查重 | `acct-literature-searcher` | Judge the idea |
| "What changed since last time", "anything new in the last three months", 最新研究, 持续追踪 | `acct-literature-monitor` | One-off deep retrieval (searcher) or judging (reviewer) |
| "Turn this paper into a card", 把这篇论文做成卡片 | `acct-paper-to-card` | Judge or search |
| "Fit the skills to my field", "here are papers from my area", "set up my profile", 按我的领域调整 | `acct-field-adapter` | Edit skill files; change the rubric |

Whether a claim has been studied before is a one-off search with no date
window, even when the word is 撞车. The monitor answers what is new in a
stated window or since the last scan; older precedents are the searcher's.
A paper on the same shock with a different outcome is a design lead in
every skill, never a reason by itself to block an idea.

An idea stated with no request ("here is my idea: ...") goes to
`acct-idea-reviewer` in brief form, with an offer to develop it.

A request that asks for two things runs the owners in order with no extra
permission round: optimizer, then searcher, then reviewer. Match the depth
to the question:

- "Give me three directions and tell me which to try first" (明天先试哪个):
  one shared first-pass search, then an **order of work** by information
  value (the cheapest check that could stop an idea comes first), each with
  a stop condition. Say it is an order of work, not a ranking.
- "Which is the best idea", a formal comparison: the full searcher runs on
  every card under one evidence standard, the searcher adds a short "card
  update" (coverage label and date, closest papers with reading depth,
  unresolved overlap), and the reviewer ranks only comparable ideas;
  unresolved ones are listed apart.

## Answer the question that was asked

Lead with the action in one sentence the researcher can act on tomorrow
("pause data collection and read Table 5 first", "the comparison group is
missing"), then the label and the support. A narrow question gets a narrow
answer: asked for the most dangerous variable, give one variable and one
check. Full cards and full reports are for when they are asked for.

## Handing work back and forth

The optimizer and reviewer may pass an idea between them. Each round must
resolve a named concern or add new information (a paper read, a design
changed, a data source confirmed). If a round would only restate the same
concern, stop and name the observation that would settle it.

## Before any task

1. Read `references/research-scope.md`: area, method, data, markets,
   exclusions, cluster priority and working assumptions. Then check for
   `../profile/field-profile.md` (built by `acct-field-adapter`, never
   committed) and load it if present; it overlays the scope and never
   changes evidence rules, kill tests, rubric, weights, bands or verdict
   labels. Apply both without asking. A scope stated in the request ("this
   time: A-share auditing, archival, public announcements only, assume no
   licensed database, do not save a profile") governs that session and
   writes nothing. If a task needs something none of these state, make an
   assumption, state it in the output, and continue. Ask only when a choice
   would change what gets built.
2. Answer in the language and script of the request: English for English,
   简体中文 for Simplified Chinese, 繁體中文 for Traditional Chinese. In Chinese,
   say the action in Chinese first and put the English label after it in
   brackets. Keep paper
   titles, journal names, data set names and verdict labels (`develop`,
   `RESEARCH`, concern IDs) in English in every language. Chinese text must be
   saved as UTF-8.
3. Apply `references/evidence-and-privacy.md` to every claim about a paper,
   a data set, a rule or a journal, and before any web search.

## Rules loaded by need

| Need | Reference |
|---|---|
| Citing, searching, private ideas, coverage labels | `references/evidence-and-privacy.md` |
| Scores, concern IDs, confidence, re-review, quality gate | `references/review-output-standards.md` |
| What TAR, JAR and JAE want; method lenses; fallback outlets | `references/journal-lenses.md` |
| Area, method, data, markets, exclusions, cluster priority | `references/research-scope.md` |
| A local field profile exists (`../profile/field-profile.md`) | Load it after the scope; where they differ on scope, clusters, journals or examples, the profile governs |
| How to reach papers on this platform; optional connectors | `references/paper-access.md` |
| Real examples of how published ideas were built | `../exemplars/README.md` and `../exemplars/Exemplar-Synthesis.md` (built-in, read-only); your own cards in `../profile/cards/` |
| The shared folders are missing (`../exemplars/` not found) | The skills were installed by a tool that copies only skill folders. Say so once, work without exemplars, and point to the installer in the README |

## Privacy of the repository

No skill file, report or commit records the researcher's name, institution,
position, email, co-authors or unpublished ideas. Write "the researcher" or
"you". Watchlists hold public topic terms only.

## Files

Answer in the conversation by default. Save a file only when asked; the
exception is `acct-literature-monitor`, which saves its report and updates
`skills/monitor/seen.md` (both git-ignored) each time it runs a scan, unless
the folder is read-only or you said not to save; then it returns a portable
record and promises no memory.
Saved idea cards and reviews go to `work/` at the repository root, which is
git-ignored so unpublished ideas never reach the remote.
