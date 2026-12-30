# Agent guide

This repository holds five skills for accounting research ideas. They are
plain Markdown and work with any capable model (Claude, GPT, Gemini or
others). This file is for agents that do not load `SKILL.md` folders
natively, and for anyone working inside this repository.

## How to use the skills without native skill support

1. Read `acct-common/SKILL.md` and `acct-common/references/research-scope.md`.
2. Pick the skill by the request:

   | Request | Read and follow |
   |---|---|
   | Find or develop research ideas | `acct-idea-optimizer/SKILL.md` |
   | Judge an idea | `acct-idea-reviewer/SKILL.md` |
   | One-off search for the closest papers | `acct-literature-searcher/SKILL.md` |
   | What is new over time; recurring novelty watch | `acct-literature-monitor/SKILL.md` |

3. Follow that file's workflow. Open a file under its `references/` only
   when a step points to it. Paths inside a skill are relative to that
   skill's folder.
4. Tools: the skills need file reading; the searcher and monitor also need
   web access. If a tool is missing, say what could not be done and mark the
   literature coverage accordingly. Never fill the gap from memory.

## Rules that hold for every model

- Never invent a paper, finding, data set, rule or referee opinion.
- Reply in the language and script of the request (English, 简体中文 or 繁體中文).
- Keep unpublished ideas out of web queries and out of committed files.
- Record no personal details about the researcher anywhere in the repository.
- A verdict is advice on whether to invest more work, never a prediction of
  acceptance.

## Working on the repository itself

- Each `SKILL.md` stays under 120 lines; knowledge lives in `references/`.
- Frontmatter holds only `name` and `description`.
- After changing the reviewer's rubric, kill tests or bands, rerun the
  blind evaluation described in `evaluation/results.md` and log the change in
  `acct-idea-reviewer/references/calibration.md`.
- Bump `VERSION` when skill behavior changes.
