# Analyst Information Acquisition via EDGAR

- **Authors:** Brian Gibbons, Peter Iliev, Jonathan Kalodimos
- **Outlet:** Management Science 67(2), 2021, 769–793 (accounting department)
- **Field and method:** capital markets, sell-side analysts; archival with server-log data
- **Journal type:** on the UTD list; a general management journal with an accounting department, not one of TAR, JAR or JAE.
- **Reading coverage:** abstract, introduction, predictions, data construction and conclusion read in full; results tables read selectively.

## Research question
When do sell-side analysts read companies' regulatory filings, and are their forecasts and recommendations better when they do?

## Why it matters
Analysts are central information intermediaries, but how they turn inputs into advice had been a "black box" because their information gathering could not be observed.

## Tension
- Analysts say in surveys that private contact with management and industry knowledge matter most, and rank recent annual and quarterly reports only seventh.
- So filing use might mark analysts who lack better sources, predicting worse accuracy, or filings might complement other sources, predicting better accuracy.
- Experience cuts both ways: experienced analysts process filings more cheaply, but also have more private access and may need filings less.

## Mechanism
Attention is scarce. Analysts read filings when client demand and career incentives make the benefit exceed the cost, and the reading produces analysis that is not already in the price.

## Setting and data
- Server logs of the US securities regulator's filing database, released after a freedom-of-information request, from June 2006.
- Partly masked internet addresses are mapped to brokerage houses through registered address blocks, then to individual analysts using office location and the companies each analyst covers.
- About 970,000 filing views in the two days before forecast updates and about 80,000 before recommendation changes.

## Identification
The authors describe an "equilibrium approach": they test whether behavior matches what optimal attention allocation predicts, and do not claim an experiment. Analyst fixed effects compare the same analyst with and without filing use. A placebo with random coverage portfolios validates the link between addresses and analysts.

## Main findings
- Analysts view filings before 24% of forecast updates, on average eight filings each time.
- More use for large, volatile and recently merging companies, by experienced analysts, at large brokerages, and after the analyst's own earlier forecast was poor.
- Forecasts made after filing use have about 3.7% lower error relative to peers, and cover more periods and more financial measures.
- Recommendation changes made after filing use move prices about 1.2 percentage points more, even when only old filings were read.
- The accompanying reports are longer and more detailed.

## Closest prior work and the increment
- Drake and co-authors and others using aggregate log data: who uses the database overall. Increment: identifying one specific professional group and tying use to their output.
- Brown and co-authors (2015) survey of analysts: stated information sources. Increment: observed behavior.
- Parallel work identifying institutional investors, hedge funds and the tax authority in the same logs.

## Where the idea came from
New data that makes an unobservable activity observable (source 2), aimed at a question the literature had named as open for years. The linking of addresses to analysts is the key step.

## How the introduction sells it
Names the black box, says the paper opens it, then poses three questions and answers each with one number. States the main limitation (other information sources are unobserved) and reports interviews with analysts to address it.

## Reader's assessment (mine)
- Strength: a direct measure of an input that everyone had assumed and nobody had seen.
- Limits: associations, since analysts choose when to read; views may come from other staff at the same brokerage; filings are only one channel.

## Reusable for accounting ideas (hypothetical, literature not searched)
- The same identification of users works for any group with registered address blocks. Many groups have been studied already, so search first.
- Pairs naturally with the taxi-ride paper in this set: public filings and private meetings as complements.
- Question raised by the complexity papers: do analysts read more filings for complex firms, and does it help less?

## Notes added later

- 2026-12-31, human label (one researcher reviewing this card as an idea proposed today; an opinion, not a fact about the paper): As an idea proposed today the labeller would pivot, not revise: the method (who reads which filing, and when) is the part to keep; what it is used to study can change.
