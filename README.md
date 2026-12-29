# ACCT Skills

> Status: v0.1 skeleton. The structure is in place; skill content is being written.

Four Claude skills for generating and judging accounting research ideas aimed at
The Accounting Review (TAR), Journal of Accounting Research (JAR) and Journal of
Accounting and Economics (JAE).

| Skill | Purpose |
|---|---|
| `acct-common` | Shared rules: evidence, privacy, journal lenses, owner profile |
| `acct-idea-optimizer` | Turn no direction or a vague one into concrete idea cards |
| `acct-idea-reviewer` | Judge an idea the way a top-three editor and referees would |
| `acct-literature-searcher` | Find the closest papers and report what each already shows |

## Layout

```text
acct-common/                shared rules
acct-idea-optimizer/        idea generation and development
acct-idea-reviewer/         idea assessment
acct-literature-searcher/   closest-work search
exemplars/                  cards from published papers (PDFs stay local)
evaluation/                 test cases and reviewer results
```

Installation, example prompts and known limits will be added when the content is complete.

Attribution and license: see [NOTICE.md](NOTICE.md) and [LICENSE](LICENSE).
