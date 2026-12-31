# Monitoring report template

Use for a full digest. For a short update, keep the header lines, the new or
changed findings and the consequence. Do not invent counts or scores to fill a
field; leave it out.

```markdown
## Literature monitoring report: [mode] – [cluster or idea]

- Date of scan: [YYYY-MM-DD]
- Window: [from] to [to] (nothing older was examined; whether an idea has been done in any year is a question for `acct-literature-searcher`)
- Sources covered: [journals / working-paper sites / citation index / conferences]
- Search terms: [public terms used] or, for cited-by watch, Tracked paper: [citation, DOI]
- Papers screened: [count]   Relevant: [count]
- Overall signal: RELAX / RESEARCH / FOLLOW-UP
- Coverage limits: [what could not be reached or read]
- Access level: [A / B / C / D], [tools actually used]
- Connectors used: [none / names]
- Not reachable this session: [sources]
- Papers read from: [open copy / owner's copy / library / abstract only], per paper
```

## Summary

One paragraph: what is new since the last scan and what it means for the
owner's ideas. Never state that an idea is novel on the basis of this scan.

## New and changed papers

| # | Title | Authors | Identifiers (all) | Outlet, tier and status | Date | Read | Overlap (0–5) | Type | Signal (alert level) | Could answer the same question |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | | | journal DOI; SSRN DOI; arXiv id; OpenAlex id | e.g. JAR, target journal, early view | | abstract / intro / full | | threat / input / calibration | | yes / no / unknown, with the reason |

The last two columns are filled independently; see section 4 of
`monitoring-workflow.md`. Outlet tiers are defined in
`../../acct-literature-searcher/references/closest-work-table.md`.

"Changed" means a tracked working paper that has been accepted, published or
substantially revised.

## Details for each relevant paper

- **Title and link:**
- **Identifiers:** every one found (journal DOI, SSRN DOI, arXiv id, OpenAlex id).
- **Outlet, status, date:**
- **What it does:** question, setting or shock, design, data, main result as stated.
- **Relation to the owner's work:** which idea or cluster, on which of the six axes.
- **Not checked:** what a full read could change.
- **Signal (alert level) and reason:**
- **Could answer the same question:** yes / no / unknown, and why. Then one of: unresolved overlap (not yet read) / K7 finding (read; duplicates) / closest work (read; a difference survives) / design lead.

## Inputs for idea generation

New shocks or rule changes, new data sets, new measures, and open questions
named by review articles in the window. One line each, with source.

## Trend notes

Observed patterns first, then inferences, labelled as such.

## Suggested exemplar cards

Papers in TAR, JAR or JAE worth a full card, with links for the owner to
download into `../../exemplars/inbox/`.

## For the other skills

- `acct-idea-reviewer`: [unresolved overlap: unread papers that could answer the same question; K7 findings: papers read that duplicate; with the window and coverage]
- `acct-idea-optimizer`: [inputs, design leads (same shock, another outcome) and differentiation options]
- `acct-literature-searcher`: [clusters needing deep retrieval, with the question; any idea whose precedents before the window were never searched]

## Portable record (when nothing can be saved)

In a read-only plugin, a web chat, or when the researcher says not to save,
end the answer with this block and ask the researcher to paste it back at
the next scan. Do not promise to remember it.

```text
ACCT monitor record
Scan date: YYYY-MM-DD
Window: YYYY-MM-DD to YYYY-MM-DD
Mode and cluster or idea (public terms):
Sources covered:
Sources not reached:
Items (one per line):
  ids: [journal DOI; SSRN DOI; arXiv id; OpenAlex id] | authors, short title | outlet, tier, status and its date | read depth | signal | could answer the same question: yes / no / unknown
```
