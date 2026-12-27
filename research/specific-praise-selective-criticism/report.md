# Specific praise, selective criticism, and a reason why: how a manager's written feedback helps or hurts performance

## Answer

**Criticise less often, with respect, and about the work.** That is the version of the idea the evidence supports best. Praise is a smaller point: it helps, but the case that it has to be specific is mixed. Explaining why makes criticism feel fairer. Whether it improves performance is less certain.

No study found tests how a manager's written review changes a software engineer's performance. The essay has to carry findings over from other settings, and should say so.

## What each part of the original idea can bear

| Claim | Verdict | Why |
| --- | --- | --- |
| Be specific in praise | Mixed | Lampe et al. link specific praise in annual reviews to later improvement. Liu finds the largest gain in code quality came from praise that was neither specific nor actionable. |
| Raise fewer faults | Supported in direction | Smither and Walker: a few critical comments went with more improvement, many with more decline. Lampe et al.: longer weaknesses sections went with less improvement. |
| "One or two" faults | Not a finding | No study found gives a number. Present it as Lee's own rule. |
| Say why | Qualified | Lampe et al. found it helped only where supervisor and employee were demographically similar. Loftus and Tanlu's result for low performers is small and uncertain. Explanations do raise perceived fairness. |
| Keep it respectful and about the work | Best supported | Liu: toxic comments cut later output, while respectful criticism had no significant effect on quantity and a smaller negative effect on quality. Kluger and DeNisi: feedback did better when it kept attention on the task. |

## Figures the essay could use

- **Lampe, Schäffer and Schaupp 2026** (peer reviewed, associational): 1,718 employees and 538 supervisors at one European e-commerce company, 2017 to 2018. Reviews that were highly specific about strengths and least specific about weaknesses went with a 55.1% predicted chance of moving up among peers, against 38.0% for the reverse (Table 6). That comparison is about specificity only, not explanations. Medium on both scored 53.7%, so most of the gap comes from avoiding the worst pattern. The harm from specific criticism loses significance when improvement is measured in absolute terms (p = 0.22).
- **Liu 2026** (working paper, not peer reviewed): public GitHub code reviews. After toxic feedback, people who kept coding wrote 42.9% fewer lines over the next four weeks. After positive feedback, the share of new code accepted rose 6.35%.
- **Smither and Walker 2004** (abstract only; the full paper is paywalled): 176 managers, with comments from their direct reports, not their boss.
- **Kluger and DeNisi 1996**: 607 effects from 131 papers. Feedback helped on average (d = .41), but over 38% of effects were negative. Say "effects", not "studies" or "people".
- **Sach 2013** (thesis, read in part): 16 engineers answering hypothetical scenarios. Praise affected job satisfaction in 89% of answers; criticism affected behaviour in 73%. In a separate survey of 157, engineers valued feedback from experienced engineers most but said a manager's would affect them more.

## Do not write

- "Research shows you should raise one or two points."
- "Specific criticism makes people worse." The Lampe result is an association, and it does not hold on every measure.
- That Goodman and Wood show specific praise helps and specific criticism hurts. Their "good" and "poor" performance describe the state of a simulated task.
- That vague criticism alone does harm, citing Gunawardena et al. Their vague comments were also rude.
- That women get vaguer reviews, citing Correll et al. They found no significant difference.
- That feedback works only from a trusted manager. Trust helps people accept it, which is a weaker claim.

## The strongest objection

Fewer criticisms can turn into avoided ones. Abi-Esber et al. found that people underestimate how much others want constructive feedback. The essay should say that choosing what to raise is not the same as staying quiet, and that serious faults still get raised.

## Still open

- The Smither and Walker paper has been read only as an abstract, so what counts as "few" is unknown.
- Parts of the Lampe paper were not read: the theory section, endnotes, some of sections 4.4 and 4.5, and the online appendix.
- Liu's results may change before publication.

## Sources in detail

1. [Destructive criticism in code review](#1-destructive-criticism-in-code-review)
2. [Explanations and perceived fairness](#2-explanations-and-perceived-fairness)
3. [Feedback software engineers find valuable](#3-feedback-software-engineers-find-valuable)
4. [Goodman and Wood feedback specificity and learning](#4-goodman-and-wood-feedback-specificity-and-learning)
5. [How many points of criticism to raise at once](#5-how-many-points-of-criticism-to-raise-at-once)
6. [Kluger and DeNisi 1996 feedback interventions meta-analysis](#6-kluger-and-denisi-1996-feedback-interventions-meta-analysis)
7. [Lampe Schaffer and Schaupp 2026 From Words to Actions](#7-lampe-schaffer-and-schaupp-2026-from-words-to-actions)
8. [Loftus and Tanlu causal language in feedback](#8-loftus-and-tanlu-causal-language-in-feedback)
9. [Narrative comments in performance appraisal](#9-narrative-comments-in-performance-appraisal)
10. [The case for focusing on strengths and its critics](#10-the-case-for-focusing-on-strengths-and-its-critics)
11. [Trust and source credibility in feedback](#11-trust-and-source-credibility-in-feedback)
12. [Uneven feedback quality across employees](#12-uneven-feedback-quality-across-employees)

## 1. Destructive criticism in code review

### Basic info

**Name**

Gunawardena et al. 2022, 'Destructive Criticism in Software Code Review Impacts Inclusion', compared with Baron 1988

**Authors**

Sanuri Dananja Gunawardena, Peter Devine, Isabelle Beaumont, Lola Piper Garden and Kelly Blincoe (University of Auckland); Emerson Murphy-Hill (Google). Comparison study: Robert A. Baron (Rensselaer Polytechnic Institute).

**Date and venue**

Proceedings of the ACM on Human-Computer Interaction, vol. 6, CSCW2, November 2022, 29 pages, DOI 10.1145/3555183. Baron: Journal of Applied Psychology, vol. 73, no. 2, 1988, pp. 199-207, DOI 10.1037/0021-9010.73.2.199.

**Source type**

Peer-reviewed study: online questionnaire with a randomised vignette experiment inside it. Baron 1988 is a peer-reviewed article reporting two laboratory studies and one workplace survey.

**Funding or interest**

Supported by a Google Faculty Research Award to Kelly Blincoe, and one author worked at Google. The paper studies developers in general, not Google staff. Baron's funding was not seen.

### Claim

**Summary**

Developers imagined receiving a code review comment. Each saw one constructive comment (specific and considerate) and one destructive comment (nonspecific and inconsiderate). They rated the destructive comment as much less appropriate, less valid and less likely to improve the code, and expected to be in a worse mood and less motivated, above all to work with that reviewer again. Vague negative comments were common in the past year; rude ones were less so. Women objected more than men to destructive comments. The study bundles vagueness with rudeness, so it cannot say how much harm comes from vagueness alone. Baron found a similar pattern with students in 1988: destructive criticism led to more anger and tension, lower goals and lower self-efficacy.

**Key figures**

- Sample: 93 people (43 women, 43 men, 3 non-binary, 4 undisclosed). 76 professionals and 19 students, with 6 in both groups. Median experience 5 years, mean 7.6.
- Ratings run from -2 to +2, destructive against constructive, all p<0.001. Would help improve the code: -0.47 vs 1.34 (d = -1.48). Valid: 0.43 vs 1.41 (d = -0.89). Appropriate: -1.25 vs 1.35 (d = -2.65).
- Expected motivation, same scale, all p<0.001. The task: -0.13 vs 1.11 (d = -1.25). The project: -0.30 vs 1.16 (d = -1.58). Working with that developer: -1.16 vs 1.14 (d = -2.39), the largest motivation effect.
- Expected negative mood: 84 of 89 people after destructive criticism, 18 of 89 after constructive criticism (p<0.001).
- Received at least once in the past year, among 87 people who get code review feedback: nonspecific negative feedback 48 (55%), inconsiderate negative feedback 19 (22%).
- Admitted giving at least once in the past year: nonspecific 23 of 86 (27%), inconsiderate 1 person.
- Written replies: 50 asked for more information, 41 of them in reply to the destructive comment. 50 agreed with the criticism, 42 of them in reply to the constructive comment.
- Gender, mean ratings: destructive comment is appropriate, women -1.55, men -0.95. 'I don't mind getting inconsiderate feedback as long as the feedback helps to improve the code quality', women -0.98, men -0.05. Both differences significant in the regressions. No significant difference between women and men in how often they received either type.
- When writing reviews, 67 of 88 (76%) said code quality and avoiding a negative reaction matter equally; 20 of 88 (23%) put code quality first.
- Baron 1988 (abstract): Study 1, 83 undergraduates; Study 2, 106 undergraduates; Study 3, 108 employees of a large food-processing company. No effect sizes seen.

**Exact quotes**

- 'negative feedback that is both nonspecific and inconsiderate' (definition of destructive criticism, credited to Baron; Gunawardena et al., Section 1)
- 'more than half of respondents having received nonspecific negative feedback and nearly a quarter having received inconsiderate negative feedback in the past year' (abstract)
- Destructive example: 'This is seriously obtuse'. Constructive example: 'You don't need to protect instanceOf against null pointers' (Section 3.1.2)
- Survey examples: nonspecific, 'This is a hack'; inconsiderate, 'You have to be stupid to do this' (Section 3.1.3)
- Participant: 'Negative is alright - but not both negative and nonspecific. It doesn't help either party.' (Section 4.1.4)
- Participant: 'it should be communicated in a considerate way and the reviewer should explain why the code is bad so that the person can learn' (Section 4.1.4)
- Participant who disagrees: ''this is a hack' is not negative at all in my books' (Section 4.1.4)
- 'we do not know if our results will hold in more realistic settings' (Section 5.1)
- Baron's constructive criticism: 'feedback that was specific, considerate, and did not attribute poor performance to internal causes' (1988 abstract)

### Evidence

**Method and sample**

Gunawardena et al.: anonymous online questionnaire, open for two months, 93 complete responses. Counts are people unless stated. Recruited by convenience sampling through social media, meetup groups and a University of Auckland software engineering student community. Each person read two scenarios with real open source code. One carried a constructive comment and one a destructive comment, both based on real review comments, with the assignment randomised. They rated each and could write a reply. Separate questions covered past experience, opinions and demographics. Group differences were tested with regression. Baron: Studies 1 and 2 gave undergraduates constructive or destructive criticism of work they had done, and Study 2 also had a no-feedback group; Study 3 asked employees to rate 14 possible causes of conflict.

**Feedback type**

Written code review comments, imagined in the vignettes and recalled in the frequency questions. Not a manager's performance review. Baron: criticism of students' work on lab tasks.

**Feedback direction**

Weaknesses only. Both versions are negative feedback; praise was not tested.

**Outcome measured**

Self-reported and hypothetical: mood, motivation, perceived helpfulness, validity and appropriateness, plus the reply they would write. No change in code, learning or performance was measured. Baron measured anger, tension, intended ways of handling conflict, self-set goals and self-efficacy; the 1988 title names task performance, but the abstract gives no performance result.

**Causal or associational**

The comparison of the two comment types was randomised, so it is causal for imagined reactions to the package of vague plus rude. It does not separate the two. Gender and frequency results are associational. Baron's Studies 1 and 2 are experiments; Study 3 is a survey of opinion.

**Limitations**

Stated by the authors: people imagined their reactions and may overestimate them; results may not hold in real settings; self-selected convenience sample; possible social desirability bias; possible missing confounders such as a code of conduct or sensitivity to criticism; only 3 non-binary participants; signs of poor fit in four of the regression models, including the one for 'appropriate' that shows a gender difference. Other limits: vagueness and rudeness always came together, which matters most for this essay. The constructive comment also differed in both ways. The gender models cover only the destructive comment, so they do not show that women react more strongly to criticism in general. Frequency relies on memory over a year. The reply counts do not add up in the paper (114 in total, but 61 plus 62 by type), so avoid percentages from that section.

**Counter evidence**

- Within the study: some developers preferred blunt comments as easier to act on, and one did not see 'This is a hack' as negative.
- Liu, 'Managing by Feedback' (working paper, 31 October 2026, not peer reviewed) separates tone from content, using about 200 million GitHub review messages and teams that assign reviewers by rule. Toxic feedback cut later code output by 42.9% among those still coding and lowered quality. Non-toxic criticism had no significant effect on quantity and a much smaller negative effect on quality. This suggests rudeness, more than criticism, does the harm.
- The same paper cuts against 'be specific'. Constructive feedback, defined as specific or actionable, led developers to rewrite 49.2% more lines of the reviewed work, but they were 4.6 percentage points less likely to produce new code over the next four weeks and the acceptance rate of new code fell. Positive feedback raised later code quality by 6.4%, and the largest gain came from positive feedback that was not constructive.
- Egelman et al. 2020 surveyed 1,317 developers at one company (Google, according to Gunawardena et al.) and found negative interpersonal review experiences 'relatively rare in practice', but with negative repercussions.
- You et al. 2026 (FSE Companion) used language models to label review threads from 30 open source projects and 45 companies. Harmful comments were rare. Specificity labels were only moderately accurate (best F1 0.67).
- Raver et al. 2012 report, in two experiments, that the effect of destructive criticism on task outcomes depends on how competitive the recipient is.

### Relevance

**Bearing on the claim**

Specific praise: not tested. Selective criticism: qualifies it. The number of faults was not varied, so the study does not contradict raising only one or two. It does show that 'selective' must not become 'vague': the bad comment named no fault the author could fix, and it drew most of the requests for more information. The fair reading is fewer criticisms, each one specific. It is not proof that vagueness alone does harm, because the vague comment was also rude. Giving a reason: not tested; support is limited to participants' remarks and to people replying to ask why. Baron has the same bundling problem.

**Applies to software teams**

Yes, directly, for code review comments between developers. It has to be carried over to a manager's written performance review. Baron does not cover software teams.

**Manager implication**

Raise fewer faults, but make each one specific enough to act on, about the work and not the person. If the reader would have to reply 'what do you mean?', the comment is not finished. Expect the cost of a careless comment to fall on the working relationship first. Do not assume you would know: 55% said they had received vague negative comments, but only 27% said they had given any. The two groups are not matched, so this is a hint about self-awareness and not a measure of it.

### Sources

**Urls**

- https://doi.org/10.1145/3555183
- https://storage.googleapis.com/gweb-research2023-media/pubtools/6564.pdf
- https://doi.org/10.1037/0021-9010.73.2.199
- https://jinciliu.github.io/files/JC_Feedback.pdf
- https://doi.org/10.1145/3377811.3380414
- https://doi.org/10.1145/3803437.3805264
- https://kblincoe.github.io/publications/2026_FSE_Multitudes.pdf
- https://doi.org/10.1111/j.1464-0597.2011.00462.x

**Access status**

- Gunawardena et al. 2022: author's version read in full, apart from the replication package and the last lines of the conclusion. Figures were read from the text, not the charts.
- Baron 1988: abstract only (OpenAlex). Now confirmed to exist. Statements about its gender results in Gunawardena et al. are a secondary report and are not used here.
- Liu 2026: working paper read in part (abstract, introduction, part of the data section, conclusion). Read the results section before relying on it.
- Egelman et al. 2020: abstract only (OpenAlex); company name from Gunawardena et al.
- You et al. 2026: read in part (abstract, background, methods, part of the results).
- Raver et al. 2012: abstract only (Crossref).

## 2. Explanations and perceived fairness

### Basic info

**Name**

Explanations and perceived fairness: organisational justice research on giving reasons for unwelcome decisions, anchored on Shaw, Wild and Colquitt (2003), 'To justify or excuse?: A meta-analytic review of the effects of explanations'. Existence confirmed.

**Authors**

Anchor: John C. Shaw, Eric Wild and Jason A. Colquitt, Department of Management, University of Florida. Supporting: D. Ramona Bobocel and Agnes Zdaniuk (University of Waterloo); Jerald Greenberg; Daniel Skarlicki, Robert Folger and J. Gee; John Schaubroeck, D. R. May and F. W. Brown; Donald Truxillo and colleagues; Christopher Wong (University of Waterloo).

**Date and venue**

Anchor: June 2003, Journal of Applied Psychology 88(3), 444-458, doi 10.1037/0021-9010.88.3.444. Supporting: Bobocel and Zdaniuk 2005, chapter 16 in Greenberg and Colquitt (eds), Handbook of Organizational Justice, pp. 469-498; Greenberg 1990, J Appl Psychol 75(5), 561-568, doi 10.1037/0021-9010.75.5.561; Greenberg 1994, J Appl Psychol 79(2), 288 onwards, doi 10.1037/0021-9010.79.2.288; Schaubroeck et al. 1994, J Appl Psychol 79, 455-460, doi 10.1037/0021-9010.79.3.455; Skarlicki et al. 2004, J Appl Soc Psychol 34, 322-341, doi 10.1111/j.1559-1816.2004.tb02550.x; Truxillo et al. 2009, Int J Selection and Assessment 17(4), 346-361, doi 10.1111/j.1468-2389.2009.00478.x; Wong 2019, PhD thesis, University of Waterloo.

**Source type**

Anchor is a peer-reviewed meta-analysis. Supporting: a scholarly handbook chapter, peer-reviewed field and lab experiments, a second meta-analysis (job applicants), and one doctoral thesis with no published journal version found.

### Claim

**Summary**

Giving a reason for an unwelcome decision usually makes people judge it as fairer, and the effect goes beyond fairness. Shaw et al. pooled 54 independent samples and report 'strong effects' on justice judgments and on cooperation, retaliation and withdrawal. Explanations helped more after unfavourable outcomes, and excuses (circumstances forced it) did better than justifications (I decided it, and here is why it was right). On the working question, acceptance does move: in Greenberg's 1994 smoking ban study, thorough information and a sensitive manner each raised acceptance of the ban, and together raised it more. Three limits matter. The explanation has to be judged adequate and sincere; a polite message or apology without substance made people see a bad offer as less fair and accept it less often. A convincing explanation can lower the recipient's view of themselves. And fairness is not performance: in one lab experiment an explanation raised fairness perceptions but did not improve later performance.

**Key figures**

- Shaw et al. 2003: 54 independent samples (samples, not people). The abstract gives no effect sizes, only 'strong effects'. The size of the effects and the total number of people were not verified.
- Greenberg 1994: 732 clerical workers, announcements of a work site smoking ban varied in information thoroughness and social sensitivity. Both raised acceptance; combined effect greater still. Nonsmokers' acceptance was unaffected. Effect sizes not in abstract.
- Greenberg 1990: temporary 15% pay cut in manufacturing plants. Theft rose where pay was cut, and was lower where the cut was 'thoroughly and sensitively explained'. Number of employees and theft rates not in the abstract.
- Schaubroeck et al. 1994: randomised field experiment, 173 salaried employees, explanation of an ongoing pay freeze. It mitigated the effect of economic hardship on attitudes, turnover intentions and perceived procedural justice.
- Truxillo et al. 2009: 26 samples from experiments and quasi-experiments, N = 3,481 job applicants. Explanations affected fairness perceptions, views of the organisation, test-taking motivation and cognitive test performance. Fairness effects were larger in field than lab settings. Effect sizes not in abstract.
- Wong 2019: 169 undergraduates recruited, 147 in the main analysis, five conditions. Mean overall justice score 17.9 with an explanation against 15.0 with no intervention (interaction p = 0.04, one-tailed). Mean later performance 25.9 against 26.4 (interaction p = 0.29, one-tailed, not significant). Explanation-only against no-intervention justice test: n = 118 observations.

**Exact quotes**

- 'The results showed strong effects of explanations on both the justice and response variables.' (Shaw et al. 2003, abstract)
- 'explanations were more beneficial when they took the form of excuses rather than justifications, when they were given after unfavorable outcomes' (Shaw et al. 2003, abstract)
- 'the mere provision of an account is itself not sufficient' (Bobocel and Zdaniuk 2005, p. 479)
- 'successful explanations may adversely affect receivers' self-evaluations' (Bobocel and Zdaniuk 2005, p. 487)
- 'although providing an explanation can improve employees' justice perceptions, these improved justice perceptions may not lead to improved performance' (Wong 2019, p. 102)
- The two messages '(b) decreased, rather than increased, their acceptance of the outcome' (Skarlicki et al. 2004, abstract)

### Evidence

**Method and sample**

Shaw et al.: meta-analyses of 54 independent samples testing predictions from Folger and Cropanzano's fairness theory; moderators were explanation type, outcome favourability and study context. The count is samples, not people. According to Bobocel and Zdaniuk (pp. 477-478), response measures were grouped as justice judgments; cooperation (including task motivation, performance and citizenship behaviour); retaliation (including theft, complaints, anger, blame and stress); and withdrawal (including turnover and absenteeism). Apologies were excluded. Greenberg 1994: varied announcements to 732 clerical workers with questionnaires immediately afterwards. Greenberg 1990: theft measured in manufacturing plants before, during and after a pay cut, with control groups. Schaubroeck et al.: randomised field experiment, 173 salaried employees. Skarlicki et al.: ultimatum game with a low offer. Wong: lab experiment with business students who missed out on a goal adjustment, with or without an explanation of management's decision.

**Feedback type**

Other: explanations of decisions and events (pay cuts, freezes, layoffs, job rejections, policy changes, refused requests), spoken or written. Not the wording of written performance reviews. The nearest supporting item is a 1998 working paper by Leung, Su and Morris on critical supervisory feedback, which studied fair treatment, not reasons.

**Feedback direction**

Mostly unwelcome news. Explanations had more influence when the outcome was more unfavourable or severe. Several studies also find they raise perceived process fairness whatever the outcome (Bobocel and Zdaniuk, p. 488).

**Outcome measured**

Perceived fairness (questionnaires), acceptance (questionnaire in Greenberg 1994; taking or refusing an offer in Skarlicki et al.), retaliation (including measured theft), withdrawal and turnover intentions, cooperation, and in a minority of cases performance. No source read measured improvement after a performance review.

**Causal or associational**

Mixed. The meta-analysis combines experiments that manipulated explanations with field studies that correlate rated adequacy with reactions, so its pooled result is not purely causal. The Greenberg 1994, Schaubroeck, Skarlicki and Wong studies manipulated the explanation or message and support causal claims within their settings.

**Limitations**

Full text of Shaw et al. was not available, so effect sizes, heterogeneity and the authors' stated limits are unverified; do not call the effects large in numbers. Bobocel and Zdaniuk note that Shaw et al. appear to have combined outcome favourability with outcome severity (p. 488 footnote), and that few studies had examined the psychological process. Thorough reasons and a caring manner were often varied together or in parallel, so a bare reason should not get all the credit. In Wong, the author says low power cannot be ruled out for the null performance result, participants were students, and the explanation concerned a refused goal adjustment, not feedback on their work. Most evidence is from 1990 to 2005. The literature explains why a decision was made, which differs from explaining why a piece of work fell short.

**Counter evidence**

(1) Backfire: Skarlicki et al. 2004 found a polite or apologetic message with a low offer increased perceived unfairness, reduced acceptance and increased punishing behaviour, through perceived manipulative intent. These messages carried no substantive reason, so they show the harm of an empty account, not of a real one. Bobocel and Farrell 1996 found an inadequate excuse was worse than no explanation (reported in Bobocel and Zdaniuk, p. 486). (2) Self-view: adequate explanations for job rejection can lower self-efficacy, because a fair process points to one's own ability (pp. 486-487). (3) Performance: Wong 2019 found better fairness perceptions but no overall performance gain. Against that, Truxillo et al. found explanations did affect cognitive test performance, through motivation, though in job applicants told about a selection process. (4) Excuses can make a manager seem more likeable but weaker as a leader (Bobocel et al. 1998, reported on p. 486).

### Relevance

**Bearing on the claim**

Specific praise: no bearing. Selective criticism: no direct bearing on how many faults to raise. Giving a reason: supports it, with qualifications. Reasons raise perceived fairness and, in several studies, acceptance and behaviour, most of all when the news is bad. So 'explanations only change perceived fairness' is too strong. 'Explanations improve performance' is not established here either: the direct test found was null, and the meta-analysis folds performance into a wider cooperation category. Specificity links the two halves: more detailed explanations are judged more adequate (Greenberg; Shapiro et al. 1994, via Bobocel and Zdaniuk pp. 480-481).

**Applies to software teams**

Has to be carried over. No source read studied software teams; samples were clerical, manufacturing and salaried staff, job applicants and students.

**Manager implication**

Put the reason next to the criticism or the unwelcome rating, and spend most of the explaining on the worst news. Say how the judgment was reached and on what evidence, in enough detail that the reader could check it. Do not soften bad news with politeness or an apology in place of a reason. Do not invent an outside cause because excuses score better in the research: the explanation has to be believed, and it may cost you standing as a leader. Expect a good reason to win a hearing, not to fix the work by itself, and pair it with what to do next, since a convincing explanation can also dent confidence. The last step is an inference, not a tested finding.

### Sources

**Urls**

- https://doi.org/10.1037/0021-9010.88.3.444
- https://pubmed.ncbi.nlm.nih.gov/12814294/
- https://uwaterloo.ca/fairness-at-work-lab/sites/default/files/uploads/files/how_can_explanations_be_used0001.pdf
- https://doi.org/10.1037/0021-9010.79.2.288
- https://doi.org/10.1037/0021-9010.75.5.561
- https://doi.org/10.1037/0021-9010.79.3.455
- https://doi.org/10.1111/j.1559-1816.2004.tb02550.x
- https://doi.org/10.1111/j.1468-2389.2009.00478.x
- https://uwspace.uwaterloo.ca/handle/10012/14839
- https://www.gsb.stanford.edu/faculty-research/working-papers/when-criticism-not-constructive-roles-fairness-perceptions

**Access status**

- **Shaw, wild and colquitt 2003:** Abstract only (via OpenAlex). Closed access; no free copy found. Outcome categories come from Bobocel and Zdaniuk.
- **Bobocel and zdaniuk 2005:** Full text obtained as a scan; read the sections on effects, efficacy, drawbacks and when to explain (about pp. 476-489), not the whole chapter.
- **Greenberg 1994; greenberg 1990; truxillo et al. 2009:** Abstract only (OpenAlex).
- **Schaubroeck et al. 1994:** Abstract only, from a third-party database page.
- **Skarlicki et al. 2004:** Abstract only (Crossref).
- **Wong 2019 thesis:** Full text obtained; read the abstract, explanation results (H3), manipulation check and limitations, not all 168 pages.
- **Leung, su and morris 1998:** Abstract only (Stanford working paper page).
- **Shapiro et al. 1994; bobocel and farrell 1996; bobocel et al. 1998; job rejection studies:** Secondary report in Bobocel and Zdaniuk 2005.

Left out as uncertain:

- funding_or_interest

## 3. Feedback software engineers find valuable

### Basic info

**Name**

Sach, 'The Impact of Feedback on the Motivation of Software Engineers' (the thesis at core.ac.uk 82977691), with newer studies of feedback to software engineers

**Authors**

Rien Sach, The Open University (UK). The related 2012 paper is by Rien Sach and Marian Petre. Main newer study: Jinci Liu, National University of Singapore.

**Date and venue**

PhD thesis, The Open University, 2013. DOI 10.21954/ou.ro.000098d5 (ORO record 39125). Some later citations say 2014. Related paper: Sach and Petre, 'Feedback: How does it impact software engineers?', CHASE 2012 workshop at ICSE, pp. 129-131, DOI 10.1109/CHASE.2012.6223008. Newer: Liu, 'Managing by Feedback', working paper dated 31 October 2026.

**Source type**

PhD thesis (four empirical studies), with one part published as a three-page workshop paper. Liu 2026 is a working paper, not peer reviewed as far as the PDF shows.

**Funding or interest**

Sach's thesis was funded by The Open University (acknowledgments, p. iii). Liu acknowledges support from Google Cloud Research, the Mannerfelt Foundation and IFAU.

### Claim

**Summary**

Sach asked software engineers what feedback they got and what it did to them. In the scenario study, positive feedback mostly affected job satisfaction and negative feedback mostly affected behaviour. Across the four studies, the effect depended on what the recipient valued, how they saw the person giving the feedback and which medium they preferred. The feedback engineers called most valuable was not the same as the feedback they said had most impact; survey respondents valued feedback from experienced engineers most but said a manager's feedback would affect them more. The newer and much larger study is Liu 2026, which uses GitHub code reviews and measured output instead of self-reports. It finds that toxic comments cut later output, respectful criticism does much less harm, positive comments raise later code quality and retention, and specific or actionable comments bring more revision of the reviewed work but lower quality in the next work.

**Key figures**

- **Sach and petre 2012:** 16 software engineers (people), scenario-based study. Motivation and productivity were linked in 'just 20%' of positive feedback scenarios (abstract).
- **Liu 2026 data:** Full sample: 525,841 GitHub teams, 46,159,639 cases (pull requests), 203,692,177 messages, 364,889 reviewers, 2017 to 2023. Causal estimates use the automatic-assignment sample: 3,457 teams, 4,228,687 cases, 24,453,479 messages, 35,072 reviewers.
- **Liu 2026 toxic:** Over the next four weeks, 7.4 percentage points less likely to write any new code; 42.9% fewer lines among those who did code; share of new lines accepted down 9.1 points (13%). Only 0.21% of messages are toxic.
- **Liu 2026 respectful criticism:** No statistically significant effect on code quantity; a negative but smaller effect on quality.
- **Liu 2026 positive:** Share of new lines accepted up 4.4 points (6.35%); probability of changing employer within a year down 8 points; no detectable change in quantity.
- **Liu 2026 constructive:** Constructive means specific or actionable. 49.18% more lines rewritten on the reviewed case; 4.6 points less likely to write new code in the next four weeks; share of later code accepted down 10.39%. The largest quality gain came from positive feedback that was not constructive.
- **Liu 2026 reviewer differences:** Feedback quantity and text predict about 22% of out-of-sample variation in reviewer value-added. This is a prediction result, not a share of performance caused by feedback.
- **Emanuel harrington pallais 2026:** Sitting near teammates raised coding feedback by 18.3% and improved code quality, while experienced engineers wrote less code (abstract). This is about the amount of feedback, not its wording.
- **Sach 2013 scenarios:** Figure 6.2, p. 132, and p. 139. 16 engineers' answers to hypothetical scenarios. Positive scenarios affected job satisfaction in 89% of answers, motivation in 64% (41 of 64) and behaviour in 22%. Negative scenarios affected behaviour in 73%, motivation in 40% (19 of 48) and job satisfaction in 31%. The percentages count answers, not people. Where motivation was affected, productivity was too in 20% (8 of 41) of positive and 47% (9 of 19) of negative answers.
- **Sach 2013 diary:** p. 122-123. 76 reported pieces of feedback: 48 positive, 14 negative, 13 neutral (these sum to 75, as printed). 47 of 76 had a positive impact. Fewer than 40% of end-of-day summaries said feedback had affected how the person felt by then. For some engineers repeated praise became boring or lost its value.
- **Sach 2013 value vs impact:** p. 224. Survey respondents valued feedback from experienced or senior engineers most, but said feedback from a line or senior manager would affect them more. Sach suggests this is because managers influence pay, role and progression, and offers it as an interpretation.

**Exact quotes**

- Sach 2013, abstract: 'positive feedback typically increased the engineers' job satisfaction, and that negative feedback typically led to a change in their behaviour.'
- Sach 2013, abstract: 'the feedback software engineers report as the most valuable is not the same as feedback reported as having the most impact.'
- Sach and Petre 2012, abstract: 'Motivation and productivity were found to be linked in just 20% of positive feedback scenarios.'
- Liu 2026, p. 3: 'The harm is specific to toxicity rather than to criticism.'
- Liu 2026, p. 3: 'The benefit of positive feedback does not depend on specific or actionable information.'
- Liu 2026, p. 26: 'Distinguishing criticism of the work from toxicity toward the worker is particularly important.'
- Liu 2026, p. 2, footnote 3: '"What's wrong with you to write such bad code?" is classified as toxic, whereas "This is bad code" is classified as non-toxic criticism.'
- Liu 2026, section 3.1.1: feedback counts as toxic if it contains insults, profanity, aggression or discriminatory language (paraphrase).

### Evidence

**Method and sample**

- **Sach 2013:** Four studies. Preliminary interviews: 3 people (p. 41). Workplace study at Red Gate, Cambridge, 2011: 24 interviewed, 15 of them kept the diary (p. 85). Scenario study: 16 engineers at Red Gate, 12 of whom had been in the earlier study (p. 130). Online survey: 157 participants, recruited through conferences, a BCS mailing list, Open University forums and word of mouth (p. 156, 158).
- **Liu 2026:** Observational data from public GitHub organisation repositories. Reviewers assigned by preset team rules, with each reviewer's tendency towards a feedback type used as an instrument. Language models labelled each message as toxic, positive and constructive, or not.
- **Neves de souza 2024:** Two surveys of remote developers in iSys, DOI 10.5753/isys.2024.3820: a small first survey (about 11 people, inferred from 'eight respondents, 72%') and 29 developers from a single team.
- **Alami 2025:** Interviews with 20 software engineers about code review feedback, 15 of whom took part in a second phase. arXiv 2512.05309, preprint.
- **Ribeiro 2023:** Master's dissertation (UFPE, Brazil): literature review, interviews with 10 leaders and a survey of 83 remote team members about feedback practice.
- **Rahmanova 2022:** Master's thesis (FAU Erlangen-Nuremberg): literature review plus 13 existing practitioner interviews, 8 of which touched on positive feedback.

**Feedback type**

Sach: any workplace feedback, across sources and media, reported by the recipient or presented in scenarios; not written appraisals specifically. Liu: written code review comments. None of these studies tests a manager's written performance review.

**Feedback direction**

Both, with different results. Sach: positive goes with satisfaction, negative with behaviour change. Liu: positive raises later quality and retention; respectful criticism has little effect on output; toxic comments do clear harm.

**Outcome measured**

Sach: self-reported or anticipated job satisfaction, behaviour, motivation and perceived value, not measured performance. Liu: lines of code, share of code accepted without revision, and job changes from LinkedIn histories.

**Causal or associational**

Sach: self-report, so it shows how engineers describe the effect of feedback, not cause ('Our study suggests' in the 2012 abstract). Liu claims causal effects from quasi-random reviewer assignment with an instrumental variable; the reviewer value-added and career results are descriptive or predictive.

**Limitations**

Sach: the thesis calls its results indicative and not strictly representative (p. 234). The two workplace studies come from one company, 12 of the 16 scenario participants had been in the earlier study, the scenario answers are hypothetical, and only 14 diary entries were negative. All self-reported and more than ten years old. 'Changed behaviour' does not mean improved performance. Liu: working paper; public GitHub teams that assign reviewers automatically are larger and more active than others; feedback given off GitHub is not seen; toxicity follows one fixed classifier; accepted lines are a partial measure of quality; reviewers are treated as managers in function only. Liu also says the outcomes do not establish whether the extra revision is worth its cost overall. No study found compares specific with vague feedback in a manager's review of an engineer.

**Counter evidence**

Liu cuts against a simple 'be specific' rule: the gain from praise did not need specific content, and specific or actionable comments were followed by lower acceptance of later code. That measures short code review comments over four weeks, where 'positive' is often 'Looks good to me', so it does not show that specific praise fails in a review. Alami et al. point the other way on preference: engineers reported 'a potentially higher tendency to adopt' LLM-written review comments that were clear, concise, neutral in tone and actionable (abstract; 20 people). Sach's own finding is a warning about relying on what engineers say they value.

### Relevance

**Bearing on the claim**

- **Specific praise:** Sach supports praise as good for satisfaction. The parts read do not test specificity, though they do report that repeated praise can lose its value. Liu supports praise but contradicts the idea that it has to be specific.
- **Selective criticism:** Indirect support only. Negative feedback is what engineers say changes their behaviour, so leaving it out has a cost. Liu suggests that respectful criticism is mostly safe and that extra correction can draw effort from the next work. Neither tests how many faults to raise.
- **Giving a reason:** Not tested in any of these sources.

**Applies to software teams**

Yes, directly: all participants are software engineers or developers. What has to be carried over is the setting, from everyday feedback and code review to a written performance review.

**Manager implication**

Do not expect praise and criticism to do the same job. Praise mostly supports satisfaction and staying; criticism is what engineers report acting on. Keep criticism on the work and respectful in tone. Do not judge a review only by whether the engineer says it was valuable, because valued and influential feedback were different in Sach's studies. How the engineer sees you, and the medium you use, also affects how it lands.

### Sources

**Urls**

- https://doi.org/10.21954/ou.ro.000098d5
- https://oro.open.ac.uk/39125
- https://core.ac.uk/download/82977691.pdf
- https://doi.org/10.1109/CHASE.2012.6223008
- https://jinciliu.github.io/files/JC_Feedback.pdf
- https://doi.org/10.1093/qje/qjag027
- https://journals-sol.sbc.org.br/index.php/isys/article/download/3820/3020/24043
- https://arxiv.org/abs/2512.05309
- https://repositorio.ufpe.br/bitstream/123456789/52438/1/DISSERTA%c3%87%c3%83O%20Ana%20Beatriz%20Cavalcanti%20Ribeiro.pdf
- https://oss.cs.fau.de/wp-content/uploads/2022/12/rahmanova_2022.pdf

**Access status**

- Sach 2013 thesis: full PDF opened in the browser. Read the abstract, acknowledgments, contents, participant sections of all four studies, summaries of the diary and scenario studies, the start of the survey summary, section 9.3, the recommendations (9.5) and most of the limitations (9.6). The rest was not read.
- Sach and Petre 2012: abstract only (OpenAlex).
- Liu 2026: PDF opened; read the abstract, introduction, feedback measures, main results, conclusion and Table 1. Remaining sections and appendices searched, not read in full.
- Emanuel, Harrington and Pallais 2026 (Quarterly Journal of Economics DOI): abstract only (OpenAlex).
- Neves de Souza et al. 2024: PDF opened; read in part.
- Alami et al. 2025: PDF opened; abstract and parts of the method read.
- Ribeiro 2023: abstract only (OpenAlex).
- Rahmanova 2022: PDF opened; read the abstract and the passages citing Sach. Its percentages for Sach (89%, 64%) were confirmed in the thesis.

## 4. Goodman and Wood feedback specificity and learning

### Basic info

**Name**

Goodman and Wood research line on feedback specificity: (A) 'Feedback specificity, exploration, and learning' (2004); (B) 'Feedback specificity, learning opportunities, and learning' (2004); (C) 'Feedback specificity, information processing, and transfer of training' (2011)

**Authors**

A: Jodi S. Goodman (Management, University of Connecticut), Robert E. Wood (Australian Graduate School of Management, UNSW), Margaretha Hendrickx (Binghamton University, SUNY). B: Goodman and Wood, same affiliations. C: Goodman (Connecticut), Wood (Melbourne Business School), Zheng Chen (University of South Florida St. Petersburg).

**Date and venue**

A: Journal of Applied Psychology 89(2), 248-262, April 2004, doi:10.1037/0021-9010.89.2.248. B: Journal of Applied Psychology 89(5), 809-821, October 2004, doi:10.1037/0021-9010.89.5.809. C: Organizational Behavior and Human Decision Processes 115(2), 253-267, July 2011, doi:10.1016/j.obhdp.2011.01.001.

**Source type**

Three peer-reviewed laboratory studies. Supporting source: an independent doctoral dissertation (Yoder, Ohio University, 2009) that reran the design.

### Claim

**Summary**

People learned to run a simulated furniture workshop while receiving more or less specific feedback on their decisions. More specific feedback raised performance during practice, but the advantage did not last over time or when the task was modified, and it reduced exploration (A). What people learned differed: specific feedback helped them learn how to respond to good performance and hurt their learning of how to respond to poor performance (B). The later study adds a mechanism: specific feedback cut trainees' explicit information processing and changed which task conditions they met, with less-specific feedback giving more exposure to the challenging parts (C). IMPORTANT: in B, 'good' and 'poor' performance refer to states of the task (per Yoder's account, simulated workers performing well or badly, which call for different management decisions). The finding is not that specific praise helps and specific criticism hurts. The outline's shorthand, 'helps people learn from good performance', is easy to misread that way.

**Key figures**

From the abstracts: C used 48 trainees. The abstracts of A and B give no sample sizes or effect sizes, and none are reported here. From the independent near-replication (Yoder 2009; 104 students trained, 98 returned two days later): training performance was higher with high than low task-feedback specificity (d = 1.60, p < .05; M = -.61 vs -16.50, percentage of hours above or below standard); overall near-transfer performance did not differ significantly (M = -18.64 high vs -16.31 low, p > .05); specificity x rule-type interaction F(1,94) = 26.65, p < .001, eta squared = .22; correct use of poor-performance rules was lower with high specificity (.32 vs .41, d = .83; the text prints 'p > .05' while calling the difference significant, apparently a typo); correct use of good-performance rules was higher with high specificity (.46 vs .37, d = .56, p < .05). These are Yoder's figures, not Goodman and Wood's.

**Exact quotes**

- A, abstract: "increasing the specificity of feedback positively affected practice performance, but its benefits did not endure over time or modification of the task."
- A, abstract: "those who received feedback of varying specificity may have learned through different but equally beneficial mechanisms."
- B, abstract: "More specific feedback was beneficial for learning how to respond to good performance and detrimental for learning how to respond to poor performance."
- C, abstract: "Those who received less specific feedback relied more heavily on explicit information processing and had more exposure to the challenging aspects of the task than those who received more specific feedback"

### Evidence

**Method and sample**

A and B are described by their authors as transfer experiments: practice with feedback, then later performance. Yoder's dissertation, a secondary account, says both used the Furniture Factory computer simulation, in which each participant manages several simulated employees, assigning jobs, goals, feedback and rewards. It says A had four levels of specificity (low: worker and factory performance only; moderate: also whether all decisions were correct; high and very high: also correctness of decisions about individual employees), with testing two days later, without the added feedback. C used the same simulation with concurrent verbal protocols (thinking aloud) from 48 trainees, so the count is people. Sample sizes and populations for A and B were not established because the full texts are paywalled.

**Feedback type**

Lab-task feedback: messages about the correctness of decisions in a computer simulation, varied by level of detail. Not a written review and not a comment from a real manager.

**Feedback direction**

Specificity was manipulated, not praise versus criticism. Results differ by the task condition being learned (responding to good versus poor performance), not by whether the feedback itself was positive or negative.

**Outcome measured**

Practice performance, exploration during practice, and later performance or learning on transfer trials, including learning of responses to good and poor performance (B); explicit information processing, exposure to task conditions and transfer (C). All task-based, not motivation or fairness.

**Causal or associational**

Experimental, so the effect of specificity on practice performance, exploration and learning can be read causally within the lab task. The mechanisms are weaker: B reports only partial mediation, for the good-performance result, and C tests a moderated mediation model with 48 people.

**Limitations**

Limits the authors state in their full texts were not seen. Others that matter: a short simulation, not months of real work; feedback was correctness information with no relationship, rating or pay attached; all three papers share a lead author and research programme, and at least A and C (and B, per Yoder) one task; C is small. The predicted overall learning penalty from specific feedback was not found in A according to Yoder, and A's own abstract says the mechanisms may be 'equally beneficial', so 'specific feedback harms learning' overstates it. Yoder also suggests the poor-performance deficit may come from specific feedback steering people away from poor conditions, and calls it an open empirical question whether it would persist if everyone had to practise both.

**Counter evidence**

Yoder (2009) independently reproduced the main pattern, including no overall transfer difference. Per Yoder, Bell and Kozlowski (2002) found the opposite on transfer: detailed adaptive guidance improved both training and a more complex generalisation task, tested immediately. Shute's 2007 review concludes that specific, clear feedback is 'a reasonable, general guideline' for conceptual and procedural learning, while noting it may depend on the learner and outcome. Field evidence is mixed: Casas-Arce, Lourenco and Martinez-Jerez (2017) found 800 insurance-repair professionals did best with detailed but infrequent (monthly) feedback. Lampe, Schaffer and Schaupp (2026), using e-commerce company data, report that more specific narrative feedback on strengths went with improvement, while more specificity on weaknesses could have negative performance consequences; they link the strengths result to MORE systematic exploration, whereas Goodman et al. found specificity reduced exploration.

### Relevance

**Bearing on the claim**

Specific praise: indirect and mixed. Specificity helped people learn what to do when things are going well, but praise was not tested. Selective criticism: indirect support at most. Too much detail can do the thinking for the learner and leave them less able to handle poor conditions, but the studies did not vary the number of criticisms. Giving a reason: not tested; the feedback, as Yoder describes it, said whether decisions were correct, not why. Overall it qualifies the blanket advice 'be as specific as possible' and should not be cited as proof of the praise/criticism asymmetry.

**Applies to software teams**

No. It has to be carried over from a management simulation in a lab; no software teams were involved.

**Manager implication**

Inference, not a tested recommendation: match detail to the goal. If someone needs to get a task right now, be specific. If they need to handle problems alone later, point to the problem and leave them some of the diagnosis, and make sure they get practice when things are going badly. Do not judge feedback only by the immediate improvement, since practice gains did not last.

### Sources

**Urls**

- https://doi.org/10.1037/0021-9010.89.2.248
- https://pubmed.ncbi.nlm.nih.gov/15065973/
- https://doi.org/10.1037/0021-9010.89.5.809
- https://pubmed.ncbi.nlm.nih.gov/15506862/
- https://doi.org/10.1016/j.obhdp.2011.01.001
- https://digitalcommons.usf.edu/fac_publications/736
- https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=ohiou1256155902&disposition=inline
- https://myweb.fsu.edu/vshute/pdf/shute%202007_f.pdf
- https://doi.org/10.2139/ssrn.3005990
- https://doi.org/10.1111/1911-3846.70067

**Access status**

Goodman, Wood and Hendrickx 2004: abstract only (PubMed). Goodman and Wood 2004: abstract only (PubMed). Goodman, Wood and Chen 2011: abstract only (USF repository, which confirms the full text is licensed). Yoder 2009 dissertation: full text open; relevant sections read (literature review of these studies, method, near-transfer results, part of discussion), not cover to cover. It is the only source here for the design details of A and B. Shute 2007 ETS report: feedback specificity section read. Casas-Arce et al. 2017 and Lampe et al. 2026: abstracts only (via OpenAlex). Bell and Kozlowski 2002: not opened, reported via Yoder.

Left out as uncertain:

- funding_or_interest

## 5. How many points of criticism to raise at once

### Basic info

**Name**

How many points of criticism to raise at once (evidence review across several studies)

**Authors**

Closest direct study: James W. Smither (La Salle University) and Alan G. Walker. Supporting: Lampe, Schaffer and Schaupp; Meyer, Kay and French (General Electric); Humphrey-Murto et al.; Dalton and Spiller; Soman and Zhao; Emsley; Unsworth, Yeo and Beck. Cutting the other way: Wu and Schunn; Rahimi.

**Date and venue**

Smither and Walker, 'Are the Characteristics of Narrative Comments Related to Improvement in Multirater Feedback Ratings Over Time?', Journal of Applied Psychology 89(3), 575-581, June 2004, doi 10.1037/0021-9010.89.3.575. Others: Lampe et al., Contemporary Accounting Research, 20 July 2026, doi 10.1111/1911-3846.70067; Kay, Meyer and French, Journal of Applied Psychology 49(5), 311-317, 1965, doi 10.1037/h0022522; Meyer, Kay and French, 'Split Roles in Performance Appraisal', Harvard Business Review 43, 123-129, 1965; Humphrey-Murto et al., Teaching and Learning in Medicine 28(1), 52-60, 2016, doi 10.1080/10401334.2015.1107487; Dalton and Spiller, Journal of Consumer Research 39(3), 600-614, 2012, doi 10.1086/664500; Soman and Zhao, Journal of Marketing Research 48(6), 944-957, 2011, doi 10.1509/jmr.10.0250; Emsley, Journal of Managerial Psychology 18(4), 345-356, 2003, doi 10.1108/02683940310473091; Unsworth, Yeo and Beck, Journal of Organizational Behavior, 2014, doi 10.1002/job.1963; Wu and Schunn, American Educational Research Journal 58(3), 492-526, 2021, doi 10.3102/0002831220945266; Rahimi, Language Teaching Research, 2019, doi 10.1177/1362168819879182.

**Source type**

Mostly peer-reviewed studies plus one peer-reviewed review (Unsworth et al.). The 1965 HBR piece is a practitioner article reporting company research. No meta-analysis on the number of criticisms was found.

### Claim

**Summary**

No study found supports a specific number such as 'one or two'. What exists supports the direction (fewer), not the count. The closest direct evidence is Smither and Walker (2004): managers who got a small number of unfavorable, behavior- or task-focused comments improved more than other managers over a year, and those who got a large number declined more. The abstract does not say how many counted as small or large. The comments came from the managers' direct reports, not from a boss's review. Lampe et al. (2026) measured how specific the feedback on weaknesses was, not how many weaknesses were listed; 'too many behavioral changes at once' is their explanation of the result, worded as 'may', not something they are shown to have measured. General Electric research from the 1960s is reported as finding that more criticism in the appraisal interview went with worse later performance. Multiple-goal studies show that planning or pursuing several goals can be harder than one, but those are mostly consumer and lab tasks. 'One or two' is therefore a reasonable rule of thumb and should be presented as the writer's judgement.

**Key figures**

Smither and Walker 2004: 176 managers, upward feedback ratings over 1 year; effect sizes and the cut-offs for 'small' and 'large' are not in the abstract. Humphrey-Murto et al. 2016: internal medicine residents were given a mean of 16.3 feedback points in 2-minute spoken sessions during a clinical exam and recalled a mean of 2.61 straight afterwards (p < .001) and 1.96 a month later (difference between the two recall figures p = .06, Cohen's d = .70); recall accuracy 4.3 out of 9, then 3.5 out of 9; 18 residents (10 and 8 per group). This is recall, not improvement, and does not show that giving 2 points would work better. Kay, Meyer and French 1965: 92 manager-subordinate pairs, with improvement measured 12 weeks later, both per secondary summaries. Dalton and Spiller 2012: one goal compared with six in the first study; planning helped with one and not with six. Rahimi 2019: 78 language learners in four randomly assigned groups. Wu and Schunn 2021: 185 US high school students.

**Exact quotes**

- Smither and Walker 2004, abstract (PubMed 15161414): 'managers who received a small number of unfavorable, behavior/task-focused comments improved more than did other managers, whereas managers who received a large number of unfavorable, behavior/task-focused comments declined more than did other managers.'
- Lampe et al. 2026, abstract: 'employees who are confronted with many specific examples of undesirable behaviors may attempt too many behavioral changes at once, undermining learning and improvement.'
- Lampe et al. 2026, abstract: feedback should be 'more selective and richer in causal explanations when addressing weaknesses.'
- Humphrey-Murto et al. 2016, abstract: 'Residents recall very few feedback points immediately after the OSCE and 1 month later.'
- Emsley 2003, abstract: 'job-related tension and performance deteriorate as managers pursue multiple goals although the relationship seems to be non-linear.'
- Gallup Business Journal on the General Electric study (secondary, not the authors' words): 'The more criticism they heard, the more their actual performance declined after the appraisal.'
- Wu and Schunn 2021, abstract: 'both amount of received and provided feedback were associated with being more likely to make revisions.'

### Evidence

**Method and sample**

Smither and Walker: longitudinal field study; the unit is people (176 managers), with written comments counted per manager and classed as favorable or unfavorable and as behavior/task or trait focused. Lampe et al.: archival written reviews from one e-commerce company; sample to be taken from the separate research item. General Electric: field study of real appraisal interviews, 92 manager-subordinate pairs per secondary summaries. Humphrey-Murto: transcribed spoken feedback; residents were randomized to being asked for early recall or not, not to the amount of feedback. Dalton and Spiller: lab and field experiments that varied the number of goals and whether people planned. Soman and Zhao: studies of one versus several savings goals. Emsley: questionnaire data gathered in interviews with managers. Rahimi: random assignment to focused or comprehensive correction over a 15-week course. Wu and Schunn: correlational study of peer comments on writing in two US high schools.

**Feedback type**

Smither and Walker: written comments from direct reports in upward feedback. Lampe: written supervisor reviews. General Electric: spoken appraisal interview. Humphrey-Murto: spoken feedback after a clinical exam. Rahimi, Wu and Schunn: written comments on student writing. The goal studies involve no feedback.

**Feedback direction**

Smither and Walker covered both, and the small-versus-large pattern is reported for unfavorable behavior/task-focused comments. Lampe finds opposite patterns for strengths and weaknesses. General Electric's harmful effect is reported for criticism, with praise having little effect.

**Outcome measured**

Smither and Walker: change in upward feedback ratings after a year, which is a perception by direct reports and not output. Lampe: employee performance improvement. General Electric: improvement after the appraisal, plus defensiveness and attitudes. Humphrey-Murto: recall. Dalton and Spiller, Soman and Zhao: goal completion and saving. Emsley: job tension and performance from questionnaires. Rahimi: errors and writing quality. Wu and Schunn: revisions and writing growth.

**Causal or associational**

The workplace evidence on the amount of criticism is associational. Nobody is reported to have randomly assigned managers to give few or many criticisms. Weaker performers probably attract more criticism, so a decline after many comments may partly reflect who received them (our inference). The one-versus-many goal experiments are causal, but not about feedback.

**Limitations**

No study found tests one, two, three or more weaknesses against each other in a manager's review. Smither and Walker was available only as an abstract, so its thresholds, controls and effect sizes are unknown here, and it covers managers rated by direct reports. The General Electric criticism result comes from secondary accounts; HBR's site was offline on the day of research and the 1965 journal article has no public abstract. The recall study is very small. In Dalton and Spiller what failed with several goals was detailed planning, and Soman and Zhao say the advantage of a single goal shrinks when the goals are integrated or the behavior is easy. This was a web search, not a systematic review, so an unfound study is possible.

**Counter evidence**

More comments are not always worse. Wu and Schunn (2021), with 185 students, found that receiving more peer comments was associated with making more revisions, and the number of revisions predicted growth in writing ability (correlational). In Rahimi's experiment the results split: focused correction did better on the targeted errors and on writing quality, while comprehensive correction with revision did best on overall accuracy. Unsworth et al. note that holding several goals at once is normal at work, and conflict between goals matters, so several related criticisms may cost less than several competing ones. Dalton and Spiller found the penalty eased when several goals were framed as manageable. Smither et al. report that leaders with unfavorable feedback set more improvement goals than others six months later (cited in Smither, London and Reilly 2005). Raising few points also risks leaving a serious problem unsaid.

### Relevance

**Bearing on the claim**

Selective criticism: supports the direction, does not support a number. Smither and Walker is the best independent support and shows that a little specific, behavior-focused criticism goes with improvement, so it argues against saying nothing as well as against a long list. Specific praise: not tested here. Giving a reason: not tested here. Wording that the evidence allows: 'I found no study that says how many. The research says fewer; one or two is my number.' Wording it does not allow: 'research shows you should raise only one or two points'.

**Applies to software teams**

Has to be carried over. None of the studies on the amount of criticism is reported as covering software teams. The nearest software finding is Turzo and Bosu's study of code review in the OpenDev open source community, where a higher volume of comments in a file was associated with less useful comments. That is about comments on code, not on a person.

**Manager implication**

Pick the few weaknesses that matter most, describe the behavior and explain why it matters, then leave out the minor ones. Do not avoid criticism altogether. If several faults share a cause, name the cause as one point. Raise smaller things when they happen instead of saving them for the review. Ask the person to say back what they took from it, because recall of a long list is poor. Treat 'one or two' as a working limit, not a research finding.

### Sources

**Urls**

- https://pubmed.ncbi.nlm.nih.gov/15161414/
- https://doi.org/10.1037/0021-9010.89.3.575
- https://doi.org/10.1111/1911-3846.70067
- https://www.greatplacetowork.com/resources/blog/written-performance-feedback-research
- https://doi.org/10.1037/h0022522
- https://hbr.org/1965/01/split-roles-in-performance-appraisal
- https://news.gallup.com/businessjournal/730/scrap-your-performance-appraisal-system.aspx
- https://scite.ai/authors/herbert-h-meyer-2NKe4D
- https://doi.org/10.1080/10401334.2015.1107487
- https://doi.org/10.1086/664500
- https://www.eurekalert.org/news-releases/749027
- https://influenceatwork.com/?p=9453
- https://doi.org/10.1509/jmr.10.0250
- https://doi.org/10.1108/02683940310473091
- https://eprints.whiterose.ac.uk/id/eprint/92655/8/Unsworth%20Yeo%20Beck%202014.pdf
- https://sites.pitt.edu/~schunn/papers/Wu-Schunn-AERj2021-learning.pdf
- https://doi.org/10.1177/1362168819879182
- https://arxiv.org/abs/2302.11686
- https://leeds-faculty.colorado.edu/dahe7472/Smither%20performance.pdf

**Access status**

Abstract only: Smither and Walker 2004 (PubMed), Lampe et al. 2026, Humphrey-Murto 2016, Dalton and Spiller 2012 (plus press release and blog summary), Soman and Zhao 2011, Emsley 2003, Rahimi 2019. Full text opened, relevant parts read: Unsworth et al. 2014 (accepted manuscript), Wu and Schunn 2021, Turzo and Bosu, Smither, London and Reilly 2005. Secondary only: the General Electric criticism finding (Gallup article read; 92 pairs and 12 weeks from search snippets of scite.ai). Not accessed: HBR 1965 (site offline) and Kay et al. 1965 (no abstract). Great Place To Work article read in full.

Left out as uncertain:

- funding_or_interest

## 6. Kluger and DeNisi 1996 feedback interventions meta-analysis

### Basic info

**Name**

The Effects of Feedback Interventions on Performance: A Historical Review, a Meta-Analysis, and a Preliminary Feedback Intervention Theory

**Authors**

Avraham N. Kluger (School of Business Administration, The Hebrew University of Jerusalem) and Angelo DeNisi (School of Management and Labor Relations, Rutgers University)

**Date and venue**

1996, Psychological Bulletin, 119(2), 254-284. DOI 10.1037/0033-2909.119.2.254. The literature search was run in February 1992, so the evidence is older than the paper.

**Source type**

Peer-reviewed meta-analysis with a historical review and a proposed theory (Feedback Intervention Theory, FIT)

**Funding or interest**

Part-funded by the Rutgers University Research Council and the Recanati Fund of the School of Business Administration, Hebrew University. No commercial sponsor stated. The authors were also testing their own theory in the moderator analyses.

### Claim

**Summary**

Feedback helped performance on average, by about 0.4 of a standard deviation, but more than a third of the measured effects were negative. Whether the feedback was positive or negative did not reliably explain the difference. What mattered more was where the feedback pointed attention: feedback that kept people on the task (the correct solution, change since last time) did better, and feedback that pulled attention to the self (praise, discouraging messages, threats to self-esteem) did worse. The authors call the theory preliminary and say the moderators leave a large share of the variation unexplained.

**Key figures**

- 131 papers, 607 effect sizes, 12,652 participants, 23,663 observations; average 39 participants per effect (p. 258)
- Sample-weighted mean d = .41; over 38% of effects negative (p. 258). The abstract words this as 'over 1/3'. The unit is effect sizes, not studies, people or feedback conversations
- Observed variance .97 against expected sampling error variance .09 (p. 258)
- 91 effects came from one author's learned-helplessness experiments (Mikulincer), mean d = -.39. Without them the mean is .47 and 33% of effects are still negative (p. 258)
- After all exclusions (470 effects): mean d = .38, 32% negative (p. 273)
- 17 time-series field effects, reported separately, were all positive (quasi-d mean 1.69, which the authors say cannot be interpreted as a real d) (p. 258)
- Table 2 (p. 273), mean d with against without each feature, after exclusions: praise .09 (K = 80) vs .34 (358); discouraging feedback -.14 (49) vs .33 (388); correct solution .43 (114) vs .25 (197); change from previous trials ('velocity') .55 (50) vs .28 (380); verbal .23 (194) vs .37 (221); computer-delivered .41 (87) vs .23 (337); goal setting .51 (37) vs .30 (373)
- Table 2, top against bottom quartile: threat to self-esteem .08 (102) vs .47 (170); task complexity .03 (107) vs .55 (114). Complexity, computer delivery and goal setting only reached p < .05, short of the authors' .01 threshold, and they ask for extra caution
- Table 1 (p. 270): feedback sign correlated .24 with d in all data, .09 without the Mikulincer studies and -.01 after all exclusions. Written feedback was not a significant moderator (.09 in all data, .06 after exclusions)
- Laboratory share: Table 1 gives the lab-field variable (lab = 1, field = 0) a mean of .93 across 562 rated effects, so roughly 93% of rated effects were laboratory and 7% field. This percentage is read off the table mean; the authors do not state it in prose, and 'field' includes students in their normal setting as well as workers
- Workplace share by topic: Ekecrantz (2015) re-read the 131 studies and counted 32 (24%) on productivity, safety and satisfaction in the workplace. This counts studies, not effects, and a workplace topic does not guarantee a field setting

**Exact quotes**

- "FIs improved performance on average (d = .41) but that over 1/3 of the FIs decreased performance. This finding cannot be explained by sampling error, feedback sign, or existing theories." (Abstract, p. 254)
- "actions taken by (an) external agent(s) to provide information regarding some aspect(s) of one's task performance" (Definition, p. 255)
- "The weighted mean (weighted by sample size) of this distribution is 0.41, suggesting that, on average, FI has a moderate positive effect on performance. However, over 38% of the effects were negative" (Meta-analysis, p. 258)
- "both praise and FI designed to discourage were postulated to increase attention to meta-task processes and were found to attenuate FI effects" (Discussion, p. 275)
- "while a repeated negative FI can be detrimental to performance, it is not necessarily detrimental to performance" (Discussion, p. 277)
- "researchers and practitioners alike confuse their feelings that feedback is desirable with the question of whether FI benefits performance" (Contributions, p. 277)

### Evidence

**Method and sample**

Meta-analysis of controlled comparisons. About 3,000 papers and technical reports were considered and 131 (5%) qualified. To qualify, a study needed a feedback group not confounded with another treatment, a control or quasi-control group with no feedback, a measure of performance, at least 10 participants, and enough statistics to compute d. Simple before-and-after studies were excluded. Two graduate students rated each effect on the possible moderators. Mostly published English-language work; the authors estimate the included papers are 10-15% of the empirical literature. Participants were mostly laboratory participants, 'usually students' in the authors' description. Ekecrantz found the average age of the 131 studies was 27.7 years by 2007.

**Feedback type**

Any deliberate information from an outside agent about task performance: scores and knowledge of results, correct/incorrect signals, correct answers, praise, spoken, written, graphical and computer messages. Excluded: feedback people get from the task itself, personal remarks unrelated to the task, and feedback people sought out. It is not a study of written performance reviews. Mean ratings in Table 1 were .56 for verbal and .24 for written feedback.

**Feedback direction**

Both. Feedback sign was not a significant moderator once one author's learned-helplessness studies were removed. However, feedback designed to discourage did harm (d = -.14), and feedback designed to praise did little (d = .09).

**Outcome measured**

Task performance only, such as reading errors, memory, test scores, puzzles, motor tasks, reaction time, arithmetic, maintenance jobs and following regulations. Mostly objective measures; about 10% of rated effects used performance ratings (Table 1). Motivation, fairness and mood were not outcomes.

**Causal or associational**

The average effect rests on controlled comparisons (78% of effects rated as true randomised experiments, from the Table 1 mean), so it supports a causal reading for these tasks. The moderator findings compare across studies and are correlational. The authors say the moderators are not independent and 'call for caution', and that their theory has support only as an overall pattern.

**Limitations**

Stated by the authors: few well-controlled studies exist; effects are not independent (many per paper); one author's studies changed several moderator results; field time-series studies may be under-represented and look systematically more positive; low power for interactions; no reliability correction; the theory risks being unfalsifiable as it stands; attention, its key mechanism, was never measured. Only six effects concerned process feedback (how someone does the task), so that could not be tested. Others that matter here: very little workplace field data, a 1992 search cut-off, short simple tasks, and no coding of specificity, number of criticisms or explanations. 'A third were negative' counts effects below zero, not statistically significant harm, although the authors show sampling error cannot account for the spread.

**Counter evidence**

- No like-for-like workplace update was found: no later meta-analysis located here repeats the Kluger and DeNisi question (feedback against no feedback, on job performance) across workplaces and reports the share of negative effects. The search was not exhaustive. The nearest candidates follow.
- Sleiman et al. (2020, Journal of Organizational Behavior Management): 71 articles, 96 applications with workers in applied settings, 1998-2018, from four journals. Average Tau-U .78, described as large, among applications meeting design standards; 92.31% of 26 such applications showed a functional relation. Much more favourable, but Tau-U is not comparable with Cohen's d, and it covers behaviour-analytic interventions rather than annual reviews. Figures are from a search summary of the abstract; check before quoting.
- Smither, London and Reilly (2005, Personnel Psychology): 24 longitudinal studies of multisource (360-degree) feedback in organisations. Corrected mean improvement d = .15 from direct reports, .05 from peers, .15 from supervisors. Closer to workplace appraisal and much smaller than .41, but most studies had no control group and the outcome was later ratings.
- Cochrane review of audit and feedback to health professionals (Ivers et al., 2025): 292 studies; median absolute improvement in desired practice 2.7% (IQR 0.0 to 8.6), mean 6.2%. Real workplaces and controlled trials, but clinical practice data rather than a manager's comments.
- Hysong (2009) tested the theory on 19 randomised health care audit-and-feedback studies: d = .40. Correct-solution information (.78 vs .23) and written delivery (.49 vs .10) went with larger effects, verbal delivery (.10 vs .41) with smaller ones. Praise and discouragement could not be tested.
- Stajkovic and Luthans (2003, Personnel Psychology): 72 behavioural management studies in organisations, overall d = .47, with money, feedback and social recognition each having a significant effect on task performance. Recognition helping at work sits awkwardly with the weak praise result here. The feedback-only figure was not obtained.
- Wisniewski, Zierer and Hattie (2020): 435 education studies, d = .55 (.48 without outliers), 17% of effects negative; high-information feedback .99 against .24 for simple reinforcement or punishment. Sometimes presented as the update, but it covers education, not workplaces.
- Ekecrantz (2015) argues the 131 studies are too mixed to be cited as evidence on student learning. The same caution applies to citing them as evidence on management.

### Relevance

**Bearing on the claim**

Specific praise: qualifies. Praise was linked to weaker effects, but specific and general praise were not separated, so it does not test specific praise. It does suggest that praise aimed at the person is a poor bet. Selective criticism: indirect only. Discouraging and self-esteem-threatening feedback did worse, yet negative feedback as such was not reliably worse, so the paper gives no reason to avoid criticism and says nothing about how many points to raise. Giving a reason: not tested. The nearest finding is that supplying the correct solution went with larger effects, which is about showing what right looks like, not why.

**Applies to software teams**

Has to be carried over. No software team evidence was identified, little of the data is from workplaces, and the effect was close to zero for the most complex tasks (d = .03), a marginal result that is a warning for knowledge work.

**Manager implication**

Do not assume feedback helps because it was given. Keep comments on the work, say what better looks like, note change since last time, tie it to a goal, and avoid judgements of the person. Treat this as a reasonable inference from mainly laboratory evidence. Safe wording for the essay: 'In a 1996 review of 131 studies, mostly laboratory work, feedback improved performance on average, but more than a third of the effects were negative.' Avoid 'a third of feedback at work makes people worse' and 'a third of studies'.

### Sources

**Urls**

- https://doi.org/10.1037/0033-2909.119.2.254
- https://mrbartonmaths.com/resourcesnew/8.%20Research/Marking%20and%20Feedback/The%20effects%20of%20feedback%20interventions.pdf
- https://www.diva-portal.org/smash/get/diva2:1257137/FULLTEXT01.pdf
- https://leeds-faculty.colorado.edu/dahe7472/Smither%20performance.pdf
- https://www.frontiersin.org/articles/10.3389/fpsyg.2019.03087/full
- https://www.cochrane.org/evidence/CD000259_audit-and-feedback-effects-professional-practice
- https://pmc.ncbi.nlm.nih.gov/articles/PMC4170834
- https://digitalcommons.unl.edu/managementfacpub/167
- https://doi.org/10.1080/01608061.2020.1823300
- https://www.cipd.org/globalassets/media/knowledge/knowledge-hub/evidence-reviews/performance-feedback-scientific-summary_tcm18-111387.pdf

**Access status**

- Kluger and DeNisi 1996: full text obtained from a third-party copy (mrbartonmaths.com). Read the definition, meta-analysis, method, results, discussion, limitations and implications, and checked Tables 1 and 2 on the page images; the historical and theory sections were only partly read. The DOI page was not opened. Cite the DOI, not the copy.
- Ekecrantz 2015 (Utbildning & Larande, 9(2)): full text obtained, relevant sections read
- Smither et al. 2005: full text obtained, abstract and overall results read
- Wisniewski et al. 2020: open-access full text obtained, results read
- Cochrane CD000259 (2025): abstract on the Cochrane page, read through an automated page summary
- Hysong 2009: open-access article, read through an automated page summary; check figures before quoting
- Stajkovic and Luthans 2003: abstract only; full-text downloads failed
- Sleiman et al. 2020: search summary of the abstract only; the publisher blocked access
- CIPD/CEBMa 2022 evidence review: findings section read. It relies on Kluger and DeNisi for the overall average effect and offers no newer workplace estimate

## 7. Lampe Schaffer and Schaupp 2026 From Words to Actions

### Basic info

**Name**

Lampe, Schäffer and Schaupp 2026, From Words to Actions: The Impact of Specificity and Causality in Narrative Feedback on Employee Performance Improvement

**Authors**

Jan Lampe (ESSEC Business School, France), Utz Schäffer (WHU - Otto Beisheim School of Management, Germany), Daniel Schaupp (WU Vienna, Austria). The HBR article is by Lampe and Schaupp only, according to search results.

**Date and venue**

Contemporary Accounting Research 43(3), pp. 1777-1803. Published online 20 July 2026, print September 2026; received 21 January 2025, accepted 7 June 2026. DOI 10.1111/1911-3846.70067. Earlier versions: SSRN 3825100 (posted April 2021, first titled 'The Performance Effects of Narrative Feedback') and Chapter C of Lampe's WHU dissertation (published 25 August 2023, DOI 10.70897/whu.dis.0100). HBR article: 'Research: Feedback Can Backfire When It's Too Specific', 16 December 2026.

**Source type**

Peer-reviewed field study using archival company data. The published article has now been read for method, results, robustness checks and conclusion. An earlier dissertation version was read separately. HBR is a practitioner article by two of the authors.

**Funding or interest**

Acknowledgments of the published article: the collaborating company gave access to proprietary data and discussed the setting. 'Open Access funding provided by Wirtschaftsuniversitat Wien.' No other funder is named there.

### Claim

**Summary**

At one European e-commerce company, employees whose written review was more specific about their strengths were more likely to move up in their peer group the next year. Employees whose review was more specific about their weaknesses were less likely to. Criticism that used more causal wording (explaining why) went with improvement. The authors' explanation is that many concrete examples of undesirable behaviour push people to change too much at once. They did not observe that directly. Their advice is to be specific about strengths, and more selective and more explanatory about weaknesses.

**Key figures**

- All figures here are from the PUBLISHED article unless marked [2023] (dissertation version, N = 1,720).
- Table 3, column 4 (1,702 observations), logit coefficients with standard errors: specificity on strengths 0.086 (0.032), p<0.01; specificity on weaknesses -0.069 (0.033), p<0.05; causal language on strengths -0.061 (0.040), not significant; causal language on weaknesses 0.078 (0.037), p<0.05.
- Our conversion to odds ratios: 1.09, 0.93, 0.94 (not significant) and 1.08. One unit is one more named entity per 100 words, or one more percentage point of causal words.
- Longer weaknesses sections also went with lower odds of improving: -0.185 on log word count (0.080), p<0.05. This was a control variable, not a hypothesis.
- Table 6 predicted probability of improving: 0.551 with high specificity on strengths and low on weaknesses, against 0.380 with the reverse. The ratio is 1.45, which matches HBR's 'about 45% more likely'. High and low are top and bottom thirds. Medium on both gives 0.537, almost as good as the best cell.
- Averages: strengths section 254 words, weaknesses 181 (from mean log length). 47.0% of employees improved their relative rank.
- Pseudo R-squared rose from 0.191 (controls only) to 0.198 with all four language measures, so wording explains little of the variation.
- Demographically similar supervisor: marginal effect of causal language on weaknesses 0.028 (p<0.01). Dissimilar supervisor: -0.004 (p=0.806). The interactions themselves are significant only at p<0.1.
- [2023] Below/above-expectations rating had no significant effect on improvement once starting percentile was controlled for.

**Exact quotes**

- 'neither specificity nor causality is always beneficial; instead, their effects depend on whether the feedback refers to strengths or weaknesses' (published abstract, 2026)
- 'employees who are confronted with many specific examples of undesirable behaviors may attempt too many behavioral changes at once, undermining learning and improvement' (published abstract, 2026)
- 'narrative feedback should be specific when describing strengths, but more selective and richer in causal explanations when addressing weaknesses' (published abstract, 2026)
- 'Within feedback on weaknesses, what you should be aiming for is not specificity because nobody likes a long, detailed list of all the things you did wrong' (Lampe, Great Place To Work, 21 December 2026)
- 'Being able to causally understand the feedback and acting upon it based on the explanations that you give really depends on the relationship with your supervisor.' (Lampe, same interview)
- 'They caution against the uniform use of language specificity as it can help or harm performance development depending on whether it is used in narrative feedback on strengths or weaknesses.' (published article, section 5)
- 'we cannot observe informal feedback or feedback-related interactions between supervisors and employees' (published article, section 5)

### Evidence

**Method and sample**

PUBLISHED ARTICLE: final sample 1,718 employees with complete 2017 and 2018 data, about 4,400 double-spaced pages of feedback by 538 supervisors. Logit with job function fixed effects and standard errors clustered by supervisor. DETAIL FROM THE 2023 VERSION: Regression on archival appraisal data from one European e-commerce firm with several billion euros in revenue, covering the 2017 and 2018 cycles. Each employee is rated 1 to 6 by about seven colleagues on four dimensions (Execution, Teamwork, Growth, Entrepreneurship). The supervisor then writes a memo with separate strengths and weaknesses sections. Analysis is logit with supervisor-clustered standard errors, function fixed effects, and controls for starting percentile, rating group, text length, sentiment, promotion, level, tenure, gender, supervisor similarity and number of reports. COUNTS SETTLED: 5,268 employees were subject to evaluation in 2017. After exclusions (missing data, 876 with feedback containing German, 412 leavers) 1,720 remained, one observation per employee. The '5,000' in the Great Place To Work piece therefore almost certainly refers to the starting population (our inference), and about 1,718 employees is the analysed sample. SPECIFICITY was measured by software (spaCy named entity recognition) as names, projects, business units, places and dates per 100 words. CAUSALITY was the percentage of words in the LIWC causal dictionary, such as 'because', 'change' and 'enable'. Checked against human ratings of 20 memos by 36 people: correlations 0.52 and 0.51.

**Feedback type**

Written annual review: a memo from the supervisor, also discussed in a meeting. Not spoken, peer or code review feedback.

**Feedback direction**

Both, measured in separate sections, and results differ. Specificity: helps for strengths, hurts for weaknesses. Causal language: helps for weaknesses, no significant average effect for strengths.

**Outcome measured**

Performance as judged by colleagues: whether the employee's percentile rank in their comparison group (same level and department, average multi-source rating) was higher in 2018 than in 2017. A yes/no measure in the main analysis. Not output, learning, motivation or fairness.

**Causal or associational**

Associational. Observational data with controls, no random assignment. The abstract says employees 'are more likely to improve' and 'can have negative performance consequences'; its account of why is offered as 'consistent with' the data. Note that 'causality' in the title means causal wording in the feedback, not causal proof.

**Limitations**

STATED (published, section 5): feedback was already split into strengths and weaknesses; only a one-year horizon; monetary incentives were constant; informal feedback was not observed. ALSO STATED IN THE 2023 VERSION: one complex work environment with flat hierarchies and young, short-tenure staff, so effects may differ elsewhere; the influence of bonuses cannot be fully separated; employees' psychological traits are not controlled; informal feedback and conversations are not observed. OTHERS THAT MATTER: (1) The specificity measure counts names, projects and dates. It does not count faults. The study does not test how many weaknesses to raise, so 'be selective' is the authors' inference and gives no number. (2) Supervisors may write in more detail when problems are more serious, which controls may not remove. (3) The outcome is relative rank, so not everyone can improve. (4) About two thirds of the starting population was dropped, though the authors report no systematic differences except a 2.9 point fall in the share of women. (5) The causal word list includes words such as 'change' and 'enable', so it is a proxy for explanation.

**Counter evidence**

PUBLISHED: the harm from specific criticism is the least stable result. It loses significance (p = 0.22) when the outcome is absolute rather than relative improvement. It holds in tobit models of the size of change and when the top and bottom 10% are excluded. The other main results hold in all of these checks. A separate test found that naming concrete entities and events drove the specificity effects, not references to behaviours. 2023 VERSION: The weakness-specificity result is the least stable of the three headline findings in the 2023 version. It was not supported when the yes/no outcome was switched to an above-median gain in absolute rating, nor when extra supervisor controls were added (about 200 fewer observations). It did hold when only middle-rated employees were included and in models of the size of change, in both percentile and absolute rating. Strengths specificity and causal language on weaknesses held in all these checks. The benefits also appeared only among employees who had rated themselves higher than colleagues did; the harm from specific criticism appeared in both groups. Secondary reports disagree on shape: an Edthena article says 'moderately specific feedback on weaknesses helped, but highly specific feedback on weaknesses hurt', which the abstract does not state and the 2023 version does not test. Great Place To Work says detailed criticism 'did not correlate to improved performance', which is weaker than saying it harmed. It also says length made no difference, while the 2023 version found longer weakness sections went with lower odds of improving.

### Relevance

**Bearing on the claim**

SPECIFIC PRAISE: supports, and is the sturdiest result with the reason-giving one. SELECTIVE CRITICISM: supports with care. More named detail in criticism went with less improvement, but the number of faults was not measured, so it cannot back 'one or two'. Longer weaknesses sections also went with less improvement, which fits 'say less', but length is not a count of faults. GIVING A REASON: supports for weaknesses, but in the published version only where supervisor and employee were demographically similar (at least two of: same expatriate status, same gender, within five years of age). For strengths there was no average effect, and a negative one with dissimilar supervisors or those with the most direct reports. SUPERVISOR CREDIBILITY: demographic similarity is the authors' stand-in for credibility, which was not measured directly. The 2023 version found no significant effect; the published one finds it for causal language and not for specificity.

**Applies to software teams**

Has to be carried over. The sample is white-collar staff across functions at an online retailer. No result for engineers or technical teams was found, and it does not cover code review.

**Manager implication**

Name the project, date or event when describing what went well. When describing a weakness, spend the words on why it was a problem and not on a catalogue of incidents. This is not a licence to be vague: the study does not show that vague criticism works, and it does not say how many faults to raise. Managers with many direct reports may have less effect through written reviews.

### Sources

**Urls**

- https://doi.org/10.1111/1911-3846.70067
- https://opus4.kobv.de/opus4-whu/files/1025/Lampe_Jan_Hendrik_Diss_WHU_2023.pdf
- https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3825100
- https://hbr.org/2026/12/research-feedback-can-backfire-when-its-too-specific
- https://www.janlampe.com/project/nf/
- https://danielschaupp.com/publication/pub7/
- https://www.greatplacetowork.com/resources/blog/written-performance-feedback-research
- https://www.edthena.com/ai-teacher-feedback/

**Access status**

- Published article (Wiley, open access): read in Lee's browser on 28 December 2026. Method, results, robustness checks, conclusion and acknowledgments read. The theory section, part of 4.4 and 4.5, the endnotes and Appendix S1 were not read.
- 2023 dissertation, Chapter C (pp. 50-91): introduction, research design, results, robustness checks and conclusion read; the literature review and hypothesis section only in part.
- SSRN 3825100: page returned 403; abstract only, via Crossref.
- HBR article: not read. The site was offline on 28 December 2026 (notice of a security incident). Search snippets only.
- Lampe and Schaupp project pages: read through a summarising tool.
- Great Place To Work interview, 21 December 2026: read in full (secondary report).
- Edthena article: relevant passages read (secondary report).

## 8. Loftus and Tanlu causal language in feedback

### Basic info

**Name**

Loftus and Tanlu, 'Because of "Because": Examining the Use of Causal Language in Relative Performance Feedback'

**Authors**

Serena Loftus (Tulane University) and Lloyd J. Tanlu (Northeastern University at publication; Washington and Lee University by the authors' 2021 article).

**Date and venue**

The Accounting Review, vol. 93, no. 2, March 2018, pp. 277-297 (Crossref online date 1 June 2017). DOI 10.2308/accr-51830. Working paper: SSRN 2482799 (2014), DOI 10.2139/ssrn.2482799.

**Source type**

Peer-reviewed laboratory experiment. The authors also wrote two practitioner summaries.

### Claim

**Summary**

People did a word-unscrambling task, were told how they compared with others, then did more rounds. Some got feedback worded with causal language ('the reason why... is because'); others got the same information without it. Among those who started low and got negative feedback, causal wording led to more improvement. Among those who started high and got positive feedback, causal wording led to less improvement. The authors' explanation is that causal language helps people make sense of the feedback, which is useful when they are behind and possibly distracting when they are already doing well.

**Key figures**

Participants: 108 undergraduate business students at a large public state university (CIPD evidence table; the authors' 2021 article also says 108). An undated Tulane magazine piece by Loftus says 111; the reason for the difference is not known. Effect sizes as listed in the CIPD 2022 evidence table: low performers, d = 0.27, 95% CI -0.26 to 0.80; high performers, d = 1.18, 95% CI 0.34 to 2.01. So the benefit for low performers is small and its interval includes zero, while the harm for high performers is large but imprecise. CIPD notes 'Not all effect sizes were reported'. It is not clear whether CIPD took these figures from the paper or calculated them, and the paper's own means, test statistics and p-values were not seen. Do not present d = 0.27 as the authors' own figure.

**Exact quotes**

- 'the high use of causal language in the resulting negative performance feedback leads to a greater improvement in subsequent performance, compared to low use of causal language' (The Accounting Review, abstract)
- 'when initial relative performance is high, greater use of causal language in delivering positive feedback results in a smaller improvement in performance' (The Accounting Review, abstract)
- Causal wording: 'The reason why your result is lower than the median is because you generated less words than other participants' (authors, Strategic Finance, February 2021)
- Non-causal wording: 'Your score is lower than the median. You generated less words than other participants' (authors, Strategic Finance, February 2021)
- 'we found no evidence that causal language improved the performance of high performers' (authors, Strategic Finance, February 2021)
- 'The use of causal language alone can't save a flawed performance management system and its benefits are dependent on the quality of the feedback provided' (Loftus, Freeman Business magazine)

### Evidence

**Method and sample**

2x2 between-subjects laboratory experiment: causal language (high or low) by feedback valence (negative or positive). 108 people, undergraduate business students at a large public state university. They completed several rounds of word unscrambling, received feedback relative to other participants, then completed more rounds. Causal wording was varied by the researchers. Valence was not randomly assigned: it followed from each person's actual performance. The count is of people, so each of the four cells averages about 27 (our arithmetic; actual cell sizes not seen). Pay and session details were not seen.

**Feedback type**

Lab-task feedback: a short scripted message on performance relative to other participants. Not a manager's review.

**Feedback direction**

Both, with opposite results: causal wording helped with negative feedback and reduced improvement with positive feedback. Each person received only one direction.

**Outcome measured**

Change in performance on the word-unscrambling task after feedback. The 2014 working-paper abstract also reports affect (mood): better with causal wording in negative feedback, no significant effect in positive feedback. The published abstract does not mention affect.

**Causal or associational**

Causal for the wording, since it was manipulated. The comparison between low and high performers is not randomised, and the authors say they cannot rule out that the two groups interpret feedback differently.

**Limitations**

Stated by the authors (Strategic Finance, 2021): valence was tied to actual performance, so low and high performers may simply read feedback differently; results may not generalise to tasks that do not need word-unscrambling skills or that need a lot of creativity; the study cannot say what happens when employees get used to a manager's style. Other limits: students, one session, a small sample, and an imprecise effect for low performers. The manipulation is also narrow. Both groups got the same facts, and the 'reason' only linked the score to the output ('because you generated less words'). It did not explain why the work was weak, why it mattered or how to improve. High performers also had less room to improve, as the authors note.

**Counter evidence**

Within the study: the CIPD table's interval for low performers (-0.26 to 0.80) includes zero, so the evidence for the helpful half is weaker than the abstract sounds, and causal wording appeared to hurt high performers. No direct replication was found. Lampe, Schaffer and Schaupp (2026) offer a field parallel: their abstract reports that employees were more likely to improve when feedback on weaknesses used more causal language. That study used company data, not an experiment on wording. CIPD (2022, Finding 13) repeats the Loftus and Tanlu result and grades it level A, which reflects the randomised design, not the size or certainty of the effect.

### Relevance

**Bearing on the claim**

Specific praise: not tested; it only shows that adding causal wording to praise did not help and may have hurt. Selective criticism: not tested; the number of faults was not varied. Giving a reason: qualified support, for negative feedback only. It tests causal phrasing around the same facts, not whether a fuller explanation helps, so it should not be cited as proof that explaining why a fault matters improves performance.

**Applies to software teams**

Has to be carried over. Students unscrambling words in a lab; no software teams, managers or real reviews. The authors themselves caution about highly creative tasks.

**Manager implication**

When writing criticism, connect the judgement to its cause explicitly ('X happened because Y') instead of leaving two separate statements for the reader to join. The authors suggest avoiding causal language in positive feedback. That is a stretch from one lab task, so treat it as a reason not to over-explain praise, not as a rule. The wording cannot rescue poor feedback.

### Sources

**Urls**

- https://doi.org/10.2308/accr-51830
- https://doi.org/10.2139/ssrn.2482799
- https://prodcm.sfmagazine.com/articles/2021/february/causal-language-and-effective-performance-evaluations
- https://freemanmag.tulane.edu/?p=8773
- https://www.cipd.org/globalassets/media/knowledge/knowledge-hub/evidence-reviews/performance-feedback-scientific-summary_tcm18-111387.pdf
- https://doi.org/10.1111/1911-3846.70067

**Access status**

- The Accounting Review paper: abstract only (Crossref record). Full text not read; no authorised open copy was found.
- SSRN working paper 2482799: abstract only (Crossref record); SSRN page returned 403.
- Strategic Finance, February 2021, by the authors: read in full. The public www.sfmagazine.com address now redirects away; the text was read on the publisher's prodcm host.
- Freeman Business magazine (Tulane), by Loftus: read in full.
- CIPD, Performance feedback: scientific summary, September 2022: secondary report; read Finding 13 (causal language) and the appendix table row on p. 27, not the whole report.
- Lampe, Schaffer and Schaupp 2026: abstract only (Crossref record).

Left out as uncertain:

- funding_or_interest

## 9. Narrative comments in performance appraisal

### Basic info

**Name**

Narrative comments in performance appraisal (a body of research, not one study)

**Authors**

Main items: Kevin Doyle (PhD thesis, University of Western Ontario, supervisor Richard D. Goffin); Joonyoung Kim (University of Missouri), Emily M. Zitek (Cornell University) and Caitlin M. Stroup (PricewaterhouseCoopers). Added because they bear more directly on the essay: James W. Smither (La Salle University) and Alan G. Walker; Emily M. David; Andrew B. Speer; Stephane Brutus; Kyle M. Stubbs (University of Massachusetts Amherst). CORRECTION TO THE OUTLINE: core.ac.uk 215384677 is Doyle's thesis itself, not a separate research review. The two outline entries are one source.

**Date and venue**

Doyle 2018, PhD thesis, 'Examining Rating Source Differences in Narrative Performance Feedback', Western repository etd/5447, hdl 20.500.14721/28236. Kim, Zitek and Stroup, December 2025, 'The Power of Words: Employee Responses to Numerical Versus Narrative Performance Feedback', Academy of Management Discoveries 11(4), doi 10.5465/amd.2023.0308. Smither and Walker 2004, Journal of Applied Psychology 89(3), 575-581, doi 10.1037/0021-9010.89.3.575. David 2013, Human Performance 26, 430-450, doi 10.1080/08959285.2013.836197. Speer 2018, Personnel Psychology 71, 299-333, doi 10.1111/peps.12263. Brutus 2010, Human Resource Management Review 20, 144-157, doi 10.1016/j.hrmr.2009.06.003. Stubbs 2020, dissertation, doi 10.7275/16932741.

**Source type**

Mixed. Peer-reviewed studies (Kim et al.; Smither and Walker; David; Speer), a peer-reviewed theory paper (Brutus), and two doctoral dissertations (Doyle; Stubbs).

### Claim

**Summary**

Written comments have been studied far less than ratings. What there is suggests four things. (1) Fairness: in four experiments, people generally judged narrative-only feedback fairest, likely because they felt less negatively evaluated. That advantage went away when feedback was extremely positive or when the money attached was disclosed. (2) Amount of criticism: among 176 managers followed for a year, those who got a small number of unfavorable, behavior-focused comments improved more than others, while those who got a large number declined more than others. This is the closest independent match to the essay's 'selective criticism' point. (3) Content: in Doyle's coded comments, task content had the largest positive relationships with comment quality; relative, absolute and trait content carried little a person could act on. (4) Comments carry information that ratings miss (Speer), but can also be bent by what the writer wants to achieve, and requiring a rating reduced that in one lab study (Stubbs).

**Key figures**

- Kim et al. 2025: 4 experiments, about 1,600 participants in total (total from the Cornell release, not the abstract). No effect sizes in the abstract or release.
- Smither and Walker 2004: 176 managers, 1-year period. Secondary report (Nowack and Mashihi 2012): raters giving comments per manager 1 to 12 (M 3.10, SD 2.21); comments per manager 1 to 35 (M 7.35, SD 6.14); 70% of comments coded 3.5 or higher on a 1 (unfavorable) to 5 (favorable) scale. The same source says the study did not quantify the number or ratio at which decline sets in.
- Doyle 2018: 200 ratees with manager or director in their title; 8,967 comments, coded by four trained research assistants. Effect sizes not seen.
- David 2013: appraisal comments coded for 1,019 clinical nurses; performance measured a year later. Path sizes not seen.
- Stubbs 2020, experiment 2: 189 undergraduates. Pressure from a boss to be positive or negative moved the favorability of the written evaluation by 1.609 points without a rating (p<0.01) and by 0.642 points with one (p=0.056); interaction F(1,185)=4.32, p=0.039. Experiment 1 (144 participants) did not support the predicted interaction.

**Exact quotes**

- 'managers who received a small number of unfavorable, behavior/task-focused comments improved more than did other managers, whereas managers who received a large number of unfavorable, behavior/task-focused comments declined more than did other managers.' (Smither and Walker 2004, abstract)
- 'narrative-only feedback was generally perceived as the fairest, likely because those being assessed felt less negatively evaluated by it.' (Kim et al. 2025, abstract)
- 'narrative feedback was no longer perceived as fairer than the other two formats when the feedback was extremely positive or when recipients were informed about associated monetary outcomes.' (Kim et al. 2025, abstract)
- 'We are hesitant to suggest that employers go to completely narrative-based performance reviews' (Zitek, Cornell Chronicle, 5 January 2026)
- 'The overall results for relative, absolute, and trait feedback content suggested that they were related to positive description and included little actionable content.' (Doyle 2018, abstract)
- 'Despite their prevalence in performance appraisal systems and purported importance in theory, narrative performance appraisal comments have been rarely examined.' (David 2013, abstract)

### Evidence

**Method and sample**

Kim et al.: four experiments giving participants the same evaluation as numbers only, narrative only or both, plus interviews with HR professionals. The count is participants. HR Dive calls them 'employees', but the Cornell release says 'participants'; recruitment, and whether the feedback was about their real work, were not verified. Smither and Walker: one-year follow-up of upward feedback ratings; the count is managers, and comments were coded for number, favorability and behavior/task versus trait focus. Doyle: coding of real comments from supervisors, peers and subordinates; 200 is people rated, 8,967 is comments. David: coded real appraisal comments, tested with structural equation modeling; the count is nurses. Speer: text mining of a large set of comments, with scores applied to an independent set of two years of performance data. Stubbs: two lab experiments in which participants evaluated a hypothetical company's musician. Brutus: theory, no data.

**Feedback type**

Written. Kim, David, Speer and Stubbs concern performance evaluations; Doyle is multisource (360-degree) feedback; Smither and Walker is upward feedback, written about managers by the people they manage.

**Feedback direction**

Both. Smither and Walker's result is specific to unfavorable, behavior/task-focused comments and reverses with the amount. David found effects for more favorable comments. In Kim et al. the format mattered less when feedback was extremely positive.

**Outcome measured**

Different in each study. Kim et al.: perceived fairness, clarity about how to improve and motivation, not actual performance. Smither and Walker: change in upward feedback ratings over a year. David: performance a year later, plus emotions. Doyle: quality of the comments themselves (favorability, specificity, goal content, length), not any effect on the reader. Speer: later ratings, involuntary turnover, promotions and pay increases. Stubbs: favorability of what the evaluator wrote.

**Causal or associational**

Kim et al. and Stubbs are experiments, so they support causal claims about format within those settings. Smither and Walker, David, Doyle and Speer are associational: people who receive many critical comments may differ in ways that also explain the decline.

**Limitations**

Kim et al. measured reactions and stated motivation, and Zitek herself warns against dropping numbers entirely. Smither and Walker is upward feedback from 2004 and the outcome is again ratings by others; no threshold number is available. Doyle treats favorability as part of comment 'quality', and measures no later performance, so it cannot show that good comments help. David's sample is one occupation. Stubbs used students and a hypothetical task. Author-stated limitations were not checked for Kim, Smither and Walker, David, Doyle or Speer because the full texts were not read.

**Counter evidence**

Fairness is not improvement: a review that feels less negative may also be less clear. Zitek says 'You might need the numbers to really get across the point that they're not doing well.' The fairness advantage vanished once money was disclosed, which is common in real reviews. Stubbs found narratives were more easily swayed by the evaluator's goals when no rating was required. David proposed that directive feedback (long, specific, with goals) would predict later performance, but the abstract reports significant effects only for favorability and interactional justice; whether specificity was tested and found null needs the full text. Wilson 2010 (Human Relations 63, 1903-1933, abstract only) studied group differences in supervisors' comments on bank staff and found partial support for its bias hypotheses.

### Relevance

**Bearing on the claim**

Selective criticism: supported by Smither and Walker, whose pattern (a few behavior-focused criticisms go with improvement, many go with decline) predates Lampe et al. by two decades. It gives no number, so it does not support 'one or two'. Specific praise: not directly tested; David's favorability result supports positive comments, not specific ones. Being specific about tasks and behavior rather than traits: supported by Doyle, but only as a feature of better-rated comments. Giving a reason: not tested by any of these. Narrative versus rating: a side issue that belongs to the calibration ideas; it supports 'the words matter' and little more.

**Applies to software teams**

Has to be carried over. No sample seen is identified as software teams: they are managers, nurses, bank staff, students and experiment participants.

**Manager implication**

Keep criticism to a small number of points and describe what the person did, not what they are like. Write about tasks and behavior, because comparisons and character judgments gave readers little to act on in Doyle's data. If a middling rating goes with the review, expect the number to color how the words are read. Do not tell readers that dropping ratings improves performance: the experiments measured fairness, clarity and motivation.

### Sources

**Urls**

- https://doi.org/10.5465/amd.2023.0308
- https://www.ebsco.com/articles/business-and-management/383675bf-50dd-5c44-be9e-883c769f5049/the-power-of-words-employee-responses-to-numerical-versus-narrative-performance-feedback
- https://www.news.cornell.edu/stories/2026/01/narrative-based-performance-reviews-deemed-fairest-employees
- https://pubmed.ncbi.nlm.nih.gov/15161414/
- https://core.ac.uk/download/215384677.pdf
- https://hdl.handle.net/20.500.14721/28236
- https://zuscholars.zu.ac.ae/works/1573
- https://doi.org/10.1111/peps.12263
- https://doi.org/10.7275/16932741
- https://doi.org/10.1016/j.hrmr.2009.06.003
- https://doi.org/10.1177/0018726710369396
- https://www.envisialearning.com/research/evidence-based-answers-to-15-questions-about-leveraging-360-degree-feedback-2012.pdf
- https://www.hrdive.com/news/employees-view-narrative-based-performance-reviews-as-the-fairest/809454/

**Access status**

Kim et al.: abstract (EBSCO) and Cornell news release read; paper not read. Smither and Walker: PubMed abstract read; descriptive figures are secondary, from Nowack and Mashihi 2012 (relevant section read). Doyle: abstract only, via OpenAlex; core.ac.uk and the Western repository both blocked automated download, but the PDF should open in a normal browser. David: abstract only (author's repository). Speer 2018 and Wilson 2010: abstracts only (Crossref). Stubbs: PDF obtained; abstract, experiment 2 hypothesis tests and conclusions read, rest skimmed. Brutus: citation confirmed, neither abstract nor paper read. HR Dive: read as a reprint.

Left out as uncertain:

- funding_or_interest

## 10. The case for focusing on strengths and its critics

### Basic info

**Name**

Buckingham and Goodall, 'The Feedback Fallacy' (HBR 2019), read against its critics and against data on whether people want or benefit from corrective feedback

**Authors**

Marcus Buckingham (then head of people and performance research, ADP Research Institute) and Ashley Goodall (then senior vice president of leadership and team intelligence, Cisco Systems). Main comparison sources: Abi-Esber, Abel, Schroeder and Gino (Harvard Business School and UC Berkeley); van Woerkom and Kroon (Tilburg University); Hiemstra and Van Yperen (Netherlands); Zenger and Folkman (consultancy); Finkelstein and Fishbach.

**Date and venue**

Harvard Business Review, March-April 2019, pp. 92-101; no DOI found. Comparison sources: Abi-Esber et al., Journal of Personality and Social Psychology, online 24 March 2022, DOI 10.1037/pspi0000393; van Woerkom and Kroon, Frontiers in Psychology 2020, DOI 10.3389/fpsyg.2020.01883; Hiemstra and Van Yperen, Motivation and Emotion 2015, DOI 10.1007/s11031-015-9488-8; Finkelstein and Fishbach, Journal of Consumer Research 2012, 39(1), 22-38, DOI 10.1086/661934; Aguinis, Gottfredson and Joo, Business Horizons 2012, 55, 105-111, DOI 10.1016/j.bushor.2011.10.004.

**Source type**

The Feedback Fallacy is a practitioner opinion article that draws on research; it reports no new study. OPINION: Buckingham and Goodall; Aguinis et al. (narrative recommendations); the Hatch coaching blog reply. VENDOR SURVEY: Zenger Folkman. PEER-REVIEWED DATA: Abi-Esber et al.; van Woerkom and Kroon; Hiemstra and Van Yperen; Finkelstein and Fishbach.

**Funding or interest**

The HBR bio lists both authors as co-authors of 'Nine Lies About Work' (Harvard Business Review Press), the publisher's own book. Buckingham also co-wrote the strengths book with Clifton (2001) that later strengths papers cite. Critics have interests too: Zenger Folkman sells leadership development, and the reply that could be read comes from a coaching company blog. Van Woerkom and Kroon declare no conflict of interest. Funding of the other studies was not checked.

### Claim

**Summary**

ARGUMENT (opinion): Telling people what you think of their performance and how to improve does not help them excel. Three reasons are given: people are unreliable raters of others; criticism triggers a threat response that impairs learning; excellence differs by person and is not the opposite of failure. Managers should instead stop and describe, in specific detail, what worked and how it landed with them. The article is less absolute than its reputation: it says instruction on known steps and missing facts is 'truly useful', and that if someone 'screws something up, you have to deal with it'. REPLIES (opinion): the reply that could be read accepts that raters are unreliable but says feedback should be a dialogue about observations and impact, that defensiveness passes, and that the leap from brain study to workplace is too big. DATA: people say they want corrective feedback, and givers underestimate how much. In one speech contest, more constructive feedback went with more improvement, while the amounts of positive feedback and of plain negative feedback did not. On the other side, strengths-focused appraisal is associated with more supervisor support and motivation to improve, and thinking about strengths raised students' effort intentions. No study found here directly tests strengths-only against corrective feedback on real job performance.

**Key figures**

The Feedback Fallacy: says 'more than half' of a rating reflects the rater. This matches Scullen, Mount and Goff 2000 (idiosyncratic rater effects 62% and 53% of rating variance in two data sets; seen in search extracts only). That is about numerical ratings, not written comments. || Abi-Esber et al.: five experiments, N = 1,984 people, plus a pilot in which 4 of 155 people who noticed a mark on a researcher's face (2.6%) said so. Experiment 3 (50 pairs of friends, room-mates or partners): 86% of receivers chose to get feedback, 48% of givers chose to give it; gap in rated desire d = -0.84. Experiment 5 (204 students in pairs; 88 pairs with usable videos): correlation with percentage improvement in speech score was .234 for constructive feedback (p < .05), .297 for neutral (p < .01), .156 for negative (not significant) and -.084 for positive (not significant). || van Woerkom and Kroon: 422 of 1,675 IT consultants (25.2% response). Strengths-based appraisal related to motivation to improve (B = 0.68, p < .001) and supervisor support (B = 0.77, p < .001); the link to support was stronger when the rating was lower (interaction B = -0.26, p < .001). || Hiemstra and Van Yperen Study 1 (n = 174 students): effort intentions 5.93 in the strengths group against 4.87 in the deficit group on a 7-point scale, eta squared = .19; Study 2 (n = 267, real activities) gave a much smaller effect: 5.44 against 4.83, eta squared = .03, with the neutral group at 5.06 not reliably different from either. || Zenger Folkman 2014 release: 57% preferred corrective feedback, 43% praise or recognition; 72% thought corrective feedback would improve their performance; sample 'over 2,500'. Its own 2019 white paper gives 2,700 respondents and a much closer split on which had helped their career more: 52.5% negative, 47.5% positive.

**Exact quotes**

Buckingham and Goodall, HBR 2019: 'Focusing people on their shortcomings doesn't enable learning; it impairs it.' (How We Learn) | 'To be clear, instruction - telling people what steps to follow or what factual knowledge they're lacking - can be truly useful' (introduction; dashes adapted from the original) | 'at best, this fetish with feedback is good only for correcting mistakes - in the rare cases where the right steps are known and can be evaluated objectively' (Conclusion; dash adapted) | 'you're merely remediating' (How to Help People Excel). Abi-Esber et al. 2022, Experiment 5 results: 'the amount of positive and negative feedback was unrelated to how much participants improved their score, but the amount of constructive and neutral feedback was associated with greater performance improvements'. Van Woerkom and Kroon 2020, limitations: 'our cross-sectional research design does not allow for causal interpretations'. Hatch blog (Sophie Edwards, 30 April 2021): 'Feedback should be a dialogue, not a mike drop.' (via page extraction, check before quoting)

### Evidence

**Method and sample**

The Feedback Fallacy: essay, no sample. Its main learning evidence is an unnamed experiment on students coached about dreams or about faults while in an fMRI scanner. This looks like Jack, Boyatzis and colleagues 2013 (an inference: the article names Boyatzis but not the study). The university press release for that work describes scans about a week after each coaching session, with students watching video clips of the coaches, and reports brain activity but no learning or performance measure. Abi-Esber et al.: counts are people. Online scenarios with recently employed adults (Exp. 1, 725 recruited), recalled experiences (Exp. 2), live feedback in pairs who knew each other (Exp. 3, 100 people), an intervention test (Exp. 4, 600 people), and an incentivised speech contest (Exp. 5, 204 students). Van Woerkom and Kroon: one-off questionnaire after the yearly appraisal at one Dutch IT consultancy, matched to official ratings; counts are people. Hiemstra and Van Yperen: two randomised experiments on Dutch students choosing development activities based on their own perceived strengths or shortcomings; nobody gave them feedback. Zenger Folkman: self-selected online survey; the white paper says respondents came through an HBR blog post.

**Feedback type**

Mixed. HBR article: mostly spoken, in-the-moment feedback plus 360 ratings. Abi-Esber: everyday and spoken feedback, some imagined. Van Woerkom: appraisal interview. Hiemstra: self-assessment, not feedback from others. Zenger Folkman: general attitudes. None tests written review comments.

**Feedback direction**

Both, and this is the point in dispute. HBR argues for strengths and treats fault-finding as remedial only. Abi-Esber separates 'constructive' (specific and actionable) from merely 'negative': only the former was significantly associated with improvement. Van Woerkom measured strengths focus only and had no weakness-focused comparison.

**Outcome measured**

HBR: none measured. Abi-Esber: desire for feedback, and blind-rated speech improvement in Experiment 5. Van Woerkom: self-reported motivation to improve and supervisor support. Hiemstra: perceived competence, intrinsic motivation and effort intentions. Zenger Folkman: stated preference. Wanting feedback, intending to try harder and performing better are different outcomes.

**Causal or associational**

HBR: argument, not a test. Abi-Esber: the giver-receiver gap is experimental, but the link between constructive feedback and improvement is correlational; the authors say it is 'consistent with the possibility' that such feedback improves performance. Van Woerkom: associational, as the authors state. Hiemstra: causal for students' intentions, not performance. Zenger Folkman: descriptive only.

**Limitations**

HBR: cites few studies by name, gives no effect sizes, and moves from unreliable numerical ratings to the uselessness of comments. Its definition of feedback excludes instruction, so part of the dispute is about words. Its claim that objectively definable tasks are 'rare and becoming rarer' has no evidence attached. Abi-Esber: mostly minor or everyday problems, peers more than managers, and students in the performance test; worse practice speeches got more constructive feedback, so regression to the mean may explain part of the link (our point, not the authors'). The authors say status differences, such as manager to employee, need study. One co-author, Francesca Gino, has been accused of data fabrication in other work; the co-authors state on the Many Co-Authors site that she did not collect or analyse data for this paper and that their audit found no problem affecting its results. Van Woerkom: one firm, 25.2% response, respondents had higher ratings than non-respondents, self-report. Zenger Folkman: self-selected sample, vendor's own analysis, differing sample sizes.

**Counter evidence**

Against strengths-only: Abi-Esber et al. on wanting feedback and on constructive feedback going with improvement; Finkelstein and Fishbach 2012 (abstract only), where novices sought and responded to positive feedback and experts to negative feedback. Even the strengths camp does not go as far as HBR: Aguinis et al. 2012, who call the strengths approach superior, tell managers not to completely abandon weaknesses and to tie them to knowledge and skills. For the strengths case: van Woerkom and Kroon, Hiemstra and Van Yperen, and the Kluger and DeNisi 1996 finding that over a third of feedback effects were negative (covered in its own file). That last result does not show praise beats criticism. No reply to the article by a named feedback researcher was found; searches for Adam Grant, Kim Scott and Angela Duckworth turned up nothing, which does not prove none exists.

### Relevance

**Bearing on the claim**

Specific praise: supported as advice. HBR's own rewrite of 'Good job!' is to name three things that worked, though the article offers no test of it, and in Abi-Esber's Experiment 5 the amount of positive feedback was unrelated to improvement (its specificity was not analysed in what we read). Selective criticism: qualified. The evidence does not support dropping criticism; it fits keeping it specific and actionable. Nothing here gives a number of faults to raise. Giving a reason: barely addressed. HBR suggests 'Here's what worked best for me, and here's why' but also advises against asking employees 'why' questions. Neither is tested.

**Applies to software teams**

Mostly carried over. The closest is van Woerkom and Kroon, whose sample was consultants at a Dutch IT consultancy, but it measured motivation, not performance, and did not isolate engineers.

**Manager implication**

Do not use The Feedback Fallacy as a reason to leave criticism out of a review. Use the part that holds up best: describe the particular thing that worked and its effect, and write criticism as what you saw and what to change, not as a verdict on a trait ('You lack strategic thinking'). Expect that people want to hear about a real problem more than you assume. When the rating is low, showing that you see the person's strengths may matter most for the relationship, though that evidence is associational.

### Sources

**Urls**

- https://hbr.org/2019/03/the-feedback-fallacy
- https://doi.org/10.1037/pspi0000393
- https://julianaschroeder.com/s/Constructive-Feedback.pdf
- https://manycoauthors.org/gino/5
- https://pmc.ncbi.nlm.nih.gov/articles/PMC7438919/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC4565885/
- https://www.hermanaguinis.com/pdf/BH2012.pdf
- https://ideas.repec.org/a/oup/jconrs/doi10.1086-661934.html
- https://zengerfolkman.com/wp-content/uploads/2019/08/Feedback-the-Powerful-Paradox_WP-2019.pdf
- https://prnewswire.com/news-releases/zenger-folkman-data-reveals-what-feedback-employees-really-want-245981901.html
- https://scholars.duke.edu/publication/1615766
- https://www.eurekalert.org/news-releases/648006
- https://hatch.team/blog/post/negative-feedback-fallacy
- https://fierceinc.com/why-feedback-is-the-missing-ingredient-in-leadership-training/
- https://www.fastcompany.com/90340467/why-feedback-is-not-a-fallacy

**Access status**

The Feedback Fallacy: article text read in full from a Wayback Machine copy, because hbr.org was offline on 2026-12-28; recheck quotes on hbr.org. Abi-Esber et al.: author-hosted PDF, key sections read (abstract, Experiments 3 and 5, Table 5, limitations), not every page. Van Woerkom and Kroon, Hiemstra and Van Yperen, Aguinis et al.: open full texts, key sections read. Zenger Folkman white paper: most of it read. Zenger Folkman release, Hatch blog, Many Co-Authors page, Finkelstein and Fishbach abstract, 2013 fMRI abstract and press release: read through a page-extraction tool, not word for word. Scullen et al. 2000: search extracts only. Fierce and Fast Company replies: search extracts only; the Fierce page returned no text and Fast Company refused access (403). Zenger and Folkman's original January 2014 HBR article: not read.

## 11. Trust and source credibility in feedback

### Basic info

**Name**

Trust and source credibility in feedback (body of research). Main sources: Zyberaj 2026 meta-analysis; Kinicki et al. 2004; Steelman and Rutkowski 2004; Podsakoff and Farh 1989; Earley 1986; Guo et al. 2024.

**Authors**

Jetmir Zyberaj (sole author; University of Bamberg repository copy). Angelo Kinicki, Gregory Prussia, Bin (Joshua) Wu and Frances McKee-Ryan. Lisa Steelman and Kelly Rutkowski. Philip Podsakoff and Jiing-Lih Farh. P. Christopher Earley. Wenjing Guo, Yuan Jiang, Wei Zhang and Haizhen Wang. Also: Shaun Pichler; Arvid Bloom and Jacob Hautaluoma; Olivier Rascle and colleagues; David Yeager and colleagues; Shankar Naskar (University of Virginia's College at Wise).

**Date and venue**

- Zyberaj 2026, Current Psychology 45, article 1221, DOI 10.1007/s12144-026-09323-y (accepted 17 March 2026)
- Kinicki et al. 2004, Journal of Applied Psychology 89, 1057-1069, DOI 10.1037/0021-9010.89.6.1057
- Steelman and Rutkowski 2004, Journal of Managerial Psychology 19(1), 6-18, DOI 10.1108/02683940410520637
- Podsakoff and Farh 1989, Organizational Behavior and Human Decision Processes 44(1), 45-67, DOI 10.1016/0749-5978(89)90034-4
- Earley 1986, 'Trust, Perceived Importance of Praise and Criticism, and Work Performance', DOI 10.1177/014920638601200402
- Pichler 2012, Human Resource Management 51(5), 709-732, DOI 10.1002/hrm.21499
- Guo et al. 2024, Leadership & Organization Development Journal, DOI 10.1108/lodj-05-2023-0227
- Bloom and Hautaluoma 1987, Journal of Social Psychology, DOI 10.1080/00224545.1987.9713712
- Rascle et al. 2019, Psychology of Sport and Exercise 43, 105-113, DOI 10.1016/j.psychsport.2019.01.010
- Yeager et al. 2014, 'Breaking the Cycle of Mistrust' (school field experiments; read from the Stanford SPARQ copy)
- Naskar 2026, Management Research Review 49(13), 186-203, DOI 10.1108/MRR-05-2024-0365

**Source type**

Peer-reviewed studies: two meta-analyses (Zyberaj, Pichler), workplace surveys, one longitudinal workplace study, laboratory and scenario experiments, and field experiments in schools and one factory.

### Claim

**Summary**

Employees who see their supervisor as credible and trustworthy are more likely to accept feedback and say they want to act on it. That link is well supported. It weakens with each step toward action, and evidence that reaches actual performance is thin. No study found shows that feedback ONLY works from a trusted supervisor. The defensible version is that credibility and trust make feedback, criticism especially, more likely to be accepted. Trust is also something feedback changes: frequent criticism was linked to lower trust, unless employees thought the supervisor was trying to help them improve.

**Key figures**

- Zyberaj 2026, scope: 24 studies, 75 effect sizes. Pooled correlations for credibility (a group covering credibility, trust, expertise and sincerity), Table 4: perceived feedback r = 0.56 (95% CI 0.45 to 0.68, 8 effects); acceptance r = 0.48 (0.19 to 0.98, 6 effects, N = 1,242); desire to respond r = 0.32 (0.28 to 0.37, 5 effects, N = 1,555); intended response r = 0.25 (0.10 to 0.41, 3 effects, N = 407). Performance was not an outcome.
- Zyberaj 2026, overall (all supervisor feedback characteristics, not only credibility): r = 0.36 (0.30 to 0.41); I-squared 95%. Similarity to the supervisor was near zero for acceptance (r = -0.04, -0.27 to 0.19).
- Do not quote the headline N of 595,950 as if it were typical: nearly all of it is one US federal employee survey (Ryu and Hong 2020). The author reports the overall result is unchanged without it. That study's N appears as 598,003 in Table 2, larger than the stated total, an inconsistency in the paper.
- Steelman and Rutkowski 2004, as tabulated by Zyberaj: 405 US manufacturing employees; credibility with satisfaction with feedback r = .73; credibility with motivation to use the feedback r = .36 (both p < .001). Feedback quality r = .40 and considerate delivery r = .34 with motivation, so credibility did not stand out from the other two.
- Kinicki et al. 2004: 102 employees surveyed two weeks after appraisal, performance assessed 11 months later (abstract). Zyberaj tabulates N = 128 bank employees: credibility with perceived accuracy r = .36, acceptance r = .50, desire to respond r = .31, intended response r = .39; trust .40, .41, .28 and .24. The reason for 102 against 128 was not established.
- Podsakoff and Farh 1989: 90 undergraduates (library record, seen in search results). Negative feedback led to higher performance than positive feedback, and feedback sign interacted with credibility. Cell values not seen.
- Earley 1986: survey of 86 US and 74 English workers; the influence of feedback was 'partially mediated' by trust in its source.
- Guo et al. 2024: field study of 176 people plus experiments with 143 and 100.
- Rascle et al. 2019: 129 school students and 120 undergraduates on a throwing-type performance task after failure. In Study 1 only those given feedback by an expert from their own group improved (d = .75). In Study 2 all four groups improved, with the expert in-group condition improving most.
- Yeager et al. 2014, Study 1: 44 seventh-graders. Among low-trust African American students a note stating high standards and belief in the student raised essay revision from 0% to 82%. High-trust African American students: 33% in both conditions. These are model estimates at one standard deviation below and above mean trust, from a tiny subgroup, and the authors call the result tentative.
- Naskar 2026: 265 managers at one manufacturer, randomised. External coach against internal HR representative: B = 11.02 percentage points on a job scorecard, p < 0.001; gap much smaller for complex jobs (8.19% against 4.11%). Credibility was assumed, not measured.

**Exact quotes**

- 'employees are more motivated to improve their job performance based on unfavorable feedback when the feedback source is perceived to be credible, the feedback is of high quality and the feedback is delivered in a considerate manner' (Steelman and Rutkowski 2004, abstract)
- 'Because most included studies are correlational and rely heavily on self-report measures, the pooled estimates should not be interpreted causally.' (Zyberaj 2026, Discussion, p. 19)
- 'A set of cognitive variables was found to completely mediate the relationship between an individual's receipt and response to feedback.' (Kinicki et al. 2004, abstract)
- 'Rater-ratee relationship quality is more strongly related to appraisal reactions than appraisal participation or performance ratings.' (Pichler 2012, abstract)
- 'Contrary to expectations, neither supervisor credibility nor anonymity of source interacted significantly with valence.' (Bloom and Hautaluoma 1987, abstract)

### Evidence

**Method and sample**

Mixed. Zyberaj: systematic review and random-effects meta-analysis; counts are 24 studies and 75 effect sizes, and the per-row k is effect sizes, not studies. Kinicki: longitudinal survey of bank employees with later performance. Steelman and Rutkowski: self-report survey of 405 manufacturing employees. Pichler: meta-analysis of appraisal reactions (study count not seen). Earley: in-basket task with 72 workers and a survey of 160. Podsakoff and Farh: laboratory experiment, 90 students. Bloom and Hautaluoma: 2 x 2 x 2 scenario experiment. Guo: field study plus two experiments. Rascle: two 2 x 2 randomised experiments. Yeager: three double-blind randomised school experiments. Naskar: seven-month 2 x 2 field experiment.

**Feedback type**

Mostly performance appraisal or supervisor feedback in general, measured by asking employees about it. The experiments used lab-task, sports-task, scenario and essay feedback. No study found isolates trust in the case of a written narrative review.

**Feedback direction**

Mixed. Steelman and Rutkowski and Guo studied unfavourable feedback; Podsakoff and Farh compared positive and negative and found that credibility interacted with sign. Pichler found the link between relationship and reactions did not depend on how favourable the rating was. So whether trust matters more for criticism than for praise is unsettled.

**Outcome measured**

Mainly self-reported reactions: perceived accuracy, acceptance, satisfaction, and desire or intention to respond. Performance was measured in Kinicki (11 months later), Podsakoff and Farh (lab task), Earley, Rascle (sports task) and Naskar (job scorecard).

**Causal or associational**

The workplace evidence on trust and credibility is associational. Employees who like their feedback may rate the supervisor as more credible, so the arrow may run both ways. The randomised studies show source effects, but on students or, in Naskar, on coach against HR and not on trust itself.

**Limitations**

STATED by Zyberaj: mostly correlational and self-report data, possible inflation from shared method, substantial differences between studies, peer-reviewed work only. OTHERS: (1) intention to respond is not improvement; (2) credibility pools trust, expertise and sincerity, so it cannot say which matters; (3) the acceptance interval (0.19 to 0.98) is very wide; (4) 'works closely with' is not the same as trust or credibility and was not tested directly by any source found; (5) several key studies were read only as abstracts.

**Counter evidence**

- Bloom and Hautaluoma 1987: supervisor credibility did not change how people responded to positive against negative feedback in scenarios.
- Podsakoff and Farh 1989: negative feedback raised performance overall in the lab, with credibility altering the effect and not being shown as a precondition.
- Rascle et al. 2019, Study 2: every group improved, including those given feedback by a non-expert outsider.
- Naskar 2026: outside coaches beat internal HR. This cuts against a need to work closely with the source, though the comparison was HR and not the line manager.
- Yeager et al. 2014: low trust could be offset by how the criticism was framed. The strongest effect was among the least trusting students, not the most.
- Lampe et al., 2023 dissertation version (see the separate Lampe results file): similarity to the supervisor, their credibility proxy, had no significant effect on improvement. Zyberaj also finds similarity near zero for acceptance.

### Relevance

**Bearing on the claim**

SPECIFIC PRAISE: no direct bearing. SELECTIVE CRITICISM: qualifies it. Credibility goes with willingness to act on criticism, and frequent criticism goes with lower trust, which is consistent with choosing points carefully but does not test how many to raise. GIVING A REASON: indirect support. Guo found the harm of frequent criticism was weaker when employees believed the motive was to help them perform, and Yeager found that stating the motive helped the least trusting. Both concern the reason for giving the feedback, not the cause of the fault. LAMPE'S INTERVIEW REMARK ('really depends on the relationship with your supervisor'): the direction agrees with independent research on acceptance. The stronger reading, that feedback only works from a trusted or close supervisor, is not supported.

**Applies to software teams**

Has to be carried over. Samples are bank, manufacturing, federal and mixed employees, plus students. One search for software teams found work on trust in pull requests and code review between peers, and nothing on trust in a manager's feedback.

**Manager implication**

Do not assume a well-written review will be accepted on its wording alone. Base criticism on work you have seen, since credibility and perceived accuracy go together. Say why you are raising the point and that you expect the person can meet the standard, especially where trust is low. Treat constant criticism as a cost to trust. Low trust is not a reason to withhold feedback: no source here shows that it stops working. These are inferences from the research, not tested advice for written reviews.

### Sources

**Urls**

- https://doi.org/10.1007/s12144-026-09323-y
- https://extern.fis.uni-bamberg.de/files/1ea93b5f-6fc4-4e21-bd1e-6eb4f96b302b/fisba116557.pdf
- https://doi.org/10.1037/0021-9010.89.6.1057
- https://blogs.wpcarey.asu.edu/20060215-fear-and-loathing-office-studying-art-performance-review
- https://doi.org/10.1108/02683940410520637
- https://doi.org/10.1016/0749-5978(89)90034-4
- https://doi.org/10.1177/014920638601200402
- https://doi.org/10.1002/hrm.21499
- https://doi.org/10.1108/lodj-05-2023-0227
- https://doi.org/10.1080/00224545.1987.9713712
- https://dspace.stir.ac.uk/bitstream/1893/28495/1/Rascle%20et%20al.%20%282019-in%20press%29.pdf
- https://sparq.stanford.edu/sites/g/files/sbiybj19021/files/media/file/yeager_et_al._2014_-_breaking_the_cycle_of_mistrust.pdf
- https://www.emerald.com/mrr/article/49/13/186/1411635/How-task-complexity-influences-the-impact-of

**Access status**

- Zyberaj 2026: full text obtained; abstract, study and results tables, results, part of the discussion and limitations read.
- Kinicki 2004, Steelman and Rutkowski 2004: abstracts only (OpenAlex). Correlations are second-hand from Zyberaj's Table 2. Kinicki also via an ASU business school article, read through a summarising tool.
- Podsakoff and Farh 1989: 1986 conference abstract read (OpenAlex); 1989 details from search results quoting a library record. Open the paper before citing it in detail.
- Earley 1986, Pichler 2012, Guo 2024, Bloom and Hautaluoma 1987: abstracts only (OpenAlex). Pichler's effect sizes not seen; his dissertation was access-restricted.
- Rascle 2019 (accepted manuscript) and Yeager 2014: full text obtained; abstract, key results and limitations passages read.
- Naskar 2026: open access, read through a summarising tool that covered most but not all of the page. Check figures against the article before quoting.
- Lampe remarks and 2023 dissertation result: taken from the existing Lampe results file, not reopened.

Left out as uncertain:

- funding_or_interest

## 12. Uneven feedback quality across employees

### Basic info

**Name**

Uneven feedback quality across employees: peer-reviewed evidence on gender (and, more thinly, race) differences in written and developmental feedback. Anchor study: Correll, Weisshaar, Wynn and Wehner 2020, 'Inside the Black Box of Organizational Life: The Gendered Language of Performance Assessment'.

**Authors**

Anchor: Shelley J. Correll, Alison T. Wynn, JoAnne Delfino Wehner (Stanford) and Katherine R. Weisshaar (UNC Chapel Hill). Supporting: Elena Doldor (Queen Mary), Madeleine Wyatt (Kent), Jo Silvester (Loughborough); Lily Jampol and Vivian Zayas (Cornell); Jampol, Aneeta Rattan and Elizabeth Baily Wolf; Alexander Coutts (York University, Canada), Boon Han Koh (Exeter), Zahra Murad (Portsmouth); Monica Biernat, Meghan Tocci and Joan C. Williams; Emerson Murphy-Hill and colleagues (Google); Kent Harber. Journalism: Kieran Snyder.

**Date and venue**

Anchor: 2020, American Sociological Review 85(6), 1022-1050, doi 10.1177/0003122420962080. Supporting: Doldor et al. 2019, The Leadership Quarterly 30(5), 101308, doi 10.1016/j.leaqua.2019.101308; Jampol and Zayas, online 2020, Personality and Social Psychology Bulletin 47(1), 57-69 (2021), doi 10.1177/0146167220916622; Jampol, Rattan and Wolf, online 2022, PSPB 49(10), 1423-1438, doi 10.1177/01461672221088402; Coutts, Koh and Murad 2026, Management Science, doi 10.1287/mnsc.2024.05001; Biernat et al., online 2011, Social Psychological and Personality Science 3(2), 186-192, doi 10.1177/1948550611415693; Murphy-Hill et al. 2022, Communications of the ACM 65(3), 52-57, doi 10.1145/3474097; Harber 1998, JPSP 74(3), 622-628, doi 10.1037/0022-3514.74.3.622. Journalism: Snyder, Fortune, 26 August 2014.

**Source type**

Mostly peer-reviewed studies (content analysis, field survey, experiments). Kept separate: Snyder 2014 (journalism), Correll and Simard 2016 in HBR (practitioner article), Textio 2022-2023 (vendor report). Chopra and Golab 2022 is a workshop paper. No meta-analysis of written workplace feedback by group was found.

**Funding or interest**

Correll et al.: an unnamed technology company ('DCT') supplied the reviews; the acknowledgments thank the Stanford VMware Women's Leadership Innovation Lab, whose name carries a corporate sponsor. Jampol and Zayas: NSF Graduate Research Fellowship and APA Geis Memorial Award. Coutts et al.: British Academy, declared interests none. Murphy-Hill et al.: Google staff studying Google. Snyder went on to co-found Textio, which sells software for writing feedback, so Textio's own reports have a commercial interest.

### Claim

**Summary**

The popular claim is that women get vaguer and harsher reviews. The peer-reviewed evidence is narrower than that. In the closest study to the essay's setting, manager-written reviews at a large technology company, women and men received similar amounts of praise, criticism, vague praise, vague criticism and specific suggestions for improvement; none of those differences was statistically significant. What did differ was the content: women were more often called too aggressive and described in communal terms. Other studies point to softening rather than harshness. In experiments people raised their marks for a weak essay when told a woman wrote it, and in one online study male advisors were more likely to hide vague bad news from women. A study of UK councillors found men's advice on confidence was more actionable than women's. So the risk for 'selective criticism' is plausible: a manager who feels free to leave things out may leave out more for some people. No study found tests that directly, and the evidence on size is small, mixed or from outside manager reviews.

**Key figures**

- Correll et al. 2020: 208 employees' reviews (128 men, 80 women; women oversampled), 88 language codes. Gender coefficients (woman = 1, count models), all NOT significant: praise .01, vague praise .04, criticism -.10, vague criticism -.28, vague call for future improvement -.08, specific suggestion for future improvement -.30, negative comments about personality -.17.
- Correll et al. 2020, significant differences: 'too aggressive' coefficient 1.39 (p < .05), appearing in 10 percent of women's reviews and 3.9 percent of men's, but only 15 instances in total; nurturing or communal language .38 (p < .05); non-technical improvement .70 (p < .05); criticism of a general business outcome -.62 (p < .05), so more common for men; likability penalty 2.85 (p < .01) on only 10 instances. No significant gender difference in ratings.
- Doldor et al. 2019: 1,057 written development comments about 146 UK local politicians (98 men, 48 women). Number of comments per person did not differ significantly (men 9.42, women 8.06, p = .14). The finding on actionability is a qualitative reading, with no effect size.
- Jampol and Zayas, Study 2: 66 undergraduates marking two weak essays on a 0-100 scale. Marks for the woman writer rose 9.07 points once her name was known (95% CI 2.77 to 15.36, drm = .44, p = .005). Written comments to her were rated more positive (4.49 against 4.07, p = .02), but constructiveness did not differ significantly (3.88 against 4.12, p = .12).
- Jampol, Rattan and Wolf, Study 1: 4,842 former co-workers rating 423 MBA students. Raters gave kindness higher priority for women (b = .11, p = .035); priority on candour did not differ significantly (p = .099). Text analysis found a more positive tone to women (b = 3.31, p = .004).
- Jampol, Rattan and Wolf, pooled experiments including two unpublished ones: small effect of recipient gender on kindness goals, d = -.12, 95% CI -.20 to -.04 (the sign means more kindness toward women). Study 4a found no difference in kindness goals (d = .02, p = .83).
- Coutts, Koh and Murad (January 2024 working paper version): 2,620 US online participants (1,315 advisors, 1,305 advisees). Advisors obscured feedback about 25 percent of the time. For vague negative signals with no immediate use, they were about 17 percentage points more likely to obscure them from women (p = .072 and .063, so marginal). No gender difference for precise signals. The working paper attributes the effect to male advisors.
- Journalism, Snyder 2014: 248 volunteered reviews from 180 people (105 men, 75 women) at 28 companies. Critical feedback in 58.9 percent of men's reviews (83 of 141) and 87.9 percent of women's (94 of 107). Negative personality criticism in 2 of the 83 critical reviews of men and 71 of the 94 of women.
- Practitioner, Correll and Simard 2016, as reported by CFO.com: more than 200 reviews; vague praise for 57 percent of women and 43 percent of men; feedback tied to business outcomes for 60 percent of men and 40 percent of women. The HBR original was offline and not read.
- Vendor, Textio as reported by SHRM in October 2023: Black employees received 26 percent more 'unactionable' feedback than others while receiving 79 percent as much feedback; women received 22 percent more personality feedback than men. SHRM gives the sample as 13,000 reviews; Fortune's 2022 coverage gives more than 25,000 people at over 250 organisations, apparently a different edition.

**Exact quotes**

- 'Overall, men and women tend to be viewed very similarly across codes that assess general performance, including codes whose valences are positive (e.g., "praise"), negative (e.g., "criticism")' (Correll et al. 2020, results on viewing differences)
- 'women are viewed as too aggressive and men as too soft' (Correll et al. 2020, abstract)
- 'we cannot generalize from this case study to other organizations or industries' (Correll et al. 2020, limitations)
- 'feedback for men was more actionable, suggesting confidence is an impression management skill that can be learned and developed' (Doldor et al. 2019, accepted manuscript pp. 29-30; applies to comments about confidence only)
- 'advisors are more likely to shield women from negative feedback in conditions characterized both by a lack of complete information about performance, and feedback that is not immediately instrumental for their decision-making' (Coutts et al., 2024 working paper, abstract)
- 'The reviews I collected were almost all positive.' (Snyder 2014, Fortune)

### Evidence

**Method and sample**

Correll et al.: stratified random sample from two divisions of one Fortune 500 technology company with over 20,000 employees. Full text of 208 manager-written reviews, one per employee, hand-coded with gender hidden from coders, then count models by gender. Doldor et al.: topic modelling plus qualitative analysis of 1,057 anonymous comments from colleagues and officials, not line managers alone, about 146 local politicians in a leadership programme. Jampol and Zayas: Study 1, 182 students guessed an employee's gender from feedback; Study 2, 66 students gave feedback to fictional writers. Jampol, Rattan and Wolf: one field survey (4,842 raters, 423 people rated) and five experiments (N = 1,589). Coutts et al.: preregistered online experiment, 2,620 participants. Biernat et al.: ratings and narrative comments on junior attorneys at one Wall Street law firm; sample size not visible in the abstract. Snyder: 248 reviews volunteered by men and women in technology whom she asked, with no random sampling.

**Feedback type**

Mixed. Manager-written reviews: Correll, Biernat, Snyder. Written developmental comments from colleagues: Doldor; Jampol, Rattan and Wolf Study 1. Lab or online task feedback: Jampol and Zayas; Coutts et al. (a choice to pass on or obscure a score, not free writing). Code review: Murphy-Hill et al.

**Feedback direction**

Both, and the direction matters. Correll found no significant difference in amounts of praise or criticism. Experiments find criticism softened for women. Snyder found more criticism for women. These do not agree.

**Outcome measured**

The content, tone or accuracy of the feedback given, and in some studies its link to ratings. None of the gender studies read measured whether the recipient later performed better or worse.

**Causal or associational**

The review-text studies are associational: they cannot say whether wording differs because of bias or because of differences in work. The experiments randomise or vary the recipient's gender and can support a causal claim, but only for their own tasks. Correll et al. also decline to claim a causal order between language and ratings.

**Limitations**

Stated by authors: Correll et al. had no data on race or on the manager's gender, and one company cannot be generalised. Doldor et al. could not rule out politically motivated feedback or see how leaders responded. Jampol, Rattan and Wolf used names that probably suggested white recipients. Snyder said she expected only strong performers to share. Other limits: with 208 reviews and rare codes, Correll's null results do not prove equality, and the point estimate for specific suggestions (-.30) leans toward men getting more. Several striking results rest on 10 to 15 instances. 88 codes were tested, so a few would reach p < .05 by chance. The Coutts gender result is marginal in the working paper, and a co-author calls it 'suggestive'. Evidence on race comes mainly from student-essay studies and a vendor.

**Counter evidence**

- Against 'women get vaguer feedback': Correll et al. 2020 found no significant gender difference in vague praise, vague criticism, vague calls for improvement or specific suggestions. The lead author is also the co-author of the 2016 HBR article that popularised the claim.
- Against 'women get more critical feedback': the same study found no significant difference in criticism or in negative personality comments, unlike Snyder's volunteered sample. Biernat et al. found narrative comments showed 'either no sex effects or greater favorability toward women', while numerical ratings favoured men.
- Against a uniform kindness bias: a preregistered study (4a) in Jampol, Rattan and Wolf found no difference in kindness goals, and their pooled effect is small.
- Against gender effects when information is clear: Coutts et al. found no difference when the signal was precise.
- Mixed picture elsewhere: Chopra and Golab 2022, nearly 6,000 reviews of engineering interns, found men were the ones more often told to improve interpersonal skills, while women were more often told to build business knowledge. Which gender was the majority in the programme also mattered: the majority received more technical feedback.
- On race: Harber 1998 found white students gave less critical feedback on essays they thought a Black student wrote, in two studies. Harber et al. 2012 found the bias among white teachers, toward Black students only where teachers lacked school support. These are education settings, not workplaces.

### Relevance

**Bearing on the claim**

Specific praise: weak support for a warning. Differences in vague praise appear in the HBR article but not in the peer-reviewed study. Selective criticism: qualifies it. Selecting is a judgement call, and the experiments suggest that judgement can be softened by who is receiving it, especially when the evidence is vague. That is an inference: no study found tested a 'pick one or two faults' rule. Giving a reason: not tested. The nearest support is that gender differences vanished in Coutts et al. when the performance signal was precise, which favours evidence-based criticism.

**Applies to software teams**

Partly direct. Correll et al. studied a technology company, with technical staff well represented, and Snyder's reviews came from technology. Murphy-Hill et al. found at Google that pushback in code review varied by gender, race or ethnicity and age, falling more on non-white and non-male engineers; that is code review friction, not review quality. The rest has to be carried over.

**Manager implication**

Be selective about what matters, but use the same test for everyone. Before sending a set of reviews, read them side by side: does each person have one concrete thing to change, tied to an example of work? Check whether comments on tone or personality appear for some people and not others. If a criticism was left out, ask whether it was minor or just uncomfortable to write. Correll et al. recommend clear criteria and a deliberate, transparent process. The side-by-side check is a reasonable inference, not a tested intervention.

### Sources

**Urls**

- https://doi.org/10.1177/0003122420962080
- https://doi.org/10.17615/rzy5-m902
- https://doi.org/10.1016/j.leaqua.2019.101308
- https://kar.kent.ac.uk/75948
- https://doi.org/10.1177/0146167220916622
- https://bpb-us-e1.wpmucdn.com/blogs.cornell.edu/dist/5/11179/files/2024/09/2021JampolZayas.pdf
- https://doi.org/10.1177/01461672221088402
- https://lbsresearch.london.edu/id/eprint/2339/1/Kind%20Bias%20RRR_Final.docx
- https://doi.org/10.1287/mnsc.2024.05001
- https://repec.port.ac.uk/EconFinance/PBSEconFin_2024_02.pdf
- https://www.port.ac.uk/news-events-and-blogs/news/a-quarter-of-managers-withhold-feedback
- https://doi.org/10.1177/1948550611415693
- https://doi.org/10.1145/3474097
- https://research.google/pubs/the-pushback-effects-of-race-ethnicity-gender-and-age-in-code-review/
- https://ceur-ws.org/Vol-3135/darliap_paper3.pdf
- https://doi.org/10.1037/0022-3514.74.3.622
- https://doi.org/10.1037/a0028110
- https://fortune.com/2014/08/26/performance-review-gender-bias/
- https://hbr.org/2016/04/research-vague-feedback-is-holding-women-back
- https://www.cfo.com/news/another-roadblock-for-women-performance-reviews/657192/
- https://www.shrm.org/topics-tools/news/inclusion-diversity/which-employees-receive-the-lowest-quality-feedback
- https://fortune.com/2022/06/15/performance-reviews-bias-gender-race-language-textio-kieran-snyder-aileen-lee/

**Access status**

- Correll et al. 2020: full text obtained from the UNC repository. Read abstract, sample, coding method, Table 2, viewing results, limitations and implications; the valuing results and online supplement were not read closely.
- Doldor et al. 2019: accepted manuscript obtained from Kent; abstract, method, confidence section and limitations read in extracts.
- Jampol and Zayas: full text obtained; methods, Study 2 results and discussion read in extracts.
- Jampol, Rattan and Wolf: accepted manuscript obtained; Study 1, the null study, the pooled analysis and limitations read in extracts.
- Coutts, Koh and Murad: figures come from the January 2024 working paper, read in extracts. The published Management Science version was not opened and its numbers may differ; the university press release was read.
- Biernat et al.; Harber 1998; Harber et al. 2012: abstracts only.
- Murphy-Hill et al.: abstract only; the ACM page blocked access.
- Chopra and Golab 2022: introduction and conclusions read.
- Snyder 2014: most of the article read, up to the closing section.
- Correll and Simard 2016 (HBR): not read, site offline. Figures are from CFO.com and must be checked before quoting.
- Textio: secondary reports only (SHRM through an automated page summary, Fortune 2022 as a search snippet).
