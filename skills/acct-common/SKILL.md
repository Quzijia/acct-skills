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
| "Has this been done", "find closest papers", 有没有人做过 | `acct-literature-searcher` | Judge the idea |
| "What is new in my area", "has anyone done this recently", 最新研究, 选题撞车检查 | `acct-literature-monitor` | One-off deep retrieval (searcher) or judging (reviewer) |
| "Turn this paper into a card", 把这篇论文做成卡片 | `acct-paper-to-card` | Judge or search |
| "Fit the skills to my field", "here are papers from my area", 按我的领域调整 | `acct-field-adapter` | Edit skill files; change the rubric |

An idea stated with no request ("here is my idea: ...") goes to
`acct-idea-reviewer` in brief form, with an offer to develop it.

A request that asks for two things ("find me ideas and tell me which is best")
runs the owners in order: optimizer, then searcher, then reviewer. No extra
permission round is needed between them. In that chain the full searcher
runs on every card, and after each search the searcher adds a short "card
update" (coverage label and date, closest papers with reading depth,
unresolved overlap) that the reviewer reads with the card.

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
   labels. Apply both without asking. If a task needs something it does not state, make an assumption,
   state it in the output, and continue. Ask only when a choice would change
   what gets built.
2. Answer in the language and script of the request: English for English,
   简体中文 for Simplified Chinese, 繁體中文 for Traditional Chinese. Keep paper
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
| Real examples of how published ideas were built | `../exemplars/README.md` and `../exemplars/Exemplar-Synthesis.md` |

## Privacy of the repository

No skill file, report or commit records the researcher's name, institution,
position, email, co-authors or unpublished ideas. Write "the researcher" or
"the owner". Watchlists hold public topic terms only.

## Files

Answer in the conversation by default. Save a file only when the owner asks;
the exception is `acct-literature-monitor`, which, each time it runs a scan (not when it
only answers a question about an earlier scan), always saves its report and
updates `skills/monitor/seen.md` (both git-ignored).
Saved idea cards and reviews go to `work/` at the repository root, which is
git-ignored so unpublished ideas never reach the remote.
