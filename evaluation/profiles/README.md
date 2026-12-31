# Evaluation profiles

A profile fixes what the reviewer may assume during a run: scope
exclusions (K11), which licensed databases count as confirmed, and whether
searching is allowed. A result means little unless the profile is known, so
**every run declares the profile it used**: the `profile` field of each
review row (`../schema.json`), and the run's entry in `../results.md`.

| File | Use |
|---|---|
| `public.json` | Default for blind runs. No exclusions, no confirmed licensed data, no searching (`unsearched` coverage). |
| `synthetic-exclude-banks.json` | Synthetic. Public plus one exclusion (banks). Only for regression case R5b. |

Rules:

- Do not use a researcher's private field profile (`skills/profile/`) for a
  benchmark run; it cannot be reconstructed from the public checkout. If one
  was used, say so and treat the run as not comparable.
- An empty `confirmed_data_access` means no licence is confirmed. A
  commercial source named in an idea is a proposed route, not a licence.
- From 2026-12-31 the reviewer counts a database named in the user's own
  request as reachable for that review. This does not change a profile:
  a blind prompt is an idea card, not a request, so a source named in its
  Data field stays a proposed route under `public`, and results stay
  comparable with earlier runs. The request rule is tested on its own by
  regression case V2 in `../cases.md`, whose scenario is a request that
  names the databases.
- A new profile gets a new file and a new `profile_id`; never edit a profile
  that a recorded run used.
