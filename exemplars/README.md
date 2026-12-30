# Exemplar cards

Twenty papers chosen by the repository owner, each summarized on one card in
`cards/`. `Exemplar-Synthesis.md` describes the patterns across them.

Each card states its reading coverage. Sections headed "Reader's assessment"
and "Reusable for accounting ideas" are opinion and are not literature-checked.

"Calibration" means published or accepted in TAR, JAR or JAE. "Pattern" means
useful for idea and design patterns only.

| Card file | Outlet | Role | Cluster |
|---|---|---|---|
| Banker-Byzalov-Plehn-Dujowich-2014-Demand-Uncertainty-and-Cost-Behavior | The Accounting Review 2014 | Calibration | Labor and costs |
| Banker-Byzalov-Chen-2013-Employment-Protection-and-Cost-Behavior | Journal of Accounting and Economics 2013 | Calibration | Labor and costs |
| Dai-Dong-Shroff-Tan-2025-Immigration-Policy-and-Financial-Misconduct | Journal of Accounting Research 2025 | Calibration | Labor and costs |
| Blankespoor-deHaan-Li-2026-Generative-AI-in-Financial-Reporting | Journal of Accounting Research, forthcoming | Calibration | Technology |
| Du-Zhang-2026-Beyond-Old-Boys-Clubs | Journal of Accounting Research 2026 | Calibration | Analysts |
| Cao-He-Wang-Yin-2026-Government-Brokerage-Analysts | The Accounting Review, forthcoming | Calibration | Analysts |
| Gibbons-Iliev-Kalodimos-2021-Analyst-Information-Acquisition-via-EDGAR | Management Science 2021 | Near-calibration | Analysts |
| Harhoff-Wagner-2009-Duration-of-Patent-Examination-at-the-EPO | Management Science 2009 | Pattern | Patents |
| Barinov-Park-Yildizhan-2022-Firm-Complexity-and-PEAD | Review of Accounting Studies 2022 | Pattern | Complexity |
| Cohen-Lou-2012-Complicated-Firms | Journal of Financial Economics 2012 | Pattern | Complexity |
| Lee-Sun-Wang-Zhang-2019-Technological-Links-and-Predictable-Returns | Journal of Financial Economics 2019 | Pattern | Complexity and patents |
| Fauver-Hung-Li-Taboada-2017-Board-Reforms-and-Firm-Value | Journal of Financial Economics 2017 | Pattern | Governance |
| Beaumont-Hebert-Lyonnet-2025-Build-or-Buy | Review of Financial Studies 2025 | Pattern | Labor and costs |
| Hegde-Ljungqvist-Raj-2022-Quick-or-Broad-Patents | Review of Financial Studies 2022 | Pattern | Patents |
| Marco-Sarnoff-deGrazia-2019-Patent-Claims-and-Patent-Scope | Research Policy 2019 | Pattern | Patents |
| Fedyk-Hodson-Khimich-Fedyk-2022-AI-and-the-Audit-Process | SSRN 2022; publication to be verified | Pattern | Technology |
| Choy-Hope-2026-Private-Communication-Taxi-Rides | Working paper 2026 | Pattern | Analysts |
| Gustafson-Henry-Pisciotta-Kim-2025-Disrupted-Roadshow | Working paper 2025 | Pattern | Investor communication |
| He-Liao-Wang-2022-What-Gets-Measured-Gets-Managed | NBER working paper 2022; publication to be verified | Pattern | Performance measurement |
| Pairolero-et-al-2022-Gender-Gap-in-Patenting-RCT | USPTO working paper 2022 | Pattern | Patents |

## Verification log

Nothing verified yet. See section 4 of `ACCT-Skills-Next-Steps.md`.

## Adding cards

1. The owner places PDFs of published papers in `inbox/`. That folder is
   git-ignored, so PDFs are never committed.
2. Claude reads each paper and writes one card to `cards/`, named
   `Author-Author-Year-Short-Title.md`, using the same headings as the existing
   cards and stating its reading coverage. Summarise in your own words; never
   copy text from the paper.
3. Add a row to the index table above, with outlet, role (Calibration only for
   TAR, JAR or JAE) and cluster.
4. Do not rewrite existing cards. To correct one, add a dated note at the
   bottom of the card and tell the owner.

The optimizer reads these cards as patterns: where ideas came from, how the
introduction states the contribution, and which design recipe was used. The
reviewer uses the calibration cards as anchors for high scores.
