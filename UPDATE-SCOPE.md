# For Claude Code: apply the research scope

The scope is now fixed in `owner-profile.md`. Apply it as follows. This file
overrides earlier instructions wherever they conflict.

## 1. Install the scope file

- Copy `owner-profile.md` to `acct-common/references/owner-profile.md`, replacing any earlier version.
- In `ACCT-Skills-Build-Brief.md`, replace the body of section 0 with one line: "See `acct-common/references/owner-profile.md`."

## 2. Stop asking for personal details

Earlier files told you to ask the owner about career stage, co-authors,
time horizon, working language, tracked authors and the status of each
existing topic. Do not ask any of these. Specifically:

- `ACCT-Skills-Next-Steps.md`, section 2 step 4: skip the questions. The scope file answers them.
- `ADD-MONITOR-SKILL.md`, step 7: do not ask the owner to confirm clusters or name authors. Use the cluster priority in the scope file and leave "Tracked authors" empty.
- If any other file contains "TO CONFIRM" items about the owner, delete those lines.

Where a skill needs something the scope file does not state, use the "Working
assumptions" section. If that does not cover it, state the assumption you made
in your output and continue. Ask the owner only when a choice would change
what gets built.

## 3. Keep personal information out of the repository

- Do not record the owner's name, institution, position, email, career stage, co-authors or unpublished ideas in any skill file, README, report or commit message.
- Refer to "the owner" or "the researcher".
- Under "Ideas under watch" in the monitor's watchlist, store public topic terms only.
- Search the repository for the owner's name and account name and report where they appear. Leave git remotes and git configuration as they are; remove such strings from documentation files, including the setup section of the build brief, replacing them with neutral placeholders such as `<owner>/<repo>`.
- Never put the owner's identity or unpublished design details into a web search query.

## 4. Update the files that depend on scope

- `acct-literature-monitor/references/watchlist.md`: reorder the clusters to the six in the scope file; remove the "suggested focus" label and the note that clusters are unconfirmed; add search terms for state-owned enterprise governance (supervision, performance evaluation, mixed-ownership reform, party-building reform) and for quantitative investment (return predictability, lead-lag, linked firms, text-based signals); add "banks" as an exclusion.
- `acct-idea-optimizer/references/idea-sources.md`: start the scan from clusters 1 to 3; for source 6 (institutional features), use both China and the United States, and include comparisons between them.
- `acct-idea-optimizer/references/idea-card.md`: in the data field, require one of "CSMAR", "WRDS (which database)", or "other, availability unknown".
- `acct-idea-reviewer/references/rubric.md`: on "Data and measurement", ideas that need only CSMAR or the listed WRDS databases can score 4 or 5; ideas that depend on a source of unknown availability are capped at 3 until availability is established.
- `acct-idea-reviewer/references/kill-tests.md`: add "the idea is about banks or needs a sample of banks" as out of scope.
- `acct-common/references/journal-lenses.md`: note that tax, auditing-only, experimental and analytical lenses are outside the current scope and need not be developed.
- `exemplars/`: add `Reading-Shortlist-Disclosure-Analysts-SOE.md` and `Reading-Shortlist-Labor-Cluster.md` if not present. Entries marked "to verify" stay marked until checked against the journal's own page.

## 5. Check and report

- Run `grep -ri "TO CONFIRM"` across the repository; nothing about the owner should remain.
- Confirm every `SKILL.md` that mentions the owner profile points to the new file.
- Commit as "Apply fixed research scope; remove personal-detail prompts".
- Report what changed, and list any place where you had to rely on a working assumption.
