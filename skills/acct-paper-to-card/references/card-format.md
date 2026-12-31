# Card Format

The headings of every card in `../../exemplars/cards/`, in order. Open one
existing card (for example `Du-Zhang-2026-Beyond-Old-Boys-Clubs.md`) as the
model for length and tone: about one page, plain sentences, bullets.

```markdown
# {Paper title}

- **Authors:** {names}
- **Outlet:** {journal, volume(issue), year; or "Working paper", series, version date}
- **Field and method:** {topic area; archival / experimental / analytical / mixed}
- **Journal type:** {accounting top-three / other accounting / finance / economics / management / working paper}
- **Reading coverage:** {sections read in full; sections skimmed; sections not read; where the results were taken from}
- **Source file:** {file name or path} sha256:{hash of the file, when a file system is available; otherwise "not recorded"}

## Research question
## Why it matters
## Tension
## Mechanism
## Setting and data
## Identification
## Main findings
## Closest prior work and the increment
## Where the idea came from
## How the introduction sells it
## Reader's assessment (mine)
## Reusable for accounting ideas (hypothetical, literature not searched)
```

## What goes under each heading

- **Research question:** one sentence, the paper's own question.
- **Why it matters:** who cares and what decision or belief is at stake.
- **Tension:** the arguments for each sign, or the rival mechanisms, as the
  paper states them.
- **Mechanism:** the channel, step by step.
- **Setting and data:** country, period, sample size, data sources, the
  main measures and what each stands for.
- **Identification:** the design, the comparison, the tests against named
  rivals. For a paper with no causal design write "None in the causal
  sense" and describe what it does instead. A descriptive or measurement
  paper may use the heading "Key design" or "Key measure" as some existing
  cards do.
- **Main findings:** the main result with its size in plain units, then the
  mechanism and cross-sectional results. Numbers exactly as the paper gives
  them; none from memory.
- **Closest prior work and the increment:** the two or three papers the
  authors position against, and the increment over each, as the paper
  states it.
- **Where the idea came from:** the two idea sources (S1 to S8, identifier
  and name) and the creative step. This is the card writer's inference; say
  so when the paper does not describe its origin.
- **How the introduction sells it:** the order of the argument in the
  introduction, in two or three sentences.
- **Reader's assessment (mine):** one strength, the main limits. Opinion.
- **Reusable for accounting ideas:** two or three prompts. Hypothetical,
  never literature-checked.

## Checks before returning

1. Every heading present, in order.
2. Reading coverage is honest: nothing under "Main findings" or
   "Identification" from a section that was not read.
3. Outlet and year verified, or marked "not verified".
4. No sentence copied from the paper.
5. Register the card in the personal index, never in the built-in one:
   add a line to `../../profile/cards/INDEX.md` of the form
   `| file name | outlet and year | topic cluster | what it is useful for |`.
   The built-in table in `../../exemplars/README.md` is part of the package
   and changes only in a release. The "Source file" line lets
   `tools/acct_skills.py cards` say when the paper file has changed since
   the card was written.
6. If an error is later found in a card, add a dated note at its end; do not
   silently rewrite it.
