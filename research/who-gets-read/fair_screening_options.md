# Fair screening options when every application reads well

Researched 30 December 2026. Scope: deciding who gets a conversation, not how to run the later interview.

**How sources were read.** [FULL-PART] = PDF downloaded, abstract, introduction and the relevant results read directly. [ABSTRACT] = abstract only. [PAGE] = web page read through a fetch tool that extracts quotes, so recheck exact wording before printing. [SEARCH] = seen only in a search summary; not good enough to cite without opening. Unless marked otherwise, quoted text from PDFs was copied from the document.

**Evidence grades.** A = randomised or meta-analytic evidence bearing on the question. B = quasi-experimental, or randomised in a distant setting. C = observational, small or company-run. D = advice or argument only.

## What predicts job performance at the screening stage?

### Takeaway

Job-specific measures (structured interviews, job knowledge tests, work samples) predict better than years of experience, which is close to useless in the 2022 re-analysis. None of the pooled studies tests software engineers who can use AI, so this supports what to build, not any particular screen.

### Cited Findings

- Sackett, Zhang, Berry and Lievens (2022), revised mean validities, with the 1998 figure in brackets: structured interviews .42 (.51), job knowledge tests .40 (.48), empirically keyed biodata .38 (.35), work samples .33 (.54), cognitive ability .31 (.51), unstructured interviews .19 (.38), years of job experience .07 (.18). Grade A for general jobs. — [Sackett et al. 2022](https://www.gwern.net/doc/statistics/meta-analysis/2021-sackett.pdf) [FULL-PART; fully read for the earlier essay, experience and education rows rechecked today]
- Years of education was **not** re-estimated. The 2022 paper lists it under "Selection procedures excluded for insufficient information", showing only the 1998 figure of .10. Job tryouts (.44 in 1998), reference checks (.26) and the "behavioral consistency" way of scoring training and experience (.45) are excluded for the same reason. Do not present .10 or .44 as Sackett's findings. — [Sackett et al. 2022, Table 3](https://www.gwern.net/doc/statistics/meta-analysis/2021-sackett.pdf)
- "the strongest predictors in our re-analysis (structured interviews, job knowledge tests, empirically keyed biodata, and work samples) are all job-specific measures." — [Sackett et al. 2022](https://www.gwern.net/doc/statistics/meta-analysis/2021-sackett.pdf)
- Black-White score gaps (standardised, d) in the same table: work samples .67, job knowledge .54, cognitive ability .79, structured interviews .23. A short coding or knowledge test can therefore carry adverse impact. Gaps for other groups were not available. — [Sackett et al. 2022](https://www.gwern.net/doc/statistics/meta-analysis/2021-sackett.pdf)
- Update, same research group (2023): cognitive ability measured only in 21st-century studies gives a mean corrected validity of .22 (153 samples, N = 40,740; observed .16). — [Sackett et al. 2023](https://www.gwern.net/doc/iq/ses/2023-sackett.pdf) [ABSTRACT]
- The size of these numbers is disputed. Oh, Le and Roth (2023) argue the 2022 paper under-corrects for range restriction in studies of current employees; Sackett and colleagues replied that they support correction when the needed information exists and think substantial restriction is uncommon. — [reply record, JAP 108(8), 1311-1315](https://experts.umn.edu/en/publications/correcting-for-range-restriction-in-meta-analysis-a-reply-to-oh-e/) [SEARCH; neither paper opened]
- Ones and Viswesvaran (2023) also defend larger corrections. — [commentary](https://www.cambridge.org/core/product/5C25EFD82F603039E111FFAF299B1B0F/core-reader) [SEARCH]

### Inferences

- The dispute is mainly about how far to correct the figures upwards. I found nothing in it that rescues years of experience as a strong predictor.
- "Five years' experience required" is a weak screen that also shuts out newcomers. That is a stronger point than attacking degrees, where the evidence is older and thinner.
- Structured interviews lead the table but are normally too expensive for the first sift. A short, scored, live conversation is the closest screening-stage version. That is a reasoned extension, not a tested claim.

### Gaps

- No validity estimate found for software engineers specifically, for CV sifting by humans, or for any test taken with AI allowed.
- Most pooled studies measured existing employees and used supervisor ratings.

## Has any study tested a screen that still separates candidates when they can use AI?

### Takeaway

Partly. The best engineering evidence is a two-experiment study of AI-led interviews at the point of shortlisting: more shortlisted people then passed a blind human interview. It measured interview passes, not job performance, with small numbers and authors from the vendor. No study found shows that any screen predicts engineering performance when candidates have AI help.

### Cited Findings

**What has broken**

- Freelancer.com: after an AI cover-letter tool launched, "the correlation between cover letter tailoring and callbacks fell by 52%", and employers "shifted toward alternative signals, namely workers' work histories." 5 million letters, over 100,000 jobs. Grade B. — [Cui, Dias and Ye, v3, November 2026](https://arxiv.org/pdf/2509.25054) [FULL-PART]. Earlier versions gave 51% and named past reviews; use v3.
- Coding jobs on the same platform: in a simulation where written applications carry no signal, top-fifth workers "are hired 19% less often, workers in the bottom quintile are hired 14% more often." This is a model result, not an observed change. — [Galdin and Silbert 2025](https://arxiv.org/pdf/2511.08785) [FULL-PART]
- Online experiment (Prolific): giving applicants ChatGPT "lowers screening accuracy by 4-9% for employers and startup investors", but **improved** accuracy for senders from non-English-speaking countries. 6,438 sender-receiver pairs. The damage is real but modest, and not uniform. Grade A for the lab task. — [Cowgill, Hernández-Lagos and Wright 2026](https://docs.iza.org/dp18442.pdf) [FULL-PART]
- Unsupervised ability tests: GPT-4 scored above the 90th percentile on a verbal test used in real selection, but "extremely poorly" on a number-series test. Accepted May 2024, so the maths result predates reasoning models and should not be quoted as current. — [Hickman, Dunlop and Wolf 2024](https://vtechworks.lib.vt.edu/server/api/core/bitstreams/55a9ddda-42f6-4724-b900-32d1f43fc0eb/content) [FULL-PART]

**AI-led interviews: engineers**

- Aka, Palikot, Ansari and Yazdani, "Quantifying the Benefits of AI-Assisted Recruitment", v2 dated 7 August 2026. A 30-40 minute adaptive interview with a short coding task. Grade A for design, C for precision. — [arXiv 2507.08029](https://arxiv.org/pdf/2507.08029) [FULL-PART, including limitations]
  - Experiment 1 (four technical roles; everyone had completed the interview; recruiters randomised to see the report or not): shortlisted candidates passed the blind final interview at 46% against 29%, "a 17.5-percentage-point difference in pass rates (SE 8.5 pp)". 140 finalists.
  - Experiment 2 (one junior frontend role, 34,493 applicants): 20.0 points higher (SE 11.8), permutation p = 0.149 with no-shows counted as failures; 35 finalists per arm. The simple comparison is **not** significant at 5%. The adjusted estimate is 26.2 points (p = 0.031).
  - 21% of completers listed at least one required skill (React, JavaScript or CSS) on their CV and were rated "Not Familiar" with it. An outside developer agreed with 96.1% of 180 skill ratings.
  - The report helped most for juniors: predictive accuracy (AUC) for the final interview rose from 0.62 to 0.79, against 0.78 to 0.86 for non-juniors.
  - Candidates who gained rank under AI scoring had 2.7 years' experience on average, against 5.6 for those who lost rank.
  - Cost to applicants: only 25% of those invited completed it. "each recruiter hour saved corresponds to roughly 53 candidate hours."
  - Authors' own limits: "we do not observe long-run job performance"; "we cannot rule out estimates that are much smaller"; results are "the upper end of what an AI interview can deliver".
  - Conflict: two of the four authors are affiliated with micro1, which makes the tool. It includes an automated proctoring score, but the paper reports no test of candidates cheating.
  - Older coverage quotes v1 figures (54% against 34%, sample 36,862). Use v2.

**AI-led interviews: other work**

- Jabarian and Henkel (v2, 10 September 2026): 70,884 applications for customer service jobs in the Philippines, after an initial screen. Offers 9.73% with an AI interviewer against 8.70% with a human ("12% more likely"); 18% more likely to start and to last a month; no measurable productivity difference in a subset. Humans made every hiring decision. Grade A for that setting. — [arXiv 2607.28222](https://arxiv.org/pdf/2607.28222) [FULL-PART]
  - 78% chose the AI interviewer when offered the choice, but those who did had lower language and analytical scores.
  - It compares AI with human interviewers. It does not test resistance to candidates' use of AI.
  - Disclosure: after data collection, Jabarian took an unpaid role as Chief Economist at the partner firm.
- Avery, Ip, Leibbrandt and Vecci (2026): 3,296 US applicants for programmer, web designer and content creator jobs, applications from April 2024. One-way recorded interviews cut continuation "by around 53% (45pp)"; a live online interview cut it by 20% (17pp). Among applicants with top-10% experience, 89% continued with no interview, 78% with a live one and 36% with a recorded one. Women were 5.1 points less likely than men to complete the recorded version. The live arm had only 94 people. Grade A on drop-out. — [Monash WP 2026-05](https://www.monash.edu/__data/assets/pdf_file/0009/4296042/wp05-26.pdf) [FULL-PART]
  - AI-scored shortlists held over 10 points more women and over 7 points more under-represented minorities than human-scored ones. AI scores predicted a new job within 12 months better than human scores, but explained only about 2% of the variation, and the outcome is getting any job, not doing it well.

**Coding tests**

- When firms adopted coding tests (2010-2022): hires rose 7.9%, human rounds per offer fell 7.1%, the share sourced through traditional channels fell 7.7%, and hires' average education fell 0.20 SD. Quality "remains similar". Matched event study, so grade B; firms planning to grow may have chosen to adopt. — [Ramani and Zhang 2026, section V](https://arxiv.org/pdf/2612.38607) [FULL-PART]
  - Not a simple fairness win: average **experience** of hires rose, the effect on minority share is null, and the female-share estimate is negative with a pre-trend the authors flag.
- Remote cheating: 32 usable mock interviews. ChatGPT users passed 73% on verbatim LeetCode questions (n = 11), 67% on modified ones (n = 9) and 25% on custom questions (n = 12), against 53% normally. No interviewer raised cheating as a concern. Audio only, company-run, older model. Grade C. — [interviewing.io](https://interviewing.io/blog/how-hard-is-it-to-cheat-with-chatgpt-in-technical-interviews) [PAGE; undated on the page, press coverage is from early 2024]
- Gender gaps grew with face-to-face contact: across 60,000 mock coding interviews women's ratings were 12% of a standard deviation lower; when only the code was rated, there was no gap, whether or not the name was shown. This supports scoring the work separately from the person. Grade A for the code-rating experiment. — [Amer, Craig and Van Effenterre 2024](https://docs.iza.org/dp17077.pdf) [FULL-PART]

**Verified credentials**

- South Africa: assessing young jobseekers' skills and giving them certificates they could show employers raised employment by 17% (5 points). Results given only to the jobseeker had smaller effects. Grade A, but for entry-level general skills, before generative AI. — [Carranza, Garlick, Orkin and Rankin 2021](https://docs.iza.org/dp14529.pdf) [FULL-PART]
  - The employer-side audit effects are small: a public certificate made any response 1.6 points more likely.

**Paid trials and company accounts (all grade C or D)**

- Applied Intuition (22 July 2026) kept a no-AI screen: "Keep our technical phone screen as is", a 45-minute coding task. It moved AI use to the onsite. In a 30-candidate trial of the new onsite, 86% said it gave a better read on candidates. That is interviewer opinion, not performance. — [Applied Intuition](https://www.appliedintuition.com/engineering-blog/hiring-engineers-age-of-agents) [PAGE]
- Kapwing (14 May 2025) shows the drift the essay describes: "In the last year, we've hired 5 people, and 4/5 were referrals." It now requires cameras on and probes past work in detail. — [Kapwing](https://www.kapwing.com/blog/how-ai-is-changing-our-startups-recruiting-process/) [PAGE]
- Automattic: for some roles, a project or "a longer trial of up to 20 hours using real work to check mutual fit." The page as fetched does not say it is paid; a search summary of the same page says a paid 5-40 hour project. Recheck before citing. — [Automattic](https://automattic.com/how-we-hire) [PAGE]

### Inferences

Options for a leader, combining the evidence above. The "use" column is my judgement.

| Option                                                                                           | Grade                                                         | Still works with AI?                           | Main weakness                                     | Use                                |
| ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------- | ---------------------------------------------- | ------------------------------------------------- | ---------------------------------- |
| Short live conversation with fixed questions and a scoring guide, about the candidate's own work | A for structure in general; untested as an engineering screen | Plausible; hidden AI help is possible remotely | Interviewer time; some drop-out                   | Best-supported default             |
| Short supervised work sample                                                                     | A in general (.33); untested with AI                          | Plausible if supervised and custom             | Score gaps by race; time cost                     | Pair with the above, keep it short |
| AI-led two-way interview                                                                         | A design, small samples                                       | Not directly tested                            | 75% did not complete; vendor-linked; legal duties | Pilot, with a human route          |
| One-way recorded video                                                                           | A on harm to completion                                       | Not tested                                     | Loses strong applicants and more women            | Avoid as a default                 |
| Unsupervised online test or take-home                                                            | Was useful to 2022                                            | Weak                                           | AI can complete it                                | Do not rely on alone               |
| Paid trial                                                                                       | Old, thin                                                     | Plausible                                      | Excludes people who cannot take time off          | Late stage only                    |
| Portfolio                                                                                        | No outcome study found                                        | Doubtful alone                                 | Rewards spare time                                | Discussion prompt only             |
| Verified credential                                                                              | A in a distant setting                                        | Yes, if the test was supervised                | May recreate pedigree                             | One accepted route among several   |

- Every extra step moves cost to applicants. A candid essay should say so.

### Gaps

- No study found of supervised work samples, paid trials or portfolios as engineering screens in the AI era.
- No reliable rate of cheating in live interviews. Figures in the press are anecdotes or vendor claims.
- Nejad and colleagues (Journal of Labor Economics, 2026) reportedly find AI-improved letters did not raise interview invitations. Seen only in [search results](https://research.tilburguniversity.edu/en/publications/labor-market-signals-the-role-of-large-language-models-2/).

## What happens when employers drop a screen or a degree requirement without replacing it?

### Takeaway

Deleting a requirement changes the advert more than it changes who is hired. Removing information can also push employers towards group stereotypes, though the best-known evidence for that, on ban-the-box, is now contested. No study found observes firms dropping a broken coding test.

### Cited Findings

- Burning Glass Institute and Harvard Business School (February 2024): roles that dropped a degree requirement raised the share of hires without a degree by about 3.5 points. Because only 3.6% of roles did so, the gain "has borne out in not even 1 in 700 hires last year", about 97,000 of 77 million. 11,332 matched roles at large US firms. Grade B/C (matched comparison, not randomised). — [Skills-Based Hiring, PDF](https://cdn.prod.website-files.com/693f37195f5b90aff2c22f0a/69791db139a984e4335f8032_Skills-Based%2BHiring%2B02122024%2BvF.pdf) [FULL-PART]
  - About 45% of firms changed "in name only"; about a fifth slid back; "nearly all" of the change came from 37% of firms.
  - "successful adoption of Skills-Based Hiring involves more than simply stripping language from job postings."
  - Non-degree hires in those roles had two-year retention of 58% against 48% for degree-holding colleagues. The report is inconsistent about scope: the summary limits this to "Leader" firms, a later page does not. Retention is not performance.
- Agan and Starr: about 15,000 fictitious applications in New Jersey and New York City. After the criminal-record question was removed, the white-Black callback gap at affected employers grew from about 7%. The 2016 version I opened says to 45%; the published abstract says 43%. Use 43% and cite the journal. Grade A for callbacks. — [2016 version](https://conference.nber.org/conf_papers/f88761/f88761.pdf) [FULL-PART]; [QJE 2018 record](https://econpapers.repec.org/RePEc:oup:qjecon:v:133:y:2018:i:1:p:191-235.) [ABSTRACT; 43% seen in a search summary, not in my page fetch]
- Doleac and Hansen (2020): ban-the-box cut employment of young, low-skilled Black men by 3.4 points (5.1%). — [JOLE record](https://econpapers.repec.org/RePEc:ucp:jlabec:doi:10.1086/705880) [SEARCH; NBER refused the PDF]
- **Challenged by** Burton and Wasser (August 2025): after fixing miscoded laws, the original survey still gives similar results, but a much larger one now "fail[s] to reject the null hypothesis of no effect", "indicating a lack of robustness across datasets." — [Census CES-WP-25-58](https://www2.census.gov/ces/wp/2025/CES-WP-25-58.pdf) [ABSTRACT]
- **Also challenged by** Kaestner and Wang (2024), who report no systematic association with employment of low-educated men. — [NBER 32273](https://www.nber.org/papers/w32273) [SEARCH; page refused]
- Hoffman, Kahn and Li (QJE 2018), 15 firms hiring low-skilled service workers: "managers who appear to hire against test recommendations end up with worse average hires." Grade B. — [QJE record](https://econpapers.repec.org/RePEc:oup:qjecon:v:133:y:2018:i:2:p:765-800.) [PAGE]. An April 2015 draft puts the gain in tenure from testing at about 15%, but is marked "do not cite"; I could not open the published text to confirm it.
- After 2023, for entry-level roles in occupations with few hard-to-fake signals, firms used more referrals and recruiters, asked for more experience and education, interviewed harder and hired less. Online applications fell from 72% to 59% of hires between 2023 and September 2026. — [Ramani and Zhang 2026](https://arxiv.org/pdf/2612.38607) [FULL-PART]. Preprint; hires are from Glassdoor reports; white-collar firms are over-represented.

### Inferences

- The defensible claim: "remove a signal without putting a better one in its place, and people fall back on what they can still see". Ban-the-box is an analogy about race and criminal records in low-wage work. It is not evidence about engineers.
- If the essay uses ban-the-box, use the callback experiment and say the employment effects are disputed. Citing Doleac and Hansen alone would overstate the case.
- Ramani and Zhang study signals being eroded and tests being adopted. They do **not** study firms dropping a test. "A leader who drops a broken test falls back on networks" is an inference from their results and should be worded as one.
- Hoffman, Kahn and Li support committing to a scoring rule before seeing names, but only where the test is valid.

### Gaps

- No causal study found of dropping degree requirements on who gets hired. A registered trial, ["From Degrees to Skills"](https://www.socialscienceregistry.org/trials/16070), covers entry-level software roles; I found no published results [SEARCH].

## What about lotteries, anonymised applications and application limits?

### Takeaway

Application limits and anonymised applications have been field-tested; hiring lotteries have not, as far as I could find. A soft cap cut applications without hurting hiring. Anonymising has mixed results and once backfired.

### Cited Findings

- **Soft cap (tested, grade A in an online freelance market).** Horton and Vasserman paused openings at 50 applicants or five days unless the employer clicked for more. 45,742 openings, from November 2013. Applicants fell 11%; about 41% of openings were filled in both groups; no detectable change in match quality. Only about 7% of employers asked for more. — [Horton and Vasserman, 2021 draft](https://john-joseph-horton.com/papers/autopause.pdf) [FULL-PART]. A [2024 version with Watt](https://john-joseph-horton.com/papers/reducing-congestion-in-labor-markets-a-case-study-in-simple-market-design/) exists; not opened.
- **Anonymised CVs, France (grade A).** About 600 volunteer firms. Anonymising **widened** the interview gap against minority candidates by 10.7 points. The authors explain this by which firms volunteered and because hiding identity "prevents the attenuation of negative signals when the candidate belongs to a minority." — [Behaghel, Crépon and Le Barbanchon 2014](https://docs.iza.org/dp8517.pdf) [FULL-PART]
- **Anonymised applications, Gothenburg (grade B).** Raised interview chances for women and people of non-Western origin. Women also got more job offers; "no such effect is found for immigrants." — [Åslund and Nordström Skans 2007](https://www.ifau.se/globalassets/pdf/se/2007/wp07-31.pdf) [ABSTRACT]
- **Lotteries (not tested in hiring).** The case is made on fairness grounds: Jain, Creel and Wilson argue that scarce opportunities allocated by machine scores should involve randomness. Grade D. — [arXiv 2404.08592](https://arxiv.org/pdf/2404.08592) [ABSTRACT]
- Closest data: a simulation on summer youth jobs found that "placing just 30% of positions by lottery can improve both equity and efficiency." A matching algorithm run on platform data, not a trial. — [Modestino et al. 2025](https://docs.iza.org/dp17737.pdf) [ABSTRACT]

### Inferences

- A cap needs care. First come, first served favours people who hear early, which can bring networks back in. A fixed window plus random choice among those who meet the stated minimum avoids that. This design is my suggestion and is untested.
- A lottery is only as fair as the threshold before it. Its honest selling point: it admits that the CV cannot rank the middle of the pile.
- It also gives a leader a cheap test. Interview a few randomly chosen qualified applicants and compare them with the usual picks.
- Anonymising does not fix unreadable applications. It hides names; it does not add information.

### Gaps

- No evaluation found of UK Civil Service name-blind recruitment, and none of caps at ordinary employers since 2023.

## What are the legal and practical limits on screening tools?

### Takeaway

In the UK, EU and parts of the US, software that ranks or rejects applicants brings duties to explain, check for bias and provide real human review. The rules changed several times in 2026. This is a summary for an essay, not legal advice.

### Cited Findings

- **EU.** AI systems "to analyse and filter job applications, and to evaluate candidates" are high-risk. — [AI Act, Annex III, point 4](https://artificialintelligenceact.eu/annex/3/) [PAGE]. Those duties were due on 2 August 2026 and now apply from **2 December 2027**. — [Regulation (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng/xhtml) [relevant text read directly]
- **UK.** New automated-decision rules (Articles 22A to 22D UK GDPR) have applied since 5 February 2026. Final regulator guidance was published on 9 December 2026: "meaningful human involvement cannot be a token gesture or a rubber stamp". Preset yes/no questions on mandatory requirements are not automated decision-making where a human sets the questions and required answers. — [Lewis Silkin, 17 December 2026](https://www.lewissilkin.com/insights/2026/12/17/automated-decision-making-under-the-uk-gdpr-icos-final-guidance-102of3y) [PAGE for the guidance; commencement date SEARCH]
- The regulator's March 2026 report, from over 30 employers, reportedly found many were probably making solely automated decisions while believing humans decided. — [ICO, Recruitment Rewired](https://ico.org.uk/about-the-ico/what-we-do/recruitment-rewired/) [SEARCH; the ICO site refused my fetches]
- **US, California.** Since 1 October 2025, rules clarify that discriminatory automated-decision tools can breach state law, and records must be kept for at least four years. — [Civil Rights Council](https://calcivilrights.ca.gov/2025/06/30/civil-rights-council-secures-approval-for-regulations-to-protect-against-employment-discrimination-related-to-artificial-intelligence/) [PAGE]
- **US, Colorado.** The 2024 AI Act was repealed and replaced. The new law takes effect on 1 January 2027, with notice, an explanation within 30 days of an adverse outcome, and human review on request. — [Skadden](https://www.skadden.com/insights/publications/2026/06/colorado-repeals-and-replaces-its-ai-act) [PAGE, June 2026; it says the date depends on rulemaking, which I did not check]
- **US, New York City.** Law 144 requires bias audits. A state audit of 2 December 2025 criticised its enforcement. — [State Comptroller](https://www.osc.ny.gov/state-agencies/audits/2025/12/02/enforcement-local-law-144-automated-employment-decision-tools) [SEARCH; page refused]
- **US, courts.** In _Mobley v. Workday_, an age-discrimination case over screening software, the judge refused an early appeal on 2 July 2026, noting "thousands of opt-ins". No ruling on whether the tools discriminated. — [Order, Dkt. 376](https://storage.courtlistener.com/recap/gov.uscourts.cand.408645/gov.uscourts.cand.408645.376.0.pdf) [read directly; later docket entries not checked]

### Inferences

- A human scoring a structured conversation avoids most AI-specific duties. Ordinary discrimination law still applies to any screen, including a referral-only one.
- A timed or AI-led screen needs an alternative route for disabled applicants. I did not research the detailed duties.

### Gaps

- UK Equality Act and US federal guidance on tests were not researched. Law-firm summaries should be replaced by primary texts if the essay leans on them.

## How does this sit with "Stop Testing What the Agent Does Best"?

### Takeaway

No direct contradiction, but one claim needs careful handling and two should be extended.

### Cited Findings

- The essay says: "I have not found a published validity figure for any AI-era interview format." This remains true for job performance and for interviews where the candidate uses AI. It needs narrowing for AI-**led** interviews: Aka et al. publish predictive accuracy for a later human interview, and Jabarian and Henkel report retention for customer service hires. — [Aka et al.](https://arxiv.org/pdf/2507.08029); [Jabarian and Henkel](https://arxiv.org/pdf/2607.28222)
- The essay favours replacing the timed puzzle. Ramani and Zhang show coding tests once shifted sourcing towards online applicants and lowered the education level of hires. The new essay can say the old test did a social job as well as a technical one. — [Ramani and Zhang](https://arxiv.org/pdf/2612.38607)
- Applied Intuition is a counter-example: it kept a no-AI coding task as its screen and moved AI use to the onsite. — [Applied Intuition](https://www.appliedintuition.com/engineering-blog/hiring-engineers-age-of-agents)

### Inferences

- Already covered there, so do not repeat at length: Sackett's headline figures, Anthropic's take-home, Canva, Meta, Google, Karat, Rivera on cultural fit, and Behroozi on whiteboard stress. New here: years of experience at .07, group score gaps, and everything on sourcing.
- The entry in `article_ideas.md` is accurate on the figures I checked (72% to 59%; education falling). Two additions: coding tests also raised the experience of hires and did not change minority share, and the paper does not observe firms dropping a test.
- Suggested position the evidence will bear: publish the minimum, cap or time-box applications, choose at random or by a scored rule among those who meet it, give each a short live structured conversation, treat referrals as one more way in that faces the same screen, and check a year later who was missed. Each part has some support. The whole has not been tested.

### Gaps

- Evidence on referrals themselves was outside this assignment.
