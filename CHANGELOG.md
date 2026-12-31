# Changelog

Built from the git history. Newest first. Versions are those in `VERSION`.

## 0.8.1 (2026-12-31)

- Resolver: an arXiv DOI query still asks the arXiv feed; preprint classifications from any provider are kept when choosing a work's canonical identifier (both found by a Codex review).
- The release-zip builder added in 0.8.0 is removed; install from a clone.
- The 17 new regression cases and F1, F2 were run blind: 15 pass, 1 partly, 3 need material attached. See `evaluation/results.md`.
- A plain request to review an idea gets the brief report; "probably answered" always advises pausing data collection.

## 0.8.0 (2026-12-31)

From an external fix list, an external Chinese-language review and one researcher's labels on the 21 exemplar papers and 7 weak ideas.

- **Shorter answers first.** The reviewer has a quick take (action first, verdict, at most three deciding concerns, next check) for casual questions, and a five-line verdict block; the optimizer answers brainstorming with up to three five-line seeds and writes a full card only for the one you choose. "Which should I try first" gets an order of work, not a ranking. In Chinese the action comes first and the English label follows.
- **Reviewer rules.** A stability line on every verdict; a thin idea gets at most two questions or a field marked "inferred by reviewer" before `incomplete`; a complete abstract stating the same question, setting, design and result gives a provisional K7 fail; confidence no longer penalises ideas built on a rule or event; the data cap is announced with how to lift it, and a database you name in your own request counts as reachable; "decisive" is used only when it changes the verdict. The revision log moved to `calibration-log.md` and the decision order is one table. Weights and bands unchanged.
- **From the human labels.** Journal fit no longer marks down fundamentals-based or innovation research for lacking a disclosure channel (fit 4 available; 5 still needs the named channel); contribution is judged against today's literature ("Topic today: live / crowded / dated"); reports at pivot or below name what is worth keeping. Dated notes with the labeller's comments were added to eight exemplar cards, and a reading-coverage note to the five cards that lacked one.
- **Search and monitor.** "Has this been done" (撞车, 查重) is a one-off search with no date window; the monitor covers what changed in a window. Alert level and "could answer the same question" are recorded separately; a same-shock, other-outcome paper is a design lead everywhere. The answer leads with the papers most likely to overturn the idea; every row shows its outlet tier. The resolver gives the same work identity from the working-paper and the journal DOI.
- **Profiles.** Quick profile from three questions, no papers; a one-off scope stated in the request; starter profiles for auditing, tax, managerial, financial reporting and experimental work. The shipped clusters and watch terms are now labelled as an example. Data labels are "licensed (name the database) / public (source) / other, availability unknown".
- **Personal cards.** Your cards and their index live in `skills/profile/cards/`; built-in exemplars are read-only, so registering a card no longer blocks an update. New `cards` command (list, query, export).
- **Install.** Quick start and the real repository address in the READMEs; `doctor` reports an install made by a tool that copied only the skill folders.
- **Web bundles** are 75 to 170 KB per skill (were 232 to 265 KB): no scripts, direct references only, one worked example card in the paper-to-card bundle.
- **Evaluation.** The score checker rejects a band verdict beside a named unresolved same-question paper, checks the stability line and the new statuses; 17 new regression cases, including eight Chinese-language requests; the human labels are recorded in `cases.md`; blind run on these rules in `results.md`.

## 0.7.0 (2026-12-31)

Repairs from an external audit (installation tests on Linux and Windows, a blind run with GPT through Codex, and a literature check of two generated ideas).

- **Installer keeps your files.** Copy updates refresh package files one by one and never delete the inbox, your own cards, the profile, monitor memory, PDFs or other folders. Each target is checked before anything changes; a folder the installer did not create, or a package file you edited, stops the run. The install record is versioned, records the mode actually on disk and file hashes, and is written only after every entry is verified. `--force` replaces package files only. Old pre-0.5.0 layouts are repaired after a pull. `status` and `profile status/reset` name the exact target. `connectors` reads only the active project and says that "configured" is all it can tell.
- **Upgrading from 0.6.2 or earlier:** `git pull --ff-only`, then `python tools/acct_skills.py update --no-pull`, then `python tools/acct_skills.py status`. Leftover `profile/`, `monitor/` or inbox files at the repository root are copied into `skills/`; delete the old folders yourself once checked.
- **Release checks.** Allowed email domains match exactly; git output is read NUL-delimited; a missing manifest fails; `--archive-only` checks an extracted copy.
- **Bundles** include every file a skill refers to, recursively, with references rewritten to their new location; files outside the skills or private are marked as not included. Python 3.8 compatible.
- **Plugin staging.** `python tools/stage_plugin.py` builds a clean plugin copy from tracked files, so a local marketplace install never copies private files into the plugin cache.
- **Paper resolver** rewritten: Crossref, OpenAlex and OpenAIRE asked independently; HTML entities and Unicode normalized; robust to malformed records; `--json` output with every attempt's state; exit codes 0, 2, 3; a failed lookup is never evidence of novelty.
- **Reviewer:** exact integer band decisions; missing kept apart from weak; `incomplete` reports lead with the missing item; design leads are not unresolved overlap; next commitment and condition to expand on every verdict; journal fit 4 or 5 needs a passage naming the accounting number, its user and the decision; data reported as judgment, cap and final score; one deduction per weakness. Weights and bands unchanged.
- **Optimizer:** card status (lead, conditional design, pilot candidate); status of the decision a card claims to inform; what would make the first pilot fail; independent validation for identity-based measures; timing-design checks.
- **Evidence:** three reading-depth labels, with the route recorded separately; new public sources (OpenAIRE, OpenCitations, repository records, RePEc journal lists); feed fallback.
- **Connectors:** a third documented connector, a reader for known public pages (MCP Fetch). Claude Code or Codex may install a connector only after the owner approves the exact change it describes.
- **Evaluation:** `evaluation/build_blind.py` (prompts without the key), `evaluation/check_scores.py` (recomputes and checks every row), `evaluation/schema.json`, evaluation profiles; L1 has one answer, R5 split by profile, new regression cases W4a to W4c, F1, F2, M1 to M4.
- **Tests:** `python -m unittest discover -s tests` (99 offline tests), run in CI on Python 3.8 and 3.12.
- READMEs: the language and testing notes rewritten; Codex, Claude and GPT runs listed.
- Fixes from three Codex reviews of this release: the installer refuses folder/file and letter-case collisions, never follows or deletes links it did not create, never resets a profile through a foreign link, and imports legacy files only once; bundles and plugin staging include the resolver's helper modules, refuse symbolic links and junctions, and run each bundled script to check it starts; the resolver marks wholly malformed responses as invalid, keeps product-level abstracts off specific versions and keeps arXiv revisions apart; the score checker requires a scored identification for `develop` and the assigned profile at the key join.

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
