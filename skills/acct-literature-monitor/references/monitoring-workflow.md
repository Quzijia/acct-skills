# Monitoring workflow

## 1. Set up

- Decide the mode, the clusters and the date window. Write the window as two dates.
- For a novelty check, take the idea card and turn it into public search terms: the construct, the outcome, the setting or shock, and the data. Leave out anything that identifies the owner's unpublished design.
- A novelty check here covers the stated window only. Say so in the first lines of the result: "window {from} to {to}; a precedent older than this needs `acct-literature-searcher`". If the request is whether the idea has been done at all (撞车没有, 查重, "has this been done"), hand it to the searcher instead of narrowing it to a window.
- Load `../../monitor/seen.md`. If no folder can be read or written, or the researcher said not to save, use the portable record pasted from an earlier session (section 6) when there is one, and otherwise say that no earlier scan is available.

## 2. Search

Work from the most authoritative source outward. See `sources.md` for each.

1. Target journals: latest issue, early-view or forthcoming lists.
2. Working papers: SSRN, NBER, university series.
3. Citation indexes: papers citing the tracked exemplars.
4. Conference programs.
5. General web search for the cluster keywords, restricted to the window.

Search each cluster with at least three phrasings: the construct name used in accounting, the name used in the neighbouring field (labor economics, finance, innovation), and the setting or shock. Many overlaps hide behind a different vocabulary.

Deduplicate by identifier set, not by one key. Keep for every work all the identifiers found: journal DOI, SSRN DOI, arXiv id, OpenAlex id. Two records are the same work when their identifier sets intersect and the authors agree; a normalized-title match with no shared identifier is a candidate to check (authors, year, a version link), not a merge. With a shell, `python ../../acct-literature-searcher/scripts/open_version.py --doi {DOI}` prints the full set on its `ids:` line, with the same `work_id` whichever version the lookup starts from, and `same_work(ids_a, ids_b)` in `../../acct-literature-searcher/scripts/open_version_core.py` is the intersection test. A working paper and its published version are one paper with two states; record both dates.

## 3. Screen

Keep a paper if it shares any of these with a tracked idea or cluster: the question, the mechanism, the setting or shock, the data, the measure, or the outcome. Err toward inclusion and state uncertainty.

Record for each kept paper: title, authors, outlet and status (published, early view, forthcoming, working paper), date, link, and what was read (abstract only, introduction, full text).

## 4. Grade overlap

Compare on six axes:

1. research question
2. tension and mechanism
3. setting or shock
4. identification design
5. data and measures
6. outcome variable

Score as a diagnostic only:

```text
0  no relation
1  same broad area
2  same question or same setting
3  same question and a related mechanism or setting
4  same question, similar setting and design
5  same question, setting, design and outcome
```

Map to signals: 0–1 `RELAX`; 2–3 `RESEARCH`; 4–5 `FOLLOW-UP`. This is the alert level: how much attention the item deserves.

For accounting ideas, the setting or shock is often the scarce resource. A paper that uses the same shock for a different outcome is a 3, and matters: it shows the shock is known and that referees will ask how the two papers differ. It is a design lead, not a paper that answers the idea's question.

For every `RESEARCH` and `FOLLOW-UP` item, record a second thing, separately:

```text
Alert level: RESEARCH / FOLLOW-UP (score, axes that coincide)
Could answer the same question: yes / no / unknown, with the reason
Read: title only / abstract only / read (version, sections)
```

Judge the second line from the paper's own question and outcome against the idea's. Do not derive it from the alert level: a `FOLLOW-UP` can be `no` (same shock, design and data, another outcome), and a `RESEARCH` can be `yes` (same question in another setting). Use `unknown` when the title or abstract does not say what the outcome or question is.

| Could answer the same question | Read in the relevant part? | What it is | Where it goes |
|---|---|---|---|
| yes or unknown | no | Unresolved overlap: it could remove the idea's increment | To `acct-idea-reviewer` as unresolved overlap, named with all its identifiers and the part to read |
| yes | yes, and it duplicates the idea | K7 finding | Reported as a finding, with the section and table; not left as "unresolved" |
| yes | yes, and a difference survives | Closest work | Reported with the surviving difference |
| no (same shock, data or setting; another question or outcome) | either | Design lead | To `acct-idea-optimizer` as an input; by itself it never triggers `needs-literature-search` and never blocks the idea |

Keep three things apart:

- **Threat:** overlaps the owner's idea.
- **Input:** a new shock, data set, measure or theory that the owner could use. This can be valuable with an overlap score of 0.
- **Calibration:** a new TAR, JAR or JAE paper in the cluster that shows current standards. Suggest it for an exemplar card.

## 5. Read before asserting

An abstract establishes what a paper claims to do. It does not establish the design. Before reporting a 4 or 5, read the introduction and design section. If the publisher or SSRN blocks retrieval, report the score as provisional, name the unchecked detail, and ask the owner to download the PDF.

## 6. Report and record

- Use the report template, or a short update with: date window, sources covered, new or changed findings, and consequence for the owner's ideas.
- State coverage limits once, plainly.
- Append every reported paper to `../../monitor/seen.md` with all its identifiers, status, date first seen, signal and the "could answer the same question" entry. Before adding a row, compare the new identifier set with every row: an intersection, with matching authors, is the same work, so update that row (add the new identifier, the new status and its date) and report the item as a changed paper, not a new one. A title match alone is flagged "possible duplicate of row N" for the researcher. If a ledger was started from an older template with one identifier column, put the whole set in that column, separated by semicolons.
- No persistent folder (a read-only plugin, a web chat, or "do not save"): give the result for this session and end with the portable record from `report-template.md`: scan date, window, sources, and every item with all its identifiers. Tell the researcher to paste it back at the next scan. Never say the scan will be remembered, and never describe the watch as running.
- Do not claim an idea is novel because the scan found nothing. An empty scan covers its window and sources only; it leaves the coverage label of any idea card where it was, and says nothing about older literature that was never examined.
- When a scan finds a paper against a watched idea that could answer the same question (`yes` or `unknown`) and has not been read in the relevant part, name it as an unresolved overlap (`../../acct-common/references/evidence-and-privacy.md`) until it is read, and say that the idea's closest-work comparison needs refreshing before its earlier label is relied on. A paper marked `no` is listed as a design lead with the difference stated (for example, same reform, investor reaction instead of audit fees); it does not make the idea's contribution undecided. A paper read and found to duplicate the idea is a K7 finding for the reviewer.

## 7. Trend scouting

When asked what is new or where a field is going, report separately:

- observed: counts and examples of what appeared in the window;
- inferred: what that suggests is growing or crowded;
- inputs: new shocks, rules, data sets and measures seen;
- gaps: questions that review articles or "future research" sections name as open.

Label inferred items as inference.
