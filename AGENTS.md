# Agent guide

This repository holds seven skills for accounting research ideas. They are
plain Markdown and work with any capable model (Claude, GPT, Gemini or
others). This file is for agents that do not load `SKILL.md` folders
natively, and for anyone working inside this repository.

## How to use the skills without native skill support

1. Read `skills/acct-common/SKILL.md` and `skills/acct-common/references/research-scope.md`.
2. Pick the skill by the request:

   | Request | Read and follow |
   |---|---|
   | Find or develop research ideas | `skills/acct-idea-optimizer/SKILL.md` |
   | Judge an idea | `skills/acct-idea-reviewer/SKILL.md` |
   | One-off search for the closest papers | `skills/acct-literature-searcher/SKILL.md` |
   | What is new over time; recurring novelty watch | `skills/acct-literature-monitor/SKILL.md` |
   | Turn one paper into an exemplar card | `skills/acct-paper-to-card/SKILL.md` |
   | Fit the skills to a field from supplied papers | `skills/acct-field-adapter/SKILL.md` |

3. Follow that file's workflow. Open a file under its `references/` only
   when a step points to it. Paths inside a skill are relative to that
   skill's folder.
4. Tools: follow the access levels in
   `skills/acct-common/references/paper-access.md` (A: conversation only; B: web
   search and uploads; C: shell and network; D: C plus connectors the owner
   enabled). Test the level; do not assume it. Never fill a gap from memory.
5. If `skills/profile/field-profile.md` exists, load it after the scope.

## Using the skills in a web chat

1. Build the bundles once: `python tools/build_bundle.py` (writes `dist/`).
2. Upload `dist/acct-all-skills.md`, or the one skill you need, to the chat.
3. State the request. Expect access level A or B: the skills search with the
   chat's own web tool and read full text from article pages it can open or
   from PDFs you upload. Reading depth is one of `read`, `abstract only`,
   `title only`; how the text was reached is stated separately.
4. Upload the PDFs of the few papers that decide the answer when the chat
   cannot open them.

## Rules that hold for every model

- Never invent a paper, finding, data set, rule or referee opinion.
- Reply in the language and script of the request (English, 简体中文 or 繁體中文).
- Keep unpublished ideas out of web queries and out of committed files.
- Record no personal details about the researcher anywhere in the repository.
- A verdict is advice on whether to invest more work, never a prediction of
  acceptance.

## Working on the repository itself

- Skills and the folders they read (`exemplars/`, `monitor/`, `profile/`)
  all live under `skills/` as siblings, so the relative paths between them
  hold wherever the folder is installed. Do not move one out.
- Each `SKILL.md` stays under 120 lines; knowledge lives in `references/`.
- Frontmatter holds only `name` and `description`.
- After changing the reviewer's rubric, kill tests or bands, rerun the
  blind evaluation described in `evaluation/results.md` and log the change in
  `skills/acct-idea-reviewer/references/calibration-log.md`.
- Bump `VERSION` when skill behavior changes, and set the same version in
  `.claude-plugin/plugin.json`, `plugin.json` and `gemini-extension.json`
  (`python tools/check_repo.py` fails if they differ).
- Run `python -m unittest discover -s tests` before committing a change to
  `tools/` or a skill's `scripts/`.
- A local plugin install is made from `python tools/stage_plugin.py`
  (tracked files only), never from the working copy.
