# Monitoring workflow

## 1. Set up

- Decide the mode, the clusters and the date window. Write the window as two dates.
- For a novelty check, take the idea card and turn it into public search terms: the construct, the outcome, the setting or shock, and the data. Leave out anything that identifies the owner's unpublished design.
- Load `../../monitor/seen.md`.

## 2. Search

Work from the most authoritative source outward. See `sources.md` for each.

1. Target journals: latest issue, early-view or forthcoming lists.
2. Working papers: SSRN, NBER, university series.
3. Citation indexes: papers citing the tracked exemplars.
4. Conference programs.
5. General web search for the cluster keywords, restricted to the window.

Search each cluster with at least three phrasings: the construct name used in accounting, the name used in the neighbouring field (labor economics, finance, innovation), and the setting or shock. Many overlaps hide behind a different vocabulary.

Deduplicate by DOI, SSRN number or normalized title. A working paper and its published version are one paper with two states; record both dates.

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

Map to signals: 0–1 `RELAX`; 2–3 `RESEARCH`; 4–5 `FOLLOW-UP`.

For accounting ideas, the setting or shock is often the scarce resource. A paper that uses the same shock for a different outcome is a 3, and matters: it shows the shock is known and that referees will ask how the two papers differ.

Keep three things apart:

- **Threat:** overlaps the owner's idea.
- **Input:** a new shock, data set, measure or theory that the owner could use. This can be valuable with an overlap score of 0.
- **Calibration:** a new TAR, JAR or JAE paper in the cluster that shows current standards. Suggest it for an exemplar card.

## 5. Read before asserting

An abstract establishes what a paper claims to do. It does not establish the design. Before reporting a 4 or 5, read the introduction and design section. If the publisher or SSRN blocks retrieval, report the score as provisional, name the unchecked detail, and ask the owner to download the PDF.

## 6. Report and record

- Use the report template, or a short update with: date window, sources covered, new or changed findings, and consequence for the owner's ideas.
- State coverage limits once, plainly.
- Append every reported paper to `../../monitor/seen.md` with its identifier, status, date first seen and signal.
- Do not claim an idea is novel because the scan found nothing. An empty scan covers its window and sources only; it leaves the coverage label of any idea card where it was, and says nothing about older literature that was never examined.
- When a scan finds a paper graded `RESEARCH` or `FOLLOW-UP` against a watched idea, name it as an unresolved overlap (`../../acct-common/references/evidence-and-privacy.md`) until it is read, and say that the idea's closest-work comparison needs refreshing before its earlier label is relied on.

## 7. Trend scouting

When asked what is new or where a field is going, report separately:

- observed: counts and examples of what appeared in the window;
- inferred: what that suggests is growing or crowded;
- inputs: new shocks, rules, data sets and measures seen;
- gaps: questions that review articles or "future research" sections name as open.

Label inferred items as inference.
