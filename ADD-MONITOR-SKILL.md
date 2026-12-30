# For Claude Code: add the literature monitor as a fifth skill

The owner has placed a folder `acct-literature-monitor/` in the repository
root. It is the accounting counterpart of `ccf-literature-monitor` in the
upstream project. Integrate it as follows.

1. Run `git status` and `git remote -v`; work on `acct-v0.1`; push only to `origin`.
2. Check that `acct-literature-monitor/SKILL.md` and its four reference files exist.
3. Make the paths it refers to real. If `acct-common` uses different file names
   for the owner profile or the evidence and privacy rules, fix the references
   in the monitor's `SKILL.md` to match. Do not leave a dangling reference.
4. Create `monitor/reports/` and an empty `monitor/seen.md` with a header row:
   identifier, title, outlet and status, date first seen, signal.
5. In `acct-idea-optimizer`, `acct-idea-reviewer` and `acct-literature-searcher`,
   add one line each describing when to hand off to or receive from the monitor.
   State the boundary: the searcher does one-off retrieval for a question; the
   monitor tracks change over time.
6. Add the monitor to the repository `README.md` with three example prompts:
   - "What is new in cost behavior research in the last 30 days?"
   - "Check whether anyone has recently done this idea: <public terms>."
   - "Which new papers cite Banker, Byzalov and Chen 2013?"
7. Ask the owner to confirm the clusters in `references/watchlist.md`, mark the
   focus clusters, and name any authors to track.
8. Verify the journal ISSNs in `references/sources.md` and find the current
   early-view and forthcoming pages for each target journal. Record the
   addresses and the date checked in that file.
9. Run one real scan: a 30-day `journal-watch` plus `working-paper-watch` for
   the focus cluster. Save the report in `monitor/reports/`, update
   `monitor/seen.md`, and show the report to the owner.
10. Tell the owner plainly that scans run on request. Do not describe the
    monitoring as automatic unless a scheduled job has actually been set up and
    tested.

Rules: do not invent papers or publication statuses; say what was read for
each paper; keep the owner's unpublished ideas out of search queries in
identifiable form; do not commit PDFs.
