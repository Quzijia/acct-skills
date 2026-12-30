# Generative AI in Financial Reporting

- **Authors:** Elizabeth Blankespoor, Ed deHaan, Qianqian Li
- **Outlet:** forthcoming, Journal of Accounting Research (version dated February 14, 2026)
- **Field and method:** financial reporting, disclosure; archival with a measurement-validation design
- **Journal type:** accounting top-three. A calibration exemplar, and an example of a descriptive paper that a top journal accepted.
- **Reading coverage:** introduction through the usage and cross-sectional results read in full; the linguistic-property results and conclusion read from the introduction's summary only.

## Research question
How much of firms' disclosure text is now written with generative AI, which firms use it, and how does that text differ?

## Why it matters
Accounting is among the occupations most exposed to this technology. Before anyone can study its effects on reporting, the field needs a baseline of actual use and a measure that can be trusted.

## Tension
- Benefits: lower drafting cost, clearer writing. Risks: errors, legal exposure, leaks of confidential data, and use to spin or obscure bad news.
- Practitioner claims suggest near-total automation, while firms may in fact be cautious.
- AI-text detectors are widely doubted, so the first hurdle is whether detection works at all in financial reports.

## Mechanism
Adoption follows cost and benefit: firms with fewer reporting resources gain most. The technology is used most where new text must be written.

## Setting and data
- US firms, 2010–2024: risk factors and management discussion from quarterly and annual reports, prepared remarks in earnings calls, earnings press releases, plus IPO filings.
- Measure: the probability that text is AI-written, from a commercial detector (GPTZero).

## Key design
- **Validation first.** The authors rewrite known amounts of real pre-2021 reports with AI and test whether their regression detects it. It does, even when only 2.5% of sentences in 2.5% of firms are altered.
- **Pre-period as the error model.** Non-zero scores before December 2022 are treated as measurement error; firm-by-fiscal-quarter fixed effects and a time trend remove it.
- **New text only.** Sentences repeated from the prior year are dropped, which raises power sharply.
- **Cross-sectional tests** as difference-in-differences: small firms, firms without an investor-relations officer, firms with large recent returns, firms with low audit fees.

## Main findings
- Significant use in every disclosure type after late 2022, rising each year.
- In 2024, about 4.3% of new risk-factor text, 2.5% of new management-discussion text and 4.5% of IPO business descriptions are AI-written. The authors treat these as lower bounds because human editing hides use.
- Small firms use it far more: roughly three times as much in calls and nearly twice as much in press releases.
- More use without investor-relations staff and with low audit fees; highest in technology firms, lowest in utilities.
- Used most when writing about negative performance and unusual items.
- AI-written passages are more readable, more positive in tone and more specific.

## Closest prior work and the increment
- Liang and co-authors: up to 24% AI text in general corporate press releases. Increment: financial reporting is far more cautious.
- Irons (2024): AI in conference calls and market reactions. Increment: a validated measure across several disclosure types.
- The textual-analysis literature on readability, tone and specificity supplies the outcome measures.

## Where the idea came from
A new technology that changes practice at a known date (close to source 1) plus a new measurement tool (source 2). The authors moved early and made the paper about measurement, so later work can build on it.

## How the introduction sells it
Opens with a practitioner quotation claiming 95% automation, then shows the real figure is under 5%. States the goal modestly as a baseline, lists five cautions about magnitudes, and offers the data publicly along with a list of future questions.

## Reader's assessment (mine)
- Strength: the validation design is the contribution. It turns a doubted tool into a usable measure and shows other researchers how to do the same.
- Limits: descriptive, and the authors say causal effects are hard to identify because use is a choice. Results depend on a proprietary detector, and the authors report that an earlier detector version produced a different pre-period pattern.

## Reusable for accounting ideas (hypothetical, literature not searched)
- The paper's own list of open questions: cost savings, staffing, restatements, regulatory scrutiny, investor processing and pricing.
- The audit-fee result hints that auditor oversight shapes use; the authors leave it for future work.
- The public usage measure can serve as an explanatory variable. This area is moving fast, so check for overlap before investing.
- Method to copy: when a measure is doubted, plant known amounts of the thing in real data and show you can find it.
