# Changelog

Built from the git history. Newest first. Versions are those in `VERSION`.

## 0.6.2 (2026-12-31)

- Fixes from a Codex code review: the reviewer workflow again sends an unexamined literature to a search when it could reverse a ranking, as the calibration rule says; the provisional-band example uses a score in the new `revise` range.
- Blind re-score of the 22 cases on the final rules: six of seven anchors `develop`, weak cases all `reformulate`. See `evaluation/results.md`.
- READMEs: in Codex, call a plugin skill by its prefixed name (`$acct-skills:acct-idea-reviewer`); the short name did not attach the skill in a test.

## 0.6.1 (2026-12-31)

- `tools/check_repo.py`: the email pattern ended in a stray control character and matched nothing; it now ends in a word boundary. The script now fails, with the git error, when `git ls-files` fails or lists no files, instead of reporting success on zero files. Found by an install test under Codex.

## 0.6.0 (2026-12-31)

- Reviewer calibration loosened by owner decision: `develop` from 4.00 (was 4.30), `revise` 3.50 to 3.99, `pivot-with-rescue-route` 3.00 to 3.49.
- An unsearched idea keeps its band verdict, `develop` included, with the search as the next action. `needs-literature-search` now needs a named unread paper on the same question, or an unexamined literature after a partial search that would move the band.
- Readiness blocks `develop` only when a condition is missing or fails (identification 2 or below), not when it is imperfect.
- Trial flags removed.
- sec.gov: no contact address is supplied; its pages go to the owner and other public sources are used.
- Blind re-score of the 22 cases under the new rules: five of seven anchors `develop` (was one), weak cases unchanged. Readiness no longer blocks for want of named closest work.

## 0.5.1 (2026-12-30)

- Evaluation: blind re-score of all 22 scoring cases, a baseline of the regression cases on the pre-revision rules, the live overlap test and a full chain run. See `evaluation/results.md`.
- Rule fixes from those runs (journal fit, search trigger, answered ideas, confidence, ranking fallback, refusals).

## 0.5.0 (2026-12-30)

- Layout change: the seven skills and the folders they read (`exemplars/`, `monitor/`, `profile/`) now live under `skills/`, the location Codex plugins and Gemini extensions require. Relative paths between them are unchanged. Re-run the installer after updating.
- Codex plugin files (`plugin.json`, `.agents/plugins/marketplace.json`) added.

## 0.4.2 (2026-12-30)

- Evaluation: field-adapter test on five auditing papers; six held-out strong cases (HO1 to HO6) from the labor shortlist, mostly at abstract level.
- Fixes from those runs; stale scope wording corrected; monitor example prompts restored in the READMEs.

## 0.4.1 (2026-12-30)

- Install on more platforms: a Claude Code plugin and marketplace manifest (`.claude-plugin/`), a Gemini CLI extension file (`gemini-extension.json`), and installer targets for Codex (`~/.agents/skills`) and Gemini (`~/.gemini/skills`).
- Acknowledgement of manual checking and feedback; verification log updated; check script false positives fixed.

## 0.4.0 (2026-12-30)

- Paper access by platform: access levels A to D, sources by level, journal feeds, a dated test log (`acct-common/references/paper-access.md`).
- Two optional connectors documented, opt-in only (`docs/mcp-setup.md`, `mcp.example.json`); `tools/acct_skills.py connectors` prints their state and installs nothing.
- New skill `acct-paper-to-card`: one supplied paper into an exemplar card.
- New skill `acct-field-adapter`: a private field profile in git-ignored `profile/` that overlays the default scope. The published scope is now neutral.
- `tools/build_bundle.py`: single-file and zip bundles for web chat apps.
- Monitor reports, the seen-papers ledger and the working watchlist are no longer published.
- `tools/check_repo.py` and a workflow that runs it; past build notes removed from the repository.


## 0.3.2 (2026-12-30)

- JAE lens: add submission, data and code points from the supplied guide summary (0.3.2)

## 0.3.1 (2026-12-30)

- Restore arXiv as a secondary reading route; fill the JAE lens (0.3.1)

## 0.3.0 (2026-12-30)

- Revise idea generation and review per the improvement proposal (0.3.0)

## 0.2.3 (2026-12-30)

- Remove arXiv from the accounting skills' sources

## 0.2.2 (2026-12-30)

- searcher, monitor: match blocked papers to open versions (SSRN, arXiv, NBER)

## 0.2.1 (2026-12-30)

- Fix gaps found by end-to-end tests of all four working skills
- README: thank CCFA-Skills as the reference for this skill family

## 0.2.0 and earlier (2026-12-29 to 2026-12-30)

- Any-model use, one-command install and update, three-language READMEs
- monitor: verified sources and first 30-day scan for clusters 1 to 3
- Apply fixed research scope; remove personal-detail prompts
- Add acct-literature-monitor as fifth skill
- acct-idea-reviewer: fix K4 conflict and gaps found in run 2; record run 2
- evaluation: 16 cases (7 strong, 2 tier, 7 synthetic weak) and run 1 results
- acct-idea-reviewer: fix ambiguities found in blind evaluation run 1
- Add 21st exemplar card (He-Tian-Yang-Zuo 2020) and labor reading shortlist
- README: what the four skills do, install, example prompts, known limits
- acct-idea-optimizer: idea sources, mechanism, identification, cards, rescue
- acct-idea-reviewer: rubric, kill tests, calibration, lenses, report
- exemplars: record publication checks; dated note on Du-Zhang card
- acct-literature-searcher: closest-work search workflow, sources and table
- acct-common: shared evidence, privacy, review standards, journal lenses
- Add exemplar bank: 20 paper cards, synthesis and next-steps brief
- Scaffold acct-skills v0.1: four accounting research skills (skeleton)
