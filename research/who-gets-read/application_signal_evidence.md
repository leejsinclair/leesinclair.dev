# Has generative AI made written job applications less informative, and what did that do to who gets hired?

Notes compiled 30 December 2026. "Own calculation" and "read off the chart" mark figures the papers do not print. Appendix figure numbers follow the PDF; from C19 onward the HTML version numbers them one higher (PDF C26 = HTML C27).

## Anchor paper: what Ramani and Zhang, "Adversarial Hiring", measured and found

### Takeaway

The paper gives good evidence that AI edits make LinkedIn text less predictive of later wages. It gives suggestive, quasi-experimental evidence that entry-level hiring in "low-legibility" occupations then moved toward non-online channels and more experienced, better-educated hires. It does **not** isolate referrals: "traditional sources" pools referrals, recruiters, college, staffing agencies and more, and the entry-level sourcing effect shows up almost entirely in January to September 2026.

### Cited Findings

**Status and reading**

- Preprint, submitted 23 December 2026, 126 pages, first draft October 2026. No journal or peer review is stated. — [arXiv abstract](https://arxiv.org/abs/2612.38607)
- Read: abstract, Sections I and III to VII, the theory setup (part of Section II), Appendix C notes and selected figures, Tables 1 to 3 and D3 to D8. Proofs and labelling prompts were only skimmed. — [HTML](https://arxiv.org/html/2612.38607v1), [PDF](https://arxiv.org/pdf/2612.38607v1)

**What is measured**

- _Application text:_ not measured. "We do not have access to actual job applications across the labor market, so we instead use text on LinkedIn." (Section IV.A) — [HTML](https://arxiv.org/html/2612.38607v1)
- _Interview process:_ 698,019 US Glassdoor interview reports, 9,689 firms (Table 1). Source, difficulty (1 to 5) and duration are self-reported and optional; rounds are extracted from free text by GPT-5-mini (Section III.A). — [HTML](https://arxiv.org/html/2612.38607v1)
- _Hires:_ LinkedIn profiles supplied by Revelio Labs. Wages are Revelio's model-based imputations, not observed pay (Section III.B). — [HTML](https://arxiv.org/html/2612.38607v1)
- _Sample skew:_ 62.9% of Glassdoor reports are for firms with 5,000+ employees (35.8% in administrative data). Computer and mathematical jobs are 24.2% of Glassdoor reports against 3.2% of employment (Table 1). — [HTML](https://arxiv.org/html/2612.38607v1)
- _AI detection:_ OpenPangram. It flags 1.2% of pre-ChatGPT text as AI. "Nearly 40% of new text on LinkedIn is now AI-written" (Sections I, III.C). — [HTML](https://arxiv.org/html/2612.38607v1)

**"Legibility"**

- Defined as the proportional fall in log loss when a classifier predicting a worker's _occupation_ is given education and job history as well as year (Section IV.B, eq. 13). High means credentials and career path identify the occupation. Low legibility is the paper's proxy for exposure to signal erosion. — [HTML](https://arxiv.org/html/2612.38607v1)
- It is not a measure of AI use or of how informative applications are in that occupation. It was validated against how verifiable job-posting requirements are (rank correlation 0.61). — [HTML](https://arxiv.org/html/2612.38607v1)

**Signal erosion in text** (within-text before/after comparison; AI use is self-selected)

- "The effect of human edits on incremental R² is null, but AI edits cause incremental R² to fall by 17.5%" when predicting next-job wage (Section IV.A). The text prints no interval; Figure 2(c) charts bootstrap 95% bars by half-year. — [HTML](https://arxiv.org/html/2612.38607v1)
- The 17.5% is a relative fall in the _extra_ predictive power text adds beyond structured data. It is not a 17.5% fall in overall predictability. — [HTML](https://arxiv.org/html/2612.38607v1)
- Text distance between top and bottom wage quartiles fell 6.3%. Expert-word use rose 26.70 index points in the lowest quartile against 14.56 in the top. — [HTML](https://arxiv.org/html/2612.38607v1)
- Five of six alternative outcomes show the same pattern. Promotion at the next job does not (AI minus human -0.01pp, p = 0.894, Figure C4). — [PDF](https://arxiv.org/pdf/2612.38607v1)

**Screening response** (effect of 1 SD lower legibility; Glassdoor 2025-26 vs 2019-22; standard errors in brackets; Table D7)

| Outcome (SD units)        | Entry-level                     | Experienced    |
| ------------------------- | ------------------------------- | -------------- |
| Traditional-source share  | **0.574 (0.117)**               | -0.138 (0.110) |
| Interview difficulty      | **0.151 (0.044)**               | 0.001 (0.036)  |
| Log duration, given offer | 0.100 (0.116), not significant  | 0.074 (0.092)  |
| Human rounds, given offer | -0.041 (0.082), not significant | -0.091 (0.084) |
| Log human interviewees    | -0.055 (0.046), not significant | -0.017 (0.018) |

— [HTML, Table D7](https://arxiv.org/html/2612.38607v1)

- Combined defensive index: 0.28 SD for entry-level by 2026; "there is no change for experienced workers" (Section IV.C). The 2026 95% interval is about 0.15 to 0.42, read off Figure 5. — [PDF](https://arxiv.org/pdf/2612.38607v1)
- Authors on components: "The two statistically significant increases are in traditional-source share and in difficulty. Human rounds does not increase" (Section IV.C). — [HTML](https://arxiv.org/html/2612.38607v1)
- Sourcing effect in natural units: about 5.7 percentage points on a 27.3% base (own calculation: 0.574 x 0.099 SD). — [HTML, Table D7](https://arxiv.org/html/2612.38607v1)
- **Timing (read off Figure C29):** entry-level sourcing effect is about 0.8 SD in 2026, about 0.13 in 2025 with an interval crossing zero, and about -0.2 in 2024. The 2018 and 2019 points sit near -0.25, so the series drifted upward before ChatGPT. The authors claim no pre-trend for the _index_, not for this component. — [PDF](https://arxiv.org/pdf/2612.38607v1)

**Who gets hired** (Revelio, 2024-25 vs 2019-22, per 1 SD; Table D7)

- Entry-level: experience +0.084 SD (0.030), or 2.6%, "over two months"; education +0.048 (0.010), or 0.9%; women's share -0.038 (0.011), or 1.9%. All three survive the multiple-testing correction. — [HTML](https://arxiv.org/html/2612.38607v1)
- Underrepresented minority share -0.041 (0.020): does not survive correction (Figure 6). — [PDF](https://arxiv.org/pdf/2612.38607v1)
- Twelve-month retention +0.129 (0.028), or 0.9%. Promotion -0.006 (0.043), null. Authors warn retention "should be interpreted with caution" because workers may simply be less able to leave. — [HTML](https://arxiv.org/html/2612.38607v1)
- Experienced roles: no reliable change in hires, experience, education or gender mix. — [HTML, Table D7](https://arxiv.org/html/2612.38607v1)

**Entry-level hiring: two estimates that should not be merged**

- _Entry-level roles, matched firms:_ down 5.7%, "albeit insignificantly after multiple hypothesis correction" (Section IV.C). — [HTML](https://arxiv.org/html/2612.38607v1)
- _Workers with under three years' experience, all Revelio:_ down 4.7% per 1 SD by 2025; interval about -7% to -2.4%, read off Figure 9. Experienced workers down 1.7%. Entry-level firm-switching down 0.24pp, or 4.9%. — [PDF](https://arxiv.org/pdf/2612.38607v1)
- The Census survey check gives a close point estimate (-4.5%), but on a much smaller sample with "a slight but statistically insignificant pre-trend". — [HTML, Section VI.B](https://arxiv.org/html/2612.38607v1)

**The 20% counterfactual**

- Meaning: the _relative_ entry-level decline (under vs over three years' experience, 2022 to 2025) "would have been 20.3% smaller had there not been signal erosion" (Section VI.B, Table 3). — [HTML](https://arxiv.org/html/2612.38607v1)
- It is not 20% of the fall in entry-level hiring. Signal erosion accounts for 7.8% of that absolute decline. — [HTML, Table 3](https://arxiv.org/html/2612.38607v1)
- It assumes occupations below the 80th legibility percentile had the average legibility of the top fifth. Table 3 gives no confidence interval. — [HTML](https://arxiv.org/html/2612.38607v1)

**The 72% to 59% fall in hires from online applications**

- Glassdoor hires, adjusted for job mix, 2023 to September 2026 (Section I, Figure 1b). This is a descriptive trend, not an estimated AI effect. — [HTML](https://arxiv.org/html/2612.38607v1)
- 2023 was the peak after years of growth. The series was about 55% in 2015 and 60% in 2017 (read off the chart), so 59% is roughly the 2017 level and online is still the majority route. — [PDF, Figure 1](https://arxiv.org/pdf/2612.38607v1)
- For _interviews_ rather than hires, the adjusted online share rose again in 2026, from about 67% to 70% (read off Figure C28a). — [PDF](https://arxiv.org/pdf/2612.38607v1)

**Cost estimates (Table 2)**

- Traditionally sourced share among offers is 35%, against a 25% counterfactual. The authors call the component estimates "suggestive rather than definitive" because they are "imprecise" (Section VI.A). — [HTML](https://arxiv.org/html/2612.38607v1)

### Inferences

- **Causal status:** quasi-experimental. It rests on low- and high-legibility occupations otherwise moving in parallel after 2022. AI use by applicants was not randomised, and no direct link is shown between AI text in a firm's applicant pool and that firm's sourcing.
- **Safest wording for the essay:** "For entry-level jobs, in occupations where credentials say least, employers shifted toward recruiters, referrals and other non-online routes." Do not write "referrals rose by X".
- The title's "who you know" goes further than this paper. A recruiter's cold outreach counts as "traditional" but is not a personal connection.
- With the sourcing effect concentrated in nine months of 2026, it could be a break or a blip.

### Gaps

- No separate referral result was found in the text, tables or figures read.
- Exact confidence intervals for Figures 2(c), 5 and 9 are charted, not printed.

## Does the paper say anything specific about software or computer occupations?

### Takeaway

There is no separate result for software developers and no separate estimate of AI signal erosion for computer occupations. The broad "Computer & Mathematical" family does appear in charts, and at entry level it is _more_ legible than most, which in the paper's framework means less exposed.

### Cited Findings

- Entry-level legibility for Computer & Mathematical is about 0.36, seventh highest of 23 families. Sales is about 0.20; Architecture & Engineering, the highest, about 0.47 (read off Figure 3). — [PDF](https://arxiv.org/pdf/2612.38607v1)
- At senior level the family is about 0.45, among the lower scores (read off Figure 3). — [PDF](https://arxiv.org/pdf/2612.38607v1)
- Counterfactual chart: without signal erosion, 2025 entry-level hiring in this family would be about 7% higher in Revelio and 4% in the Census survey, against an observed fall of about 60% in Revelio (read off Figure C26). This applies the all-occupation coefficient; it is not estimated on computer jobs. — [PDF](https://arxiv.org/pdf/2612.38607v1)
- The coding-test analysis is entirely computer and mathematical: 101 adopting firm-occupation cells (Table D3). It covers earlier employer adoption, not applicant AI use. — [HTML](https://arxiv.org/html/2612.38607v1)
- The body text never discusses the family's legibility score. "Software engineer" appears only as a job-title labelling example. — [HTML](https://arxiv.org/html/2612.38607v1)

### Inferences

- An essay for software leaders should not present the entry-level findings as findings about software hiring.
- By the paper's own model, signal erosion explains little of the fall in junior computer hiring.

### Gaps

- Detailed-occupation legibility scores (for example, software developers) are not reported in anything read.

## What did it find for the 2010 to 2022 adoption of coding tests and one-way video?

### Takeaway

Employers that added these tools afterward used fewer human rounds and more online applicants. One-way video has the cleaner evidence. The coding-test hiring gain is not statistically secure.

### Cited Findings

Effects are years +2 and +3 against -2 and -1, in SD units, with Bonferroni-adjusted 95% intervals.

| Outcome                   | Coding tests                 | One-way video               |
| ------------------------- | ---------------------------- | --------------------------- |
| Hires                     | +7.9%; 0.052 [-0.006, 0.111] | +6.3%; 0.044 [0.004, 0.084] |
| Traditional-source share  | -0.183 [-0.363, -0.003]      | -0.132 [-0.249, -0.015]     |
| Human rounds, given offer | -0.214 [-0.388, -0.041]      | -0.108 [-0.214, -0.002]     |
| Education of hires        | -0.196 [-0.359, -0.033]      | -0.016 [-0.059, 0.026]      |
| Experience of hires       | +0.114 [-0.039, 0.267]       | -0.094 [-0.168, -0.020]     |
| 12-month retention        | -0.065 [-0.229, 0.099]       | +0.132 [0.019, 0.246]       |
| 12-month promotion        | +0.164 [-0.011, 0.339]       | +0.164 [0.044, 0.284]       |
| Women's share             | -0.087 [-0.232, 0.057]       | +0.042 [0.010, 0.074]       |

— [HTML, Table D8 and Section V](https://arxiv.org/html/2612.38607v1)

- In natural units, video adopters' hires had 0.18 fewer years of experience (-3.0%), retention +0.5% and promotion +6.4%. — [HTML, Section V](https://arxiv.org/html/2612.38607v1)
- **Pre-trends the authors report:** coding tests and number of human interviewees; coding tests and women's share ("a substantial pre-trend"); and hiring at the smallest firms. — [HTML, Section V](https://arxiv.org/html/2612.38607v1)
- **Selection threat, in their words:** "The main threat is that firms who planned to increase hiring select into adopting these tools." — [HTML, Section V](https://arxiv.org/html/2612.38607v1)
- With one alternative estimator the video hiring effect weakens to 0.030 (0.018), not significant at 5% (Table D4). — [HTML](https://arxiv.org/html/2612.38607v1)

### Inferences

- Matched event study, not an experiment. "After adopting" is safe; "because of" needs a caveat.
- "Coding tests improved diversity" is unsupported: women's and minority shares did not reliably change. The effect is on education level.

### Gaps

- Whether coding tests still carry this signal now that applicants can use AI on them is not tested. The authors say they cannot measure it (Section IV.A).

## What do other studies find, including any that disagree?

### Takeaway

Four studies of generative AI agree that it weakens written signals on average. They disagree on consequences: one finds no change in overall hiring or wages, and one finds AI _improves_ screening for some applicants. The main positive result (Wiles et al.) tested non-generative writing help in 2021, before ChatGPT.

### Cited Findings

**Galdin and Silbert, "Making Talk Cheap"** (working paper, November 2025; read abstract, introduction and parts of Section 4)

- Freelancer.com coding jobs. The value employers placed on a 1 SD more customised proposal fell from $25.67 to $14.85 among considered applications (Table 2). Descriptive. — [arXiv](https://arxiv.org/pdf/2511.08785)
- Before LLMs, customisation predicted a 5-star completion; after, it did not (0.0174 to -0.0001, Table 4). The post-LLM sample is 1,659 hires. — [arXiv](https://arxiv.org/pdf/2511.08785)
- "workers in the top quintile of the ability distribution are hired 19% less often, workers in the bottom quintile are hired 14% more often" (Abstract). **This is a simulation** in which written signals vanish, estimated on pre-LLM data. It is not an observed change. — [arXiv](https://arxiv.org/pdf/2511.08785)

**Cui, Dias and Ye, "Signaling in the Age of AI"** (working paper, v3, November 2026; read abstract, introduction, Section 5.1 and part of the conclusion)

- Freelancer.com, PHP and internet marketing, over 5 million cover letters. After an AI writing tool launched in April 2023, the tailoring-callback link fell 51.8%. This is a before/after correlation. — [arXiv](https://arxiv.org/pdf/2509.25054)
- Access to the tool raised callbacks 5.2% (difference-in-differences), but the authors say the estimate "is not robust". — [arXiv](https://arxiv.org/pdf/2509.25054)
- Employers leaned more on reputation scores: that link with callbacks rose 22%. The change for offers was insignificant. — [arXiv](https://arxiv.org/pdf/2509.25054)
- **Counter-evidence:** "we find no evidence of changes in aggregate interviewing, hiring, or job completion or in wage bids or realized wages". They call this preliminary (Section 1). — [arXiv](https://arxiv.org/pdf/2509.25054)
- Version note: v3's abstract says 52%; a search summary of an earlier version says 51%. Cite v3. — [arXiv](https://arxiv.org/abs/2509.25054)

**Cowgill, Hernández-Lagos and Wright, "Does AI Cheapen Talk?"** (the anchor paper cites it as Management Science 2026; read the March 2026 IZA version: abstract, introduction and parts of the design and results)

- Randomised experiment on Prolific, 6,440 evaluations, about half in hiring. Access to ChatGPT "lowers screening accuracy by 4-9% for employers and startup investors". Causal within the experiment. — [IZA DP 18442](https://docs.iza.org/dp18442.pdf)
- Evaluators' demand for costlier signals, such as background investigations, rose about 6 to 9%. — [IZA DP 18442](https://docs.iza.org/dp18442.pdf)
- **Partial disagreement:** AI _improved_ accuracy for senders from non-English-speaking countries, where it helped experts more than non-experts. — [IZA DP 18442](https://docs.iza.org/dp18442.pdf)

**Abbas Nejad, Musillo, Wicker and Zaccaria, "Labor Market Signals"** (cited by the anchor paper as accepted at the Journal of Labor Economics; read the author-hosted version: abstract, introduction and part of the design)

- Two pre-registered field experiments: 137 Dutch university students with recruiters from Philips, PwC, Rabobank and VodafoneZiggo, then 401 recruiters. — [Author PDF](https://twicker97.github.io/JM_documents/ChatGPT.pdf)
- ChatGPT access raised cover-letter quality by more than 0.2 SD, mostly for weaker applicants, but did not raise interview likelihood. Recruiters were "no better than chance" at spotting AI use. — [Author PDF](https://twicker97.github.io/JM_documents/ChatGPT.pdf)
- Limits: small sample, GPT-3.5, and the interview outcome is a recruiter's stated likelihood. The modelled welfare loss is "up to 0.8%". — [Author PDF](https://twicker97.github.io/JM_documents/ChatGPT.pdf)

**Wiles, Munyikwa and Horton, "Algorithmic Writing Assistance"** (Management Science 2025 per search results; read the October 2024 author version in part)

- Randomised field experiment, June to July 2021. Treated jobseekers were hired 8% more often (3.09% base, +0.247pp, SE 0.080) at 10% higher wages. The hiring regression uses 194,700 people; "nearly half a million" is the full sample. — [Author PDF](https://www.emmawiles.com/storage/Algo_Writing_Assistance.pdf)
- "we find no evidence that employers were less satisfied" (Abstract). The authors' power check rules out marginal hires being a full SD worse, not smaller declines. — [Author PDF](https://www.emmawiles.com/storage/Algo_Writing_Assistance.pdf)
- **Key limit:** the tool was explicitly "non-generative": it corrected errors and style in text people wrote themselves. The authors also call the results "a partial equilibrium", since only some workers were treated. — [Author PDF](https://www.emmawiles.com/storage/Algo_Writing_Assistance.pdf)

**Boyd-Swan and Reynolds** (EdWorkingPaper 26-1604, October 2026; read abstract and parts)

- Survey experiment, 1,774 US respondents with hiring duties. Describing student AI use as a _substitute_ for effort cut interview interest and salary flexibility; describing it as _assistance_ gave some evidence of an increase. Only in-person tests eased concern in both groups. — [EdWorkingPapers](https://edworkingpapers.com/sites/default/files/ai26-1604.pdf)
- Measures stated attitudes to hypothetical résumés, not hiring. — [EdWorkingPapers](https://edworkingpapers.com/sites/default/files/ai26-1604.pdf)

**Ashlagi, Johari, Kleinberg and Murthy** (preliminary draft, September 2026; abstract and part of the introduction read)

- Theory only. As materials get noisier, firms lean on experience, and capable but inexperienced applicants lose most. A cheap intermediate assessment can restore their chances. — [arXiv](https://arxiv.org/pdf/2609.30058)

**Jabarian and Henkel, "Voice AI in Firms"** (working paper, September 2026; abstract only)

- Field experiment, 70,000 applicants for customer-service jobs. AI-led interviews produced 12% more job offers, higher retention and "no decline in the productivity of hired workers". AI used by the employer can add signal. — [arXiv](https://arxiv.org/pdf/2607.28222)

**Referrals specifically: industry data that complicates the thesis**

- Glassdoor data released 12 January 2026: recruiter-sourced share up from 8.6% to 14.8% since 2023. Referrals were 7.9% of interviews and 10.2% of offers, and a referral interview was 35% more likely to lead to an offer. Online still produced 1.5 times as many offers as all other sources combined. — [HR Dive](https://www.hrdive.com/news/recruiters-doing-more-legwork-to-find-candidates-glassdoor/809582/) (secondary)

### Inferences

- Glassdoor's figures suggest the shift is largely toward **being found by a recruiter**, with referrals small in volume but strong in conversion. That fits "who can find you" better than "who you know".
- Wiles et al. and the generative AI studies are compatible: help that clarifies your own words can inform, while help that writes for you can mask. This is a reading across studies; no study read here tests both side by side.
- Both Freelancer.com papers use one platform of short, remote gigs. They are not two independent confirmations.

### Gaps

- **Unverified and important:** search summaries say Glassdoor found the referral share "flat since 2020". Glassdoor's pages returned HTTP 403 and HR Dive does not say it. Open [Glassdoor's report](https://www.glassdoor.com/blog/ai-has-not-killed-online-job-applications/) by hand before using or contradicting this.
- Final journal versions of Cowgill et al., Abbas Nejad et al. and Wiles et al. were not opened; figures come from the working papers.
- No randomised study was found of generative AI help on real applications for conventional jobs that tracks actual hires and later performance. The search was not exhaustive.

## What else could explain the entry-level hiring slowdown, and how does the anchor paper deal with it?

### Takeaway

The main rivals are AI automating junior work, remote work, and a downturn that began before ChatGPT. The anchor paper controls for the first two and its result holds, but it claims only about a fifth of the relative decline and does not rule the others out.

### Cited Findings

**AI automation**

- Brynjolfsson, Chandar and Chen (August 2026; abstract and introduction read): employment of 22 to 25 year-olds in AI-exposed occupations is 19% below where it would be had it kept pace with less-exposed peers, mainly through reduced hiring. It persists without computer occupations and with remote-work controls. — [Stanford PDF](https://digitaleconomy.stanford.edu/app/uploads/2026/08/Canaries_August2026.pdf)
- They call these "early, descriptive indicators" "rather than causal estimates". Results attenuate with education controls, and some trends predate generative AI. — [Stanford PDF](https://digitaleconomy.stanford.edu/app/uploads/2026/08/Canaries_August2026.pdf)

**Remote work**

- Lambert and Schindler (May 2026; abstract and introduction read): 243 million hires and 407 million postings, four countries. Separately, AI and remote-work exposure each predict about a 5pp fall in the junior share of hires. Jointly, "the WFH effect remains, while the GenAI coefficient attenuates sharply". — [Warwick PDF](https://warwick.ac.uk/fac/soc/economics/research/workingpapers/2026/twerp_1615-lambert.pdf)
- They add: "We do not interpret this evidence as ruling out strong impacts of GenAI on labor markets". — [Warwick PDF](https://warwick.ac.uk/fac/soc/economics/research/workingpapers/2026/twerp_1615-lambert.pdf)

**A decline that began before ChatGPT**

- Frank et al. (v2, October 2026; abstract and opening read): unemployment risk in AI-exposed occupations rose "beginning in early 2022, months before ChatGPT". They call the launch "a faulty natural experiment for understanding AI's impact on jobs". — [arXiv](https://arxiv.org/pdf/2601.02554)

**How the anchor paper responds**

- It names automation, a cooldown after 2020-22 overhiring, remote work and rising interest rates as alternatives, and presents signal erosion as "an additional mechanism" (Sections I, VI.B). — [HTML](https://arxiv.org/html/2612.38607v1)
- It uses industry-by-year fixed effects, controls for AI and remote-work exposure, leaves out one occupation at a time, and runs placebo tests on past recessions. The entry-level hiring path is "nearly identical" with the controls (Section VI.B). — [HTML](https://arxiv.org/html/2612.38607v1)
- With those controls the 2026 defensive index effect is about 0.21 SD, against 0.28 without (read off Figure C15c). The authors call it "nearly the same". — [PDF](https://arxiv.org/pdf/2612.38607v1)
- **Text and chart disagree:** the paper says the AI-exposure and remote-work event studies "show insignificant effects" (Section IV.C). In Figure C15, entry-level remote-work intervals exclude zero in 2025 and 2026, and in 2023 with the opposite sign; the AI-exposure interval excludes zero in 2025. The 2025-26 estimates are negative, so more remote-friendly occupations became _less_ defensive. — [PDF](https://arxiv.org/pdf/2612.38607v1)

### Inferences

- Interest rates and the post-2022 cooldown are handled only as far as they hit whole industries equally. A shock hitting low-credential occupations harder within an industry would still confound the result.
- Fair summary: signal erosion is a plausible contributor, not the established main cause.
- The wrong-signed remote-work result does not explain away the main finding, but it does show other occupation-level forces moving screening in 2025-26.

### Gaps

- No paper found tests signal erosion, automation and remote work together with independent data. The anchor paper is days old, and no published critique or replication was found.
- Hosseini Maasoum and Lichtinger (seniority-biased change), cited by the anchor paper, was not opened.
