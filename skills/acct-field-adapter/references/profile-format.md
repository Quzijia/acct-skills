# Field Profile Format

The file `skills/profile/field-profile.md` in the `skills/` folder. Every skill
loads it after the default scope. Keep it under about 200 lines.

## Statuses

A profile carries one status on its first line after the title. Say what
each status changes at the start of any run, before reading papers.

| Status | Built from | Sections written | What changes in the skills |
|---|---|---|---|
| `quick` | Three answers, optionally a starter profile. No papers. | Scope (area, method, data access, markets, target journals, stated clusters) and the watchlist | Optimizer: which clusters it scans and how it labels data. Reviewer: which databases count as available (see "Data access" below); journals. Searcher: journals searched first. Monitor: watch terms and journals |
| `provisional` | 5 to 9 eligible cards, or 10 or more with fewer than 5 read in full | Scope, Search clusters and the watchlist | As above, with cluster priority proposed from the cards, the searcher's query clusters, and the profile's cards as the optimizer's examples |
| `full` | 10 or more eligible cards, at least 5 read in full, confirmed by the researcher | All sections | As above, plus idea-source emphasis, usual designs and their weaknesses, standard measures, and extra referee questions |

No status changes evidence and privacy rules, kill tests, rubric
dimensions, weights, bands or verdict labels.

## Thresholds

The thresholds govern the paper-based statuses. A quick profile does not
lower them, and papers are counted the same way whether or not a quick
profile exists.

Count unique eligible cards: one per paper after merging its versions,
and only papers with a file (abstract-only leads are excluded). For
example, four eligible papers plus five abstracts give cards only; ten
eligible papers with four read in full give a provisional profile; ten
with five read in full allow a full profile once the researcher confirms
it. Four papers with a file, a second version of one of them and one
abstract are six items and four eligible cards: cards only.

| Unique eligible cards | What is written |
|---|---|
| Fewer than 5 | Cards only. No paper-based profile; an existing quick profile stays `quick`. |
| 5 to 9 | A profile marked **provisional**, with Scope, Search clusters and the watchlist only. |
| 10 or more, at least 5 read in full | A full profile. |
| 10 or more, fewer than 5 read in full | A provisional profile, as for 5 to 9. Draft the other sections and hold them until 5 are read in full. |

"Read in full" means the card's reading coverage shows the introduction,
the design and the results sections were read in the paper itself. A card
with no coverage line, or one made from a summarising tool, counts as
partial. Reading depth words: full text / partial / abstract only.

State the count and the reading depth at the top of the profile, and mark
each statement that rests on fewer than three papers "(thin: n papers)".

## Quick profile

For a researcher with no papers at hand. Three questions, each skipped
when the request already answers it:

1. **Area and method.** For example "auditing, archival" or "managerial
   accounting, experiments".
2. **Databases you can reach.** Licensed databases by name (the database,
   not only the platform that hosts it), or "public sources only".
3. **Target journals and markets.**

Then, optionally, start from a starter in `starter-profiles.md`: its
clusters and watch terms are proposals for the researcher to edit, and
nothing in a starter says what the researcher can reach.

```markdown
# Field profile

Status: quick. Built {date} from three answers; no papers read.
Starter used: {name, or "none"}.

## Scope
### Area
### Method
### Data            (reachable: each licensed database by name; public sources. Not reachable or not stated: listed separately)
### Markets
### Out of scope    (only what the researcher named; otherwise "nothing named")
### Target journals (ISSN verified through Crossref, or "not verified", for any journal beyond TAR, JAR and JAE)
### Cluster priority (stated by the researcher or edited from a starter; not built from papers)
```

Rules for a quick profile:

- It holds what the researcher said, and nothing inferred. It has no
  "Idea sources", "Usual identification designs", "Standard data sets and
  measures", "Extra referee questions", "Search clusters" or "Calibration
  anchors" section; those come only from papers.
- Watch terms go to `skills/profile/watchlist.local.md`: public topic terms
  from the researcher's answers or the edited starter. No tracked papers
  or authors are added on the adapter's own initiative.
- Show the profile, the watch terms and the per-skill changes before
  writing, as for any profile.
- **Upgrading.** When papers are supplied later, the thresholds above
  decide whether the status becomes provisional or full. The stated data
  access, journals and exclusions are kept; where the cards point
  elsewhere (other clusters, other journals), show the difference and let
  the researcher decide.
- A quick run on an existing provisional or full profile updates the
  stated lines (data access, journals, markets) and leaves the status and
  the paper-based sections as they are.

## One-off scope

A scope stated in the request applies to that session only. Nothing is
written, and a saved profile is left untouched; where the two differ on
scope, data access, markets or journals, the statement governs for the
session. Copyable examples:

> This time I work on A-share auditing, archival, public announcements
> only; do not assume CSMAR, CNRDS or WRDS; do not save a profile.

> 这次我做 A 股审计，偏档案研究，只用公开公告，不假设我有 CSMAR、CNRDS 或 WRDS。无须保存画像。

> 這次我做 A 股審計，偏檔案研究，只用公開公告，不假設我有 CSMAR、CNRDS 或 WRDS。無須保存畫像。

- A database the statement says not to assume is treated as not reachable
  for the session, not as "availability unknown".
- Papers supplied with such a statement are still counted and carded in
  the conversation; no profile is created unless the researcher asks.
- Like a profile, the statement cannot change evidence and privacy rules,
  kill tests, rubric dimensions, weights, bands or verdict labels.
- **Web chat.** A researcher without a file system can ask for the profile
  as one small Markdown file (a quick profile is about thirty lines), keep
  it, and upload it with the skill bundle in the next session. Say plainly
  that nothing is remembered between sessions otherwise.

## Sections (provisional and full)

```markdown
# Field profile

Status: provisional / full. Built {date} from {n} papers ({m} read in full).

## Scope
### Area
### Method
### Data            (reachable: each licensed database by name; public sources. Hard to obtain: listed separately)
### Markets
### Out of scope
### Target journals (ISSN verified through Crossref, or "not verified", for any journal beyond TAR, JAR and JAE)
### Journals to search (outlets where the closest work appears but which are not targets)
### Working assumptions
### Cluster priority (proposed from card counts and data fit; the researcher confirms or reorders it)

## Idea sources this field uses most
(S1 to S8 by identifier and name, with the cards that show each)

## Usual identification designs and their known weaknesses

## Standard data sets and measures

## Extra referee questions
(questions for the editor, identification, theory and institutional lenses;
never new kill tests, scores or weights)

## Search clusters
(groups of closest work and the public terms that find them)

## Calibration anchors
(only cards whose paper is verified as published or forthcoming in TAR, JAR
or JAE. Listed for the researcher's information: the reviewer's rubric
anchors do not change)
```

## Data access

The "Data" line is the part of a profile that most often changes a
review. Write each licensed database the researcher can reach by name.

- **Effect on the reviewer.** A database named here as reachable counts as
  available, so an idea built on it is no longer held at 3 on data and
  measurement for want of confirmed access. The rule itself is the
  reviewer's ("Data availability" in
  `../../acct-idea-reviewer/references/rubric.md`); the profile only supplies
  the fact. Measurement quality is still judged as before.
- **Effect on the optimizer.** It labels such a source "licensed (name the
  database)" without "access not confirmed".
- A statement in the request has the same effect for that session.
- A database not named stays "availability unknown". Naming a platform
  without the database does not confirm the database.
- Record only what the researcher states. Never infer access from the
  data used in supplied papers.

## Watchlist and log

`skills/profile/watchlist.local.md` holds the monitor's public watch terms,
tracked papers, authors and series, and "Ideas under watch" in public terms,
under the same headings as
`../../acct-literature-monitor/references/watchlist.md`. It replaces the
default list; tracked papers are the profile's cards unless the researcher
also wants the exemplar cards kept. It is shown to the researcher with the
profile before anything is written.

`skills/profile/profile-log.md` holds one row per run: date, mode (quick or
papers), papers used, reading depth, what was added.

## Rules for inference

- **Out of scope is never inferred.** A topic missing from the supplied
  papers is not an exclusion. List what is not represented and let the
  researcher decide; an exclusion triggers kill test K11.
- **Idea sources** use the S1 to S8 names in
  `../../acct-idea-optimizer/references/idea-sources.md`; translate card
  numbers with its table, and count a qualified label ("close to", "in the
  sense of") as that source.
- **Extra referee questions** are grouped by the four lenses in
  `../../acct-idea-reviewer/references/referee-panel.md`.
- **Examples and identification additions** go under "Idea sources" and
  "Usual identification designs".
- **The researcher's own drafts:** if a supplied paper is unpublished, ask
  once whether it is the researcher's own. Own drafts are never anchors and
  never searched for.
- Above about 20 cards, cite papers by first author and year to stay within
  the length limit.

## How each skill uses the profile

| Skill | Reads | Effect |
|---|---|---|
| `acct-idea-optimizer` | Scope, cluster priority, idea sources, designs, data | Which clusters it scans first; examples and designs it draws on; data labels |
| `acct-idea-reviewer` | Scope (exclusions for K11, data access), extra referee questions, journals | Extra questions under the lenses; which data count as available. Scores, weights, bands and kill tests do not change |
| `acct-literature-searcher` | Search clusters, journals | Query clusters and the journals searched first |
| `acct-literature-monitor` | `watchlist.local.md`, journals | Terms, tracked papers and journals scanned |

A section the profile's status does not include is simply absent; the
skill then uses its default for that part.

## Showing the change before writing

List, per skill, one line on what will differ from the defaults, for
example: "optimizer: starts from audit-quality and auditor-client clusters
instead of asking for an area". The researcher approves or edits, then the
files are written.
