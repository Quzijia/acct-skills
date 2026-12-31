# Field Profile Format

The file `skills/profile/field-profile.md` in the `skills/` folder. Every skill
loads it after the default scope. Keep it under about 200 lines.

## Thresholds

Count unique eligible cards: one per paper after merging its versions,
and only papers with a file (abstract-only leads are excluded). For
example, four eligible papers plus five abstracts give cards only; ten
eligible papers with four read in full give a provisional profile; ten
with five read in full allow a full profile once the owner confirms it.

| Unique eligible cards | What is written |
|---|---|
| Fewer than 5 | Cards only. No profile. |
| 5 to 9 | A profile marked **provisional**, with Scope, Search clusters and the watchlist only. |
| 10 or more, at least 5 read in full | A full profile. |
| 10 or more, fewer than 5 read in full | A provisional profile, as for 5 to 9. Draft the other sections and hold them until 5 are read in full. |

"Read in full" means the card's reading coverage shows the introduction,
the design and the results sections were read in the paper itself. A card
with no coverage line, or one made from a summarising tool, counts as
partial. Reading depth words: full text / partial / abstract only.

State the count and the reading depth at the top of the profile, and mark
each statement that rests on fewer than three papers "(thin: n papers)".

## Sections

```markdown
# Field profile

Status: provisional / full. Built {date} from {n} papers ({m} read in full).

## Scope
### Area
### Method
### Data            (what the user can reach; what is hard to obtain)
### Markets
### Out of scope
### Target journals (ISSN verified through Crossref, or "not verified", for any journal beyond TAR, JAR and JAE)
### Journals to search (outlets where the closest work appears but which are not targets)
### Working assumptions
### Cluster priority (proposed from card counts and data fit; the owner confirms or reorders it)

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
or JAE. Listed for the owner's information: the reviewer's rubric anchors
do not change)
```

`skills/profile/watchlist.local.md` holds the monitor's public watch terms,
tracked papers, authors and series, and "Ideas under watch" in public terms,
under the same headings as
`../../acct-literature-monitor/references/watchlist.md`. It replaces the
default list; tracked papers are the profile's cards unless the owner also
wants the exemplar cards kept. It is shown to the
owner with the profile before anything is written.

Rules for inference:

- **Out of scope is never inferred.** A topic missing from the supplied
  papers is not an exclusion. List what is not represented and let the
  owner decide; an exclusion triggers kill test K11.
- **Idea sources** use the S1 to S8 names in
  `../../acct-idea-optimizer/references/idea-sources.md`; translate card
  numbers with its table, and count a qualified label ("close to", "in the
  sense of") as that source.
- **Extra referee questions** are grouped by the four lenses in
  `../../acct-idea-reviewer/references/referee-panel.md`.
- **Examples and identification additions** go under "Idea sources" and
  "Usual identification designs".
- **The user's own drafts:** if a supplied paper is unpublished, ask once
  whether it is the user's own. Own drafts are never anchors and never
  searched for.
- Above about 20 cards, cite papers by first author and year to stay within
  the length limit.

`skills/profile/profile-log.md` holds one row per run: date, papers used, reading
depth, what was added.

## How each skill uses the profile

| Skill | Reads | Effect |
|---|---|---|
| `acct-idea-optimizer` | Scope, cluster priority, idea sources, designs, data | Which clusters it scans first; examples and designs it draws on; data labels |
| `acct-idea-reviewer` | Scope (exclusions for K11, data availability), extra referee questions, journals | Extra questions under the lenses; which data count as available. Scores, weights, bands and kill tests do not change |
| `acct-literature-searcher` | Search clusters, journals | Query clusters and the journals searched first |
| `acct-literature-monitor` | `watchlist.local.md`, journals | Terms, tracked papers and journals scanned |

## Showing the change before writing

List, per skill, one line on what will differ from the defaults, for
example: "optimizer: starts from audit-quality and auditor-client clusters
instead of the exemplar clusters". The owner approves or edits, then the
files are written.
