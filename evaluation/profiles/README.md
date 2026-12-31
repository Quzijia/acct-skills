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
- A new profile gets a new file and a new `profile_id`; never edit a profile
  that a recorded run used.
