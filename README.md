# ACCT Skills

**English** · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)

Five skills for finding and judging accounting research ideas aimed at The
Accounting Review, Journal of Accounting Research and Journal of Accounting
and Economics. They are plain Markdown, so they work with Claude, GPT, Gemini
or any agent that can read files. Ask in English, 简体中文 or 繁體中文; the
answer comes back in the same language.

## What you can ask

| You say | Skill | You get |
|---|---|---|
| "I have no idea, help me find a topic" · 帮我找研究想法 · 幫我找研究想法 | `acct-idea-optimizer` | Idea cards: question, tension, mechanism, setting, design, data, two idea sources |
| "Is this idea good enough for TAR?" · 这个选题能发TAR吗 · 這個選題能發TAR嗎 | `acct-idea-reviewer` | Kill tests, a six-part score, a verdict and the smallest repair |
| "Has this been done?" · 有没有人做过 · 有沒有人做過 | `acct-literature-searcher` | The closest papers, what each shows, what remains new |
| "What is new in my area this month?" · 最新研究 · 選題撞車檢查 | `acct-literature-monitor` | A dated report of new papers with overlap signals |

`acct-common` holds the shared rules and the research scope; the other four
load it themselves.

## Install (one command)

Needs Git and Python 3.8 or later. From the repository folder:

```text
python tools/acct_skills.py install --agent claude
```

| Agent | Command |
|---|---|
| Claude Code | `python tools/acct_skills.py install --agent claude` |
| Codex (GPT) | `python tools/acct_skills.py install --agent codex` |
| Any agent with a skills folder | `python tools/acct_skills.py install --target <that folder>` |
| Gemini CLI and agents without skill folders | No install: open the repository folder; the agent reads `GEMINI.md` / `AGENTS.md` |

The installer links the five skill folders plus `exemplars/` and `monitor/`
into the agent's skills folder, so the repository stays the single source.
Add `--mode copy` if links are not possible. Start a new session afterwards.

Tested: link and copy installs on Windows. The Claude and Codex folder
locations follow those tools' documented defaults; the Gemini route relies
on Gemini CLI reading `GEMINI.md` and has not been run end to end.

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

## Research scope

`acct-common/references/research-scope.md` fixes the area, method, data
(CSMAR and listed WRDS databases), markets (China and the United States),
exclusions, target journals and cluster priority. Edit that file to change
what the skills work on. It holds no personal details.

## Layout

```text
acct-common/                shared rules, research scope, journal lenses
acct-idea-optimizer/        idea generation and development
acct-idea-reviewer/         idea assessment
acct-literature-searcher/   closest-work search (one-off)
acct-literature-monitor/    recurring watch of new work
exemplars/                  21 paper cards, a synthesis, reading shortlists
monitor/                    the monitor's memory and dated reports
evaluation/                 test cases and reviewer results
tools/acct_skills.py        install, update, status, schedule
acct-literature-searcher/scripts/open_version.py   find SSRN and other open versions of a paper
AGENTS.md                   how any model uses the skills
work/                       saved idea cards and reviews (never committed)
```

## Known limits

- **Small calibration base.** The reviewer's top anchors rest on seven
  published papers, four from one journal.
- **JAE's scope comes from the publisher's catalogue page.** Its guide for
  authors is summarised from a paraphrase the owner supplied, not read directly.
- **Evaluation is limited.** Weak test cases are synthetic, strong cases
  are also the rubric's anchors, and the 0.3.0 rule revision was tested only on 15 regression cases written for it.
  See `evaluation/results.md`.
- **Publisher sites block automated access.** Searches use
  Crossref and OpenAlex, then match each close paper to an open version
  (SSRN record, NBER, repositories, author pages). Papers with no
  open version are read as abstracts only and listed for you to open. Monitor scans read abstracts only unless a PDF is supplied.
- **Scans run on request.** The monitor is not scheduled.
- **Skill files are in English.** Requests and answers work in three
  languages; the instructions the model reads are English only.
- **Tested with Claude only.** Other models should work because the skills
  are plain instructions, but results with them have not been compared.
- **Verdicts are advice on whether to invest more work**, never a prediction
  of acceptance.

## Acknowledgements

Thanks to [CCFA-Skills](https://github.com/mikubaka88/CCFA-Skills) by
mikubaka88 and its contributors. We used that skill family, built for
computer-science conference papers, as the reference for building this one
for accounting research: the thin-entry, deep-reference structure, the
separation of judging from developing, the evidence rules and the anchored
review format all come from its design. The accounting content is new.

## License

MIT. CCFA-Skills is MIT licensed, and its copyright notice is kept in
[LICENSE](LICENSE); see also [NOTICE.md](NOTICE.md).
