# ACCT Skills

Five Claude skills for finding and judging accounting research ideas aimed at
The Accounting Review (TAR), Journal of Accounting Research (JAR) and Journal
of Accounting and Economics (JAE). Coming up with ideas is the main job; the
other skills support it.

| Skill | What it does | Say, for example |
|---|---|---|
| `acct-idea-optimizer` | Generates ideas from nothing or from a vague direction, and develops them into idea cards with tension, mechanism, setting, identification, data and two named idea sources. Repairs weak ideas. Does not score. | "I have no idea, help me find a topic", 帮我找研究想法 |
| `acct-idea-reviewer` | Judges an idea as a top-three editor and referees would: kill tests, four lenses, a six-dimension rubric, a verdict and the smallest repair. Does not rewrite. | "Is this idea publishable in TAR?", 这个选题能发TAR吗 |
| `acct-literature-searcher` | Finds the closest papers (journals, forthcoming lists, SSRN, conference programmes, forward citations) and reports what each already shows and what remains new. | "Has this been done?", 有没有人做过 |
| `acct-literature-monitor` | Tracks what is new over time: recent and forthcoming papers in the target journals, new working papers, papers citing the exemplars, conference programmes. Grades overlap with the owner's clusters and ideas (RELAX / RESEARCH / FOLLOW-UP) and remembers what it has already reported. | "What is new in cost behavior research in the last 30 days?", 最新研究 |
| `acct-common` | Shared rules: evidence, privacy of unpublished ideas, review standards, journal lenses, owner profile. Loaded by the other three. | (not called directly) |

The `exemplars/` folder holds 20 cards on papers the owner chose, plus a
synthesis of how their ideas were built. The optimizer uses them as patterns
and the reviewer uses the seven TAR/JAR/JAE papers among them as anchors.
`exemplars/Reading-Shortlist-Labor-Cluster.md` lists further leads (abstracts
only, not cards).

## Layout

```text
acct-common/                shared rules and references
acct-idea-optimizer/        idea generation and development
acct-idea-reviewer/         idea assessment
acct-literature-searcher/   closest-work search (one-off)
acct-literature-monitor/    recurring watch of new work
monitor/                    monitor's memory (seen.md) and dated reports
exemplars/                  20 paper cards and a synthesis (PDFs stay local in inbox/)
evaluation/                 test cases and reviewer results
work/                       saved idea cards and reviews (git-ignored, created on first save)
```

## Install

The skills refer to each other, to `exemplars/` and to `monitor/` by relative
paths, so install all five skill folders **and** `exemplars/` and `monitor/`
side by side.

**Option A: link the repository folders (Windows, no admin needed).** Edits
in the repository take effect immediately. In PowerShell:

```powershell
$repo = "D:\MyFiles\acc-skills"
$dest = "$HOME\.claude\skills"
New-Item -ItemType Directory -Force $dest | Out-Null
foreach ($d in "acct-common","acct-idea-optimizer","acct-idea-reviewer","acct-literature-searcher","acct-literature-monitor","exemplars","monitor") {
  cmd /c mklink /J "$dest\$d" "$repo\$d"
}
```

**Option B: copy.** Copy the same seven folders into `~/.claude/skills/`.
Re-copy after each update, and copy `monitor/` back before committing, since
the monitor writes there.

Then start a new Claude Code session. The skills trigger on the phrases in
their descriptions, or can be named directly ("use acct-idea-reviewer").

## Example prompts

1. "I have no idea yet. Using my owner profile, find me topics in the
   analysts cluster." (optimizer, then searcher, then reviewer if you ask)
2. "Here is my idea: ... Is it good enough for JAR? Give me the detailed
   review." (reviewer)
3. "Has anyone studied how state ownership of brokerages affects forecast
   accuracy during market rescues? Give me the closest-work table."
   (searcher)

For the monitor:

4. "What is new in cost behavior research in the last 30 days?"
5. "Check whether anyone has recently done this idea: <public terms>."
6. "Which new papers cite Banker, Byzalov and Chen 2013?"

Scans run only when asked. Nothing is scheduled; a monthly digest and a
novelty check before investing serious time in an idea are suggested
rhythms.

## Before first use

Fill in `acct-common/references/owner-profile.md`: area, method, data
access, home market, topics done, topics to avoid, output language, and the
one or two clusters to start from. Confirm the clusters, focus and authors to
track in `acct-literature-monitor/references/watchlist.md`. Until then the skills use suggested,
unconfirmed values inferred from the exemplar set.

## Known limits

- **Small calibration base.** The reviewer's top anchors rest on seven
  published papers, four from one journal (JAR). Tax, experimental, purely
  analytical and recent management-accounting work are missing from the
  exemplar set.
- **JAE's own pages were not read.** Its site refused automated access; the
  JAE lens says so. TAR's and JAR's pages were read on 2026-12-30.
- **Evaluation is limited.** See `evaluation/results.md`: weak cases are
  synthetic, the strong cases are also the rubric's anchors (partly
  circular), and the reviewer ran without a literature search.
- **No literature check yet on any generated idea.** Idea cards marked
  `unsearched` are uncertain, not novel.
- **Publisher sites block automated access.** The searcher falls back on
  Crossref, SSRN and OpenAlex, which give identity and dates; papers must be
  read before overlap is claimed.
- **Verdicts are advice on whether to invest more work**, never a prediction
  of acceptance.

## License

Adapted from an MIT-licensed project; see [NOTICE.md](NOTICE.md) and
[LICENSE](LICENSE).
