# Employer behaviour: how hiring channels and screening have changed since 2023

Research date: 30 December 2026. "Opened" means the page or PDF itself was read. Anything taken from a secondary report is marked. No survey here is a random sample of software engineering employers.

**Source types used below**
- **Academic:** Ramani and Zhang (MIT, working paper, not peer reviewed); two Freelancer-type platform papers on arXiv (abstracts only read).
- **Government or professional body:** Jobs and Skills Australia (JSA); CIPD (UK HR body, fieldwork by YouGov, report produced with recruiter Omni RMS); Institute of Student Employers (ISE, UK employer membership body).
- **Vendor customer data (measured, but only their own customers):** Ashby, Greenhouse, Gem, BambooHR, isolved, all of which sell applicant tracking or recruiting software. Ashby, Greenhouse and Gem also sell AI screening or fraud detection, so they gain from a "flood" story.
- **Anecdote:** Pragmatic Engineer interviews, company talks and blogs.

## How far have application volumes per job risen, and how much is AI rather than a weaker job market?

### Takeaway
Volumes roughly doubled to tripled between 2021/22 and 2024/25 in several separate datasets, then flattened in 2025-26. No source found splits the rise between AI and the job market. The timing argues against AI as the sole cause: much of the rise came before AI application tools were common, and alongside layoffs and fewer openings.

### Cited Findings
**Measured, vendor customers**
- Ashby: "Applications per Hire tripled from 2021 to 2024 and remained above 300 throughout 2025"; 291 in Q1 2026 against "roughly 100 in early 2021". 109M applications, 247K jobs, Jan 2021 to Mar 2026. Published 28 Apr 2026. — [Ashby Recruiter Productivity](https://www.ashbyhq.com/talent-trends-report/reports/2023-recruiter-productivity-trends-report)
- Ashby, per job: weekly applications per job rose 207% for business roles and 161% for technical roles from January 2021 to January 2024. Sample described as predominantly US-based tech companies of 1 to 1,500 employees. — [Ashby Applications Per Job](https://www.ashbyhq.com/talent-trends-report/reports/2023-trends-report-applications-per-job)
- Greenhouse: applications per job "climbed from roughly 115 in 2022 to 244 in 2025"; applications per recruiter rose 411.8% **while recruiter teams shrank 55.6%**. 640M applications, 6,000+ organisations, March 2026. Read in Greenhouse's own summary file, not the gated report. — [Greenhouse](https://www.greenhouse.com/llms.txt)
- Greenhouse, US, year to August 2026: "Applications stayed flat, but hires rose 27.7%." 161.8M applications, 9,473 companies. — [Greenhouse Hire Standard, US](https://greenhouse.com/recruiting-benchmarks)
- Gem: recruiters handle 93% more applications than in 2021, with recruiting headcount down 14%. 165M applications, 1.2M hires, June 2021 to May 2025. — [Gem](https://www.gem.com/blog/key-takeaways-from-the-2026-recruiting-benchmarks-report)
- BambooHR: applicants per posting rose from about 46 in 2021 to 95 in 2025, while the monthly hiring rate fell from 4.5% to 2.8%. — [BambooHR](https://www.bamboohr.com/resources/data-at-work/data-stories/state-of-hiring-2026)

**On cause**
- Ashby's own explanation in its 2023 analysis was the job market: "1) the reduction in total roles currently available, and 2) the 150,000 people in the US in tech impacted by layoffs in 2022." — [Ashby Applications Per Job](https://www.ashbyhq.com/talent-trends-report/reports/2023-trends-report-applications-per-job)
- By February 2026 Ashby described both: "What first started as a rush of available talent in the market has only grown through the ease of applying with AI and the flood of fraudulent candidates". — [Ashby Startup Hiring](https://www.ashbyhq.com/talent-trends-report/reports/startup-hiring)
- Gergely Orosz, after speaking with 30 tech hiring managers and 3 recruiters: "I haven't found AI to be the main thing to blame for the strange market." (7 Oct 2025) — [Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/state-of-the-tech-market-in-2025-hiring-managers)
- About two-thirds of job seekers report using AI in job search (authors' tabulation of a separate survey); 59% in the authors' own survey use it for resumes and cover letters. — [Ramani and Zhang](https://whitneyzhang.com/adversarial-hiring/)
- LinkedIn's CEO, September 2026: job seekers send 30% more applications than before the pandemic. — [Fortune](https://fortune.com/2026/09/30/linkedin-ceo-dan-shapero-says-job-seekers-sending-out-30-more-applications-pre-pandemic-harder-know-who-can-do-job/)

### Inferences
- "Applications have tripled" is true for Ashby's customers from a 2021 low point, when hiring was unusually hot. It should not be presented as an AI effect or as a rise since 2023.
- Some of the pressure recruiters feel comes from recruiter cuts, not applicants. Greenhouse's per-recruiter figure mixes the two.
- AI's better-supported effect is on what an application tells you, not on how many arrive (next section).

### Gaps
- No credible estimate found of the share of the increase due to AI.
- LinkedIn's "11,000 applications a minute, up 45%" (New York Times, June 2025) was seen only in secondary coverage. Do not cite as verified.
- Greenhouse publishes differing series (search results also showed 95 per job for 2025, and a UK series of 99 to 183). Name the edition if used.

## Is the share of hires from referrals, recruiters, agencies and campus rising?

### Takeaway
The sources conflict. US Glassdoor data shows a clear move away from online applications since 2023. Ashby's customer data shows the opposite, with referral share down since 2021. Australian official data and CIPD's UK survey show no referral rise. "Who you know counts again" is supported by one strong new paper and many engineering-manager accounts, but not by the applicant tracking data.

### Cited Findings
**Shows a shift to people-based channels**
- Ramani and Zhang, "Adversarial Hiring", MIT job market paper, 7 Dec 2026 (PDF opened): "firms have reverted to traditional sourcing channels like referrals and recruiters; Figure 1b shows the share of hires from online applications in Glassdoor data has declined from 72% to 59% since 2023." US only, composition-adjusted, 2026 to September. — [Paper](https://whitneyzhang.com/adversarial-hiring/)
- Sample: 700,000 Glassdoor interview reports, nearly 10,000 firms employing at least 12% of the US workforce. The non-online group is "recruiters, referrals, college, in person, staffing agency, and other". **The 13-point fall is not a referral figure.** — [Paper](https://whitneyzhang.com/adversarial-hiring/)
- The causal result is narrower than the headline: the shift to traditional sourcing and harder interviews appears in **entry-level** roles in occupations with few verifiable credentials; "there is no change for experienced workers." — [Paper](https://whitneyzhang.com/adversarial-hiring/)
- The authors say signal erosion explains one-fifth of the *relative* slowdown in entry-level hiring since 2023. The fall in total entry-level hires (5.7%) is not statistically significant after correction. — [Paper](https://whitneyzhang.com/adversarial-hiring/)
- Co-author Ramani: Glassdoor "skews towards white-collar workers so this probably overestimates the level of online hiring". — [Ramani, Substack](https://arjunramani.substack.com/p/welcome-to-the-red-queen-economy)

**Shows referrals flat or falling**
- Ashby, April 2026: "By Q1 2026, inbound accounts for 52% of all hires, up from 38% in early 2021. Sourced and referral hires have both declined as a share of total hires over the same period." — [Ashby Recruiter Productivity](https://www.ashbyhq.com/talent-trends-report/reports/2023-recruiter-productivity-trends-report)
- Ashby, October 2025 (250K hires, Jan 2021 to June 2025): sourced (~16%) and referral (~18%) "held steady"; agency "declined slightly". Tech jobs lean more on sourcing (24%) than business roles (18%). — [Ashby Inbound](https://www.ashbyhq.com/talent-trends-report/reports/inbound)
- Ashby startups (1,200 venture-backed firms, 32K hires): referrals are 15% of hires, against 18% for all customers. — [Ashby Startup Hiring](https://www.ashbyhq.com/talent-trends-report/reports/startup-hiring)
- Shopify's head of recruiting said direct applicants are still a plurality of hires, with no statistical link between source and job performance. — [Ashby One talk](https://www.ashbyhq.com/ashby-one/2026/san-francisco/talent-trends-inside-the-data-shaping-hiring-today)
- DeepL's talent head: referrals "stayed really steady around 20, 30%" of hires; what grew was outbound sourcing, from under 10% to "30 to 40%" in two and a half years. — [Ashby One London](https://www.ashbyhq.com/ashby-one/2026/london/talent-trends)

**Snapshots with no trend**
- Gem: job boards and company marketing give about 90% of applications and about half of hires; direct sourcing 11% of hires; referrals convert at 11 times the inbound rate. — [Gem](https://www.gem.com/blog/key-takeaways-from-the-2026-recruiting-benchmarks-report)
- isolved: referrals were 23.3% of 1.1M hires, 2022 to 2025, all industries. — [isolved](https://www.isolvedhcm.com/blog/source-of-hire-report)
- Lever, Aug 2015 to July 2016 (pre-AI baseline; read via SHRM): only 38% of engineers hired had applied, the lowest of any role. — [SHRM](https://www.shrm.org/topics-tools/news/talent-acquisition/lever-study-shows-1-100-candidates-hired)

**Referral advantage per candidate**
- Ashby (38M applications, 2021 to 2024): referrals were 1% of applications; 40% of referred candidates got an interview. Inbound offer rates fell from 7 in 1,000 to 2 in 1,000. — [Ashby Referrals](https://www.ashbyhq.com/talent-trends-report/reports/referrals)

**Recycled statistic: "7% of applicants, 40% of hires"**
- It is attributed to Jobvite, a recruiting software vendor, in undated secondary articles. — [Social-Hire](https://social-hire.com/blog/recruitment/jobvite-data-confirms-what-we-all-suspected-referrals-are-the-leading-source-of-candidate-hires)
- Jobvite's 2012 index of 600-plus customers, as reported at the time, gave 44% of new hires from referrals. — [ERE](https://www.ere.net/articles/need-any-more-proof-job-referrals-are-really-important)

### Inferences
- The two main series can both be right. Glassdoor asks candidates (US, white-collar, larger firms); Ashby logs the source recorded by its customers (tech-heavy, smaller). They also use different start dates: Ashby's rise in inbound happened mostly between 2021 and early 2023, and it has been roughly level at 50 to 52% since. Glassdoor's fall starts in 2023.
- Individual odds and overall share are different claims. A referral now beats a cold application by more, because cold odds fell. That does not mean more jobs are filled by referral.
- Where a rise is visible in tech, recruiter outreach looks at least as important as referrals.
- The 7%/40% figure is about 14 years old and predates AI. Avoid it, or use it only as an example of a zombie statistic.

### Gaps
- **New York Fed:** no post-2023 source-of-hire figures found. The MIT paper says comparable SCE data is available for 2013 to 2021 only, where it tracks Glassdoor closely.
- The paper does not appear to publish referrals separately from recruiters over time. Its full appendix was searched, not read line by line.
- LinkedIn publishes no source-of-hire series that I found. Gem's full report and any channel trend in it are gated.
- The original Jobvite document for 7%/40% was not located.

## What are engineering employers reported to be doing?

### Takeaway
Well documented: giving up on or deprioritising inbound, more outbound sourcing, in-person rounds, application caps and checks for fake candidates. Formal "referral-only" roles or closed public postings at named companies were not found, beyond anonymous accounts.

### Cited Findings
**Turning away from inbound (anecdote, engineering-specific)**
- Mike Julian, CEO of DuckBill Group: "We get about 1,000 applications a day on inbound and maybe two of them are even relevant"; "All of our recent hires have been via network and us reaching out to folk on LinkedIn." (7 July 2026; 50+ interviewees) — [Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/tech-jobs-market-in-2026-part-3-hiring)
- Director of Engineering, Canada: "We are a small company and gave up on inbound hiring. We got too many AI applications." — [Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/tech-jobs-market-in-2026-part-3-hiring)
- A startup hiring manager in India "turned off the job postings for inbound" on LinkedIn. A recruiter at a listed US fintech, 30+ engineers hired that year, put inbound at "around 10%" of hires, with the majority sourced. — [Pragmatic Engineer, Oct 2025](https://newsletter.pragmaticengineer.com/p/state-of-the-tech-market-in-2025-hiring-managers)
- Named volumes: Paces, 23,000 applications in 30 days for 8 New York roles; a Spotify engineering manager, 1,700 in 15 hours. — [Pragmatic Engineer, Oct 2025](https://newsletter.pragmaticengineer.com/p/state-of-the-tech-market-in-2025-hiring-managers)
- **Counter-example:** a Series B head of engineering in Seattle had 800 resumes in three months that "are not low-quality either". — [Pragmatic Engineer, July 2026](https://newsletter.pragmaticengineer.com/p/tech-jobs-market-in-2026-part-3-hiring)

**In-person interviews**
- Google's CEO said it is reintroducing "at least one round of in-person interviews"; McKinsey asks for at least one in-person meeting before an offer. Read in Entrepreneur, which cites the Wall Street Journal and the Lex Fridman podcast (2025). — [Entrepreneur](https://www.entrepreneur.com/business-news/google-mckinsey-reintroduce-in-person-interviews-due-to-ai/496041)

**Application caps**
- Google: "You can apply to up to three jobs within a rolling 30 day window." The page does not link this to AI, and forum posts suggest a cap predates it. — [Google Careers Help](https://support.google.com/googlecareers/answer/6095391?hl=en)

**Fake candidates**
- Amazon's security chief: "We've stopped more than 1,800 suspected DPRK operatives from joining since April 2024", with 27% more such applications quarter over quarter. — [NBC News](https://www.nbcnews.com/world/north-korea/north-korea-agents-amazon-jobs-laptop-farms-ai-rcna250627)
- Kapwing now requires cameras on for intro calls and no longer treats written answers as a sign of enthusiasm. — [Kapwing](https://www.kapwing.com/blog/how-ai-is-changing-our-startups-recruiting-process/)

**More screening effort (measured)**
- Ashby: technical roles average 17.6 interviews per hire, up 52% on 2021. — [Ashby Recruiter Productivity](https://www.ashbyhq.com/talent-trends-report/reports/2023-recruiter-productivity-trends-report)

**Evidence that written applications lost signal**
- AI-written edits to LinkedIn text cut its added power to predict next-job wage by 17.5%; human edits did not. — [Ramani and Zhang](https://whitneyzhang.com/adversarial-hiring/)
- On an online labour platform, the link between cover letter tailoring and callbacks fell 51% after an AI writing tool launched; employers shifted to signals such as work history. — [arXiv 2509.25054](https://arxiv.org/abs/2509.25054)
- A model based on Freelancer-type platform data simulates that, with written signals useless, top-fifth workers are hired 19% less often and bottom-fifth 14% more. This is a simulation, not an observed outcome. — [arXiv 2511.08785](https://arxiv.org/abs/2511.08785)

### Inferences
- The engineering accounts lean strongly towards networks, but the interviewees are Pragmatic Engineer readers and contacts, skewed to senior roles. The MIT paper finds the shift in entry-level roles. The two should not be merged into one claim.

### Gaps
- LeadDev: only a talk abstract was readable (Jennifer Wadella on hiring a Principal Engineer in 2026). No data taken from it.
- FT ("Why recruiting is going retro in the age of AI", Aug 2026), WSJ and The Economist (Jan 2026) exist per the MIT paper's footnote, but were not opened.
- No measured data found on how many engineering employers have closed public postings.

## What do candidates report, particularly juniors, career changers and people without networks?

### Takeaway
Experienced engineers say cold applications go unanswered and referrals get interviews. Data specific to juniors, career changers and people without networks is thin. The strongest evidence that they lose out is the MIT paper, plus UK work on social background.

### Cited Findings
- Principal Engineer, 10 years' experience, US: "Referrals are a lifeline. It's impossible to get interviews for Staff or Principal Eng positions by cold applying." Software engineer, Amsterdam: 30 to 40 handcrafted applications, no replies; the interview came from a recruiter's message. — [Pragmatic Engineer, July 2026](https://newsletter.pragmaticengineer.com/p/tech-jobs-market-in-2026-part-3-hiring)
- Times are "reportedly tougher for candidates who took career breaks, are self-taught, or are native mobile engineers." The same article reports some firms resuming junior hiring. — [Pragmatic Engineer, 2025 part 3](https://newsletter.pragmaticengineer.com/p/tech-jobs-market-2025-part-3)
- MIT authors: those hurt most "are entry-level workers with fewer credentials and less access to traditional hiring networks, like recruiters and referrals." They advise entry-level workers to put more effort into seeking referrals. — [Ramani and Zhang](https://whitneyzhang.com/adversarial-hiring/)
- **Counter-evidence:** asked what most helped them land a first developer job, 8% of juniors said networking or referrals, against 19% for own projects and 18% for internships; 28% had no job yet. 1,059 juniors, 77 countries, April 2026. BairesDev sells outsourced developers. — [BairesDev](https://bairesdev.com/files/Dev_Barometer_Q2_2026_Data_Deck.pdf)
- UK survey of 5,000 graduates: poorer graduates earned about half as much in their first job, partly because they applied for fewer roles and lacked family connections. The reprint's date was not visible, and it appears to predate this period. — [Guardian via Inkl](https://www.inkl.com/news/disadvantaged-graduates-earn-half-as-much-as-privileged-peers-in-first-job)

### Inferences
- If hiring moves to networks, the cost falls on people without them. This is well reasoned but not measured for software engineers.

### Gaps
- No survey found that compares outcomes for engineers with and without networks since 2023.
- A 2026 Graduate Futures Institute and University of Leicester report on social capital surfaced in search; the page would not load, so its figures are not used.

## Is there UK, Australian or European evidence?

### Takeaway
Yes, and some of it is better than the US vendor data. It confirms more applicants and more unsuitable ones. It does not show a clear rise in referrals.

### Cited Findings
**Australia (government survey, all industries)**
- Employers using word of mouth: 31% in 2021, 30% in 2022. — [JSA recruitment methods](https://www.jobsandskills.gov.au/sites/default/files/2023-05/recruitment_methods_-_australia_3.pdf) In 2025 it was 25%, while online job boards rose from 46% (2016) to 58%. — [JSA, Feb 2026](https://www.jobsandskills.gov.au/sites/default/files/2026-02/reos_spotlight_-_successful_recruitment_methods.pdf)
- Among employers who filled a vacancy in 2025, job boards were the successful method for 40% and word of mouth for 24%. — [JSA, Feb 2026](https://www.jobsandskills.gov.au/sites/default/files/2026-02/reos_spotlight_-_successful_recruitment_methods.pdf)
- Employers getting at least 5 applicants per vacancy rose from 45% in late 2022 to 70% in October 2026, levelling off in 2025 and 2026. JSA links this to labour supply and rising unemployment. — [JSA, Nov 2026](https://www.jobsandskills.gov.au/sites/default/files/2026-11/supply_apply_-_an_analysis_of_applicants_per_vacancy.pdf)

**United Kingdom**
- CIPD (1,014 employers, April to May 2026): 58% saw more unsuitable applicants and 33% more suitable ones. 27% of those recruiting reported "excessive" use of generative AI in applications. — [CIPD 2026](https://www.cipd.org/globalassets/media/knowledge/knowledge-hub/reports/2026-pdfs/9218-resource-and-talent-planning-2026-report-web.pdf) In 2024 the first two figures were 52% and 34%. — [CIPD 2024](https://cipd.org/globalassets/media/knowledge/knowledge-hub/reports/2024-pdfs/8662-resource-and-talent-planning-2024-report-web.pdf)
- Employers naming referral schemes among their most effective attraction methods: 27% in 2024, 24% in 2026. Personal referrals or recommendations were a source of new staff at 39% of hiring organisations in 2026, 46% in the private sector. — [CIPD 2026](https://www.cipd.org/globalassets/media/knowledge/knowledge-hub/reports/2026-pdfs/9218-resource-and-talent-planning-2026-report-web.pdf), [CIPD 2024](https://cipd.org/globalassets/media/knowledge/knowledge-hub/reports/2024-pdfs/8662-resource-and-talent-planning-2024-report-web.pdf)
- CIPD reads falling use of video and telephone interviews as suggesting "that organisations are reverting to face-to-face interviews." — [CIPD 2026](https://www.cipd.org/globalassets/media/knowledge/knowledge-hub/reports/2026-pdfs/9218-resource-and-talent-planning-2026-report-web.pdf)
- ISE: 86 applications per graduate vacancy in 2022/23, then 140 for two years; 155 mainly large employers. — [ISE 2025](https://ise.org.uk/knowledge/insights/492/apprenticeships_rise_as_graduate_vacancies_drop_8) A student newspaper gives 141 for 2026. — [The Boar](https://theboar.org/2026/10/graduates-apply-for-school-leavers-jobs-as-hiring-dries-up)
- ISE 2026, as reported by Wonkhe: employers are adding automated eligibility checks, limits on roles per applicant and shorter application windows. — [Wonkhe](https://wonkhe.com/wonk-corner/a-slightly-better-outlook-for-graduate-jobs)

**Europe**
- Ashby EMEA: applications per hire doubled from 2021 to 2026, against a tripling across all customers. Recruiters there suggest fake candidates "have begun to subside". — [Ashby EMEA](https://www.ashbyhq.com/talent-trends-report/reports/emea-recruiter-productivity)
- Orosz's interviewees in Germany, the UK, Finland and Switzerland report the same noise, and his summary says fake applicants are a bigger issue outside the US. That conflicts with Ashby's EMEA comment. — [Pragmatic Engineer, July 2026](https://newsletter.pragmaticengineer.com/p/tech-jobs-market-in-2026-part-3-hiring)

### Inferences
- Australian data is about all jobs, many of them low-skilled, so it cannot rule out a shift in software. It does show that a return to word of mouth is not economy-wide there.
- The 27% to 24% CIPD change is small and may be sampling noise. "No rise" is the safe reading.

### Gaps
- No Australian or UK source-of-hire data specific to software engineers.
- ISE's own 2026 report was not opened; 2026 figures are secondary.

## Addendum: Glassdoor, January 2026 (full text supplied by Lee, 2026-12-30)

Source: Chris Martin, "AI has not killed the online job application yet", Glassdoor, 12 January 2026, https://www.glassdoor.com/blog/ai-has-not-killed-online-job-applications/. Read as pasted text; charts not seen. This replaces the figures taken from HR Dive and resolves the unverified "flat since 2020" search summary: confirmed.

- Online applications: 53% of interviews in 2012, 76% in 2023 (peak), 75% in 2024, 66% in 2025. Offers: 51%, 73%, 70%, 60%.
- Recruiter-sourced: 8.6% in 2023 to 14.8%, "more than half of the share that online applications gave up".
- Referrals: 7.9% of interviews and 10.2% of offers (July 2024 to July 2025). "Proportions are down slightly since 2012, but have held steady since 2020." Referred interviews 35% more likely to end in an offer than online ones (correlational).
- Information technology: 65% online, 11% referral, 18% recruiter outreach. "referrals and recruiter outreach lead to a larger share of interviews in tech than in any other sector". Sector, not occupation.
- Method: 1.24 million reviews, January 2012 to July 2025, logistic regressions with occupation, industry, month, year and site-change fixed effects; 2025 percentages adjusted. Self-reported by Glassdoor users.
- Limits: the AI explanation is asserted, not tested. The claim that applications per job are three times the 2017 level has no source or method in the text.
