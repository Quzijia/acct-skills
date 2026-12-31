# Journal Lenses

What TAR, JAR and JAE say they publish, and how to read an idea against them.
Each journal section is a summary in our own words of the official pages read
on the date given. Statements under "Working heuristics" are our judgment, not
the journals' words, and should be checked against recent issues.

## The Accounting Review (TAR)

Pages read on 2026-12-30:

- <https://aaahq.org/Research/Journals/The-Accounting-Review> (aims, editors, statistics)
- <https://aaahq.org/Research/Journals/The-Accounting-Review/Guide-for-Authors> (about the first 40% read directly; the remainder seen only as an automated summary)
- <https://publications.aaahq.org/accounting-review> could not be reached (HTTP 403).

What the pages say, summarised:

- **Scope:** all areas of accounting, naming accounting information systems,
  auditing, financial, managerial and tax. Any rigorous method is welcome, and
  so is work that crosses into other disciplines.
- **What counts:** the main criterion is how significant the contribution is
  to the literature; referees weigh that together with the rigour of the
  analysis and the presentation.
- **Screening:** the editors check fit with the journal's mission and the
  format before sending a paper out. The journal says it is not a venue for
  early-stage feedback. Submissions are screened for research-integrity
  problems, and disclosure of AI use, conflicts of interest and ORCID iDs is
  required.
- **Review:** double-blind.
- **Data and code (secondhand, from the automated summary):** papers
  conditionally accepted from 1 July 2026 must supply a data description and
  code, or a detailed description of the data steps where code cannot be
  shared. Verify on the guide before relying on it.
- **Formats:** no registered-report or short-paper track was found in the
  pages read. The journal page listed no active calls for papers.
- **Editors at the time of reading:** a senior editor and several editors
  with area responsibilities are listed on the journal page.

## Journal of Accounting Research (JAR)

Pages read on 2026-12-30:

- <https://www.chicagobooth.edu/research/chookaszian/journal-of-accounting-research>
- the JAR registered-reports page and call-for-papers page linked from it
- <https://onlinelibrary.wiley.com/journal/1475679x> could not be reached (HTTP 403); the Wiley author guidelines were not read.

What the pages say, summarised:

- **Scope:** original research in every area of accounting, drawing on
  economics, finance, statistics, psychology and sociology. Analytical,
  archival, experimental and field methods are all named. Topics listed range
  over reporting and disclosure, internal accounting, auditing, tax,
  governance, capital markets, contracting and the profession.
- **Registered reports:** JAR has run a two-stage process in which the design
  is reviewed and accepted in principle before results exist, intended to
  encourage riskier designs that collect new data. Past editions are listed;
  no current call was shown.
- **Conference:** an annual conference at Chicago Booth whose papers appear in
  a later issue. The 2027 conference is for papers by emerging scholars, with
  a submission deadline of 1 December 2026, which has passed.
- **Surveys:** a standing call for short proposals for survey papers.
- **Data and code:** a sharing policy exists as a PDF linked from the page;
  it was not read.

## Journal of Accounting and Economics (JAE)

Page read on 2026-12-30:

- <https://shop.elsevier.com/journals/journal-of-accounting-and-economics/0165-4101>
  (Elsevier's catalogue page for the journal; it carries the publisher's
  journal description). Re-read it with
  `python ../scripts/journal_scope.py`.
- The aims-and-scope page and the guide for authors on ScienceDirect could
  not be reached: they answer automated requests, including a
  tool-driven browser, with a bot check (HTTP 403). They were not read.

What the publisher's description says, in our words:

- **Orientation:** the journal wants economic theory used to explain
  accounting phenomena, and economic analysis applied to accounting
  problems. It says it seeks the highest-quality work of that kind.
- **Methods:** a wide range of methods and topics is welcome; no method is
  named as preferred or excluded.
- **Topics listed:** accounting's role inside the firm; the information
  content and role of accounting numbers in capital markets; accounting in
  financial contracts and in monitoring agency relationships; how
  accounting standards are determined; government regulation of corporate
  disclosure and of the accounting profession; the theory of the accounting
  firm.

How to use it:

- Fit with JAE turns on whether an **economic explanation** carries the
  idea: an idea that documents an accounting pattern without an economic
  argument for it fits less well than one that tests such an argument.
- The exemplar set has one JAE paper,
  `Banker-Byzalov-Chen-2013-Employment-Protection-and-Cost-Behavior.md`: an
  archival test of an economic explanation (adjustment costs) for an
  accounting regularity. It matches the stated orientation.

**Guide for authors: supplied, not read by the skills.** The owner supplied a
paraphrased summary of the guide for authors on ScienceDirect and of
Elsevier's research data guidelines, checked 2026-12-30 and saved as
`work/jae-guide.txt` (git-ignored). The points below come from that
summary, not from the pages themselves. Recheck the current guide, and any
request from the editor, at submission.

- **Research data and code:** the journal applies Elsevier's "Option B".
  Authors are encouraged to deposit supporting materials (data, software,
  analysis code, models, protocols) in a suitable repository and link the
  data set at submission. Where sharing is not feasible, the restriction is
  explained at submission and that statement accompanies the published
  paper. There is no blanket duty to publish every data set or code file.
  Citing data sets in the text and reference list is encouraged.
- **Submission:** all authors approve; no simultaneous submission
  elsewhere; a preprint is permitted. Unsolicited new manuscripts carry a
  submission fee of USD 750; resubmissions are free. Editors may decline a
  paper before external review.
- **Review:** double-anonymized. The identifying title page is separate
  from the manuscript, and supplements carry no identifying details.
- **Format:** editable source files (LaTeX also needs a PDF); an abstract
  of at most 250 words; 1 to 7 English keywords; a separate highlights file
  of 3 to 5 bullets, each at most 85 characters with spaces.
- **Declarations:** competing interests and funding; use of generative AI
  in preparing the manuscript is disclosed before the references at
  initial submission (routine grammar, spelling and reference checks are
  exempt).

What this means for an idea:

- A design that depends on licensed data (CSMAR, WRDS) is not ruled out:
  a redistribution restriction is explained, not disqualifying. Judge
  access, measurement quality and redistribution rights separately.
- For licensed data, plan to record the product, extraction date, fields,
  joins, sample filters and access route, and to keep reproducible scripts
  with a README. Check what the licence permits before promising to share.
- Not known: article types and editors. Do not state them.

## Working heuristics for journal fit

These are judgments, not journal statements:

- Ask what accounting information does in the idea. If accounting is only the
  label on a finance or economics result, fit with all three journals is weak.
- An idea framed around a general question, with the setting as the
  laboratory, fits better than a setting in search of a question. See the
  framing in `Cao-He-Wang-Yin-2026-Government-Brokerage-Analysts.md`.
- A descriptive or measurement paper can fit when it validates a measure that
  people doubt, is early on an important change, and shares its data
  (`Blankespoor-deHaan-Li-2026-Generative-AI-in-Financial-Reporting.md`).

## Scope note

The lenses in this file were written for archival financial accounting and
capital-markets work, the area of the exemplar set. The default scope is now
any accounting area, so lenses for tax, auditing, experimental and
analytical work are thin: the short experimental and analytical notes below
are a starting point, and a field profile may add questions for its area.

## Method lenses

**Archival.** Is there variation the firm did not choose (a rule, a shock, an
assignment) or a pattern that rival stories cannot produce? Is the main
measure validated for this construct, not just used before? Does the sample
period include the variation the design needs? Current standards expect more
than cross-sectional association; see the era note in
`../../exemplars/Exemplar-Synthesis.md`, section 3.

**Experimental.** Does the manipulation change only the construct of interest?
Is the participant pool the population whose judgment matters (auditors,
managers, investors), and if students or online workers, why is that
acceptable for this question? Is the task rich enough to be credible and
simple enough to be controlled? What would a null result mean?

**Analytical.** Is the model tractable at the level needed for the main result?
Which assumption drives the result, and is it reasonable in the setting
described? Does the model deliver a prediction an empirical researcher could
test, or a policy insight a standard setter could use? Is the result more than
a restatement of an assumption?

## Fallback outlets

Contemporary Accounting Research and Review of Accounting Studies are the
fallback outlets when an idea is sound but its contribution or scope is
smaller than the top three require. Name them only when advising on a
fallback; their policies were not read for this file. A field profile may
list its own fallback outlets (tax, auditing, behavioral and managerial
researchers use others); when it does, the profile's list governs. Do not
describe an outlet's policy from memory.

## Gaps in the exemplar set

The 21 exemplar cards contain no tax, no experimental and no purely analytical
paper, one auditing paper (not in a top-three journal), and the three
management-accounting papers in top-three journals are from 2013, 2014 and
2020.
Lenses for those areas must come from the journals' own pages and from further
exemplars, not from patterns in the current set.
