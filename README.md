# ACCT Skills

**English** · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)

Seven skills for finding and judging accounting research ideas aimed at The
Accounting Review, Journal of Accounting Research and Journal of Accounting
and Economics. They are plain Markdown, so they work with Claude, GPT, Gemini
or any agent that can read files. Ask in English, 简体中文 or 繁體中文; the
answer comes back in the same language.

## Quick start

```text
git clone https://github.com/Quzijia/acct-skills
cd acct-skills
python tools/acct_skills.py install --agent claude     # or codex, gemini, --target <skills folder>
```

No git? Download `acct-skills-<version>.zip` from the repository's Releases
page when one is published, unzip it, and run the same install line with
`--mode copy`. Then open a new session and ask, for example, "is this idea
worth doing?" or 这个选题值得做吗. A casual question gets a short answer: the
action first, then the verdict and the next check.

## What you can ask

| You say | Skill | You get |
|---|---|---|
| "I have no idea, help me find a topic" · 帮我找研究想法 · 幫我找研究想法 | `acct-idea-optimizer` | Idea cards: question, tension, mechanism, setting, design, data, two idea sources |
| "Is this idea good enough for TAR?" · 这个选题能发TAR吗 · 這個選題能發TAR嗎 | `acct-idea-reviewer` | Kill tests, a six-part score, a verdict and the smallest repair |
| "Has this been done?" · 有没有人做过 · 有沒有人做過 | `acct-literature-searcher` | The closest papers, what each shows, what remains new |
| "What is new in my area this month?" · 最新研究 · 選題撞車檢查 | `acct-literature-monitor` | A dated report of new papers with overlap signals |
| "Make a card for this paper" · 把这篇论文做成卡片 · 把這篇論文做成卡片 | `acct-paper-to-card` | One exemplar card for a paper you supply |
| "Fit the skills to my field" · 按我的领域调整 · 按我的領域調整 | `acct-field-adapter` | A private field profile built from your papers |

`acct-common` holds the shared rules and the default scope; the others
load it themselves.

Examples for the monitor:

- "What is new in cost behavior research in the last 30 days?"
- "Check whether anyone has recently done this idea: <public terms>."
- "Which new papers cite Banker, Byzalov and Chen 2013?"

Scans run only when asked; nothing is scheduled.

## Install (one command)

Needs Git and Python 3.8 or later. From the repository folder:

```text
python tools/acct_skills.py install --agent claude
```

| Agent | Command |
|---|---|
| Claude Code | `python tools/acct_skills.py install --agent claude` |
| Codex (GPT) | `python tools/acct_skills.py install --agent codex` (links into `~/.agents/skills`, the folder Codex's documentation names) |
| Gemini CLI | `python tools/acct_skills.py install --agent gemini` (links into `~/.gemini/skills`) |
| Any agent with a skills folder | `python tools/acct_skills.py install --target <that folder>` |
| Agents without skill folders | No install: open the repository folder; the agent reads `AGENTS.md` |
| Web chat apps | `python tools/build_bundle.py`, then upload a file from `dist/` |

### Install without cloning: plugins and extensions

| Agent | Command | What you get |
|---|---|---|
| Claude Code plugin | `/plugin marketplace add Quzijia/acct-skills`, then `/plugin install acct-skills@acct-skills` | All seven skills, invoked as `/acct-skills:acct-idea-reviewer` and so on |
| Codex plugin | `codex plugin marketplace add Quzijia/acct-skills`, then install "Accounting Research Skills" from the Plugins directory | The seven skills from `skills/`, listed with a prefix: call one explicitly as `$acct-skills:acct-idea-reviewer` (in a test with Codex CLI 0.180.0 the short name `$acct-idea-reviewer` did not attach the skill); plain requests still pick the skill by its description |
| Gemini CLI extension | `gemini extensions install https://github.com/Quzijia/acct-skills` | The seven skills from `skills/`, with `GEMINI.md` loaded as context |

To install the plugin from your own clone, stage a clean copy first, so
the plugin cache never receives your private files (profile, monitor
memory, inbox, work):

```text
python tools/stage_plugin.py
claude plugin marketplace add ./dist/plugin-stage
claude plugin install acct-skills@acct-skills
codex plugin marketplace add ./dist/plugin-stage
codex plugin add acct-skills@acct-skills
```

Never add the working copy itself as a marketplace. If a marketplace named
`acct-skills` is already registered (from GitHub, say), remove it first.

`npx skills add` and similar generic installers are not supported: they
copy only the seven skill folders and leave out `exemplars/`, `monitor/`
and `profile/`. `python tools/acct_skills.py doctor --target <folder>`
reports that state and prints the install line that repairs it.

A plugin or extension is a read-only copy that is replaced on every update,
so anything written beside the skills is lost: the field profile, the
monitor's memory and saved work. Use it to try the skills. For regular use,
clone the repository and run the installer above, which links the skills to
your working copy and keeps those folders.

Everything installable lives under `skills/`: the seven skills and the
three folders they read. The installer links all ten
into the agent's skills folder, so the repository stays the single source.
Add `--mode copy` if links are not possible. Start a new session afterwards.

Tested: link and copy installs into Claude Code on Windows; the Claude Code
plugin manifest with `claude plugin validate`; Codex on Windows (CLI
0.180.0) and Linux, where it discovered and loaded all seven skills from
both the linked install and the local plugin; and review runs with Claude
models and with GPT through Codex. The Gemini folder location and extension
file follow Gemini's documentation and have not been run end to end.

## Update

```text
python tools/acct_skills.py update            # pull the latest version now
python tools/acct_skills.py schedule --enable # update every Sunday 09:00
python tools/acct_skills.py schedule --disable
python tools/acct_skills.py status
```

`update` runs `git pull --ff-only` and refreshes copied installs; linked
installs need nothing more. Nothing updates automatically until you run
`schedule --enable` (a Windows scheduled task; on macOS and Linux the
command prints a cron line to add).

Updates keep your inbox files, own cards, profile, monitor memory and PDFs.
If you edited a package file, `update` stops and names it; `install --force`
takes the released file without touching your data. **Coming from 0.6.2 or
earlier:** run `git pull --ff-only`, then `python tools/acct_skills.py update
--no-pull`, then `status`; any `profile/`, `monitor/` or inbox files left at
the repository root are copied into `skills/`, and you delete the old
folders once checked.

## Fit the skills to your field

The published scope (`skills/acct-common/references/research-scope.md`) is neutral:
any accounting area, public data, TAR, JAR and JAE. Three ways to fit the
skills to your field, lightest first:

- **This session only:** say it in the request, for example "This time I
  work on A-share auditing, archival, public announcements only; do not
  assume CSMAR, CNRDS or WRDS; do not save a profile." Nothing is written.
- **Quick profile, no papers:** ask for a "quick profile" (快速画像). Three
  questions: area and method, databases you can reach, target journals and
  markets. Starter profiles exist for auditing, tax, managerial, financial
  reporting and experimental work. Naming the databases you can reach also
  lifts the reviewer's cap of 3 on data.
- **Profile from papers:** give `acct-field-adapter` papers from your area (PDFs in
`skills/exemplars/inbox/`, or uploaded in a chat). It writes a card per paper and a
field profile into `skills/profile/`, which is git-ignored and never published.
Every skill loads the profile after the default scope.

- Fewer than 5 papers give cards only; 5 to 9 a provisional profile; 10 or
  more (5 read in full) a full profile.
- The profile changes scope, examples, clusters, journals and watch terms.
  It never changes the evidence rules, kill tests, rubric, weights or bands.
- `python tools/acct_skills.py profile status` shows it; `profile reset`
  removes it and restores the defaults.
- Your own paper cards live in `skills/profile/cards/` with their own index
  and survive updates; the built-in exemplar cards are read-only.
  `python tools/acct_skills.py cards --query TEXT` lists both;
  `cards --export DIR` copies yours out.

## Paper access and optional connectors

Publisher sites refuse automated requests, so the searcher and monitor work
at the access level the session really has
(`skills/acct-common/references/paper-access.md`):

| Level | The session has | What to expect |
|---|---|---|
| A | The conversation only | Work from what you paste or upload |
| B | Web search and uploads (chat apps) | Discovery by search; full text from article pages the chat can open, or PDFs you upload |
| C | Shell and network (command-line agents) | Index lookups, journal feeds, open copies read as files |
| D | C plus connectors you enabled | Pages that need your own browser; data checks |

Three connectors are documented in `docs/mcp-setup.md`: a browser you
drive yourself, a research-data connector for WRDS feasibility checks, and
a reader for known public pages. All are opt-in: installing or updating the
skills never sets one up, and no key is committed. You either run the
commands yourself, or let Claude Code or Codex run them after you approve
the exact change it describes (tool, version, commands, paths, hosts,
removal). `python tools/acct_skills.py connectors` only prints their state.

## Use in a web chat

```text
python tools/build_bundle.py
```

writes `dist/` (git-ignored): one Markdown file per skill, one
`acct-all-skills.md`, and a zip per skill for apps that accept a skill
folder. Upload a bundle and state your request. The chat reads full text
from article pages its own tools can open, or from PDFs you upload for the
few papers that matter. Expect level A or B there. Each bundle carries every
file its skill refers to; anything outside the skills is marked "(not
included)" and private folders "(private, not included)".

## Layout

```text
skills/acct-common/                shared rules, research scope, journal lenses
skills/acct-idea-optimizer/        idea generation and development
skills/acct-idea-reviewer/         idea assessment
skills/acct-literature-searcher/   closest-work search (one-off)
skills/acct-literature-monitor/    recurring watch of new work
skills/acct-paper-to-card/         one supplied paper into an exemplar card
skills/acct-field-adapter/         private field profile from your papers
skills/exemplars/                  21 paper cards, a synthesis, reading shortlists
skills/monitor/                    the monitor's memory and reports (local, not published)
skills/profile/                    your field profile and watchlist (local, not published)
evaluation/                 test cases and reviewer results
docs/mcp-setup.md           optional connectors: setup, checks, removal
tools/acct_skills.py        install, update, status, schedule, connectors, profile
tools/build_bundle.py       bundles for web chat apps (writes dist/)
tools/stage_plugin.py       clean plugin copy from tracked files (writes dist/plugin-stage)
tools/build_release.py      release zip from tracked files (writes dist/acct-skills-<version>.zip)
tools/check_repo.py         checks run before publishing (--archive-only for an extracted copy)
tests/                      offline tests: python -m unittest discover -s tests
skills/acct-literature-searcher/scripts/open_version.py   find SSRN and other open versions of a paper
AGENTS.md                   how any model uses the skills
work/                       saved idea cards and reviews (never committed)
```

## Known limits

- **Small calibration base.** The reviewer's top anchors rest on seven
  published papers, four from one journal, all archival; there is no tax,
  experimental or analytical anchor. Human labels come from one researcher.
- **JAE's scope comes from the publisher's catalogue page.** Its guide for
  authors is summarised from a paraphrase the owner supplied, not read directly.
- **Evaluation is limited.** Weak test cases are synthetic and shorter
  than the published ones, and strong cases are also the rubric's anchors,
  so clean separation is weak evidence of judgment on its own. See
  `evaluation/results.md`.
- **Publisher sites block automated access.** Searches use
  Crossref and OpenAlex, then match each close paper to an open version
  (SSRN record, NBER, repositories, author pages). Papers with no
  open version are read as abstracts only and listed for you to open. Monitor scans read abstracts only unless a PDF is supplied.
- **Scans run on request.** The monitor is not scheduled.
- **Lightly tested parts.** The field adapter has been run on one other
  area (auditing); the web-chat bundles have been built and checked but not
  used in a chat app; the connector commands have not been run live.
- **Instructions in English, answers in your language.** The skill files
  are written in English, and each skill's description includes Simplified
  and Traditional Chinese trigger phrases. Ask in English, 简体中文 or
  繁體中文 and the answer comes back in that language.
- **Verdicts are advice on whether to invest more work**, never a prediction
  of acceptance.

## Acknowledgements

Thanks to [CCFA-Skills](https://github.com/mikubaka88/CCFA-Skills) by
mikubaka88 and its contributors. We used that skill family, built for
computer-science conference papers, as the reference for building this one
for accounting research: the thin-entry, deep-reference structure, the
separation of judging from developing, the evidence rules and the anchored
review format all come from its design. The accounting content is new.

Thanks to [evewyyy](https://github.com/evewyyy) for checking the skills by
hand and for the feedback that shaped them.

We used OpenAI’s GPT in [Codex](https://github.com/codex) to verify that all seven skills installed
and loaded on Windows and to identify two issues in the repository checks.

## License

MIT. CCFA-Skills is MIT licensed, and its copyright notice is kept in
[LICENSE](LICENSE); see also [NOTICE.md](NOTICE.md).
