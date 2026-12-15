# AI makes individuals faster but teams slower: does individual AI speed-up fail to reach, or even reverse at, team and organisation level, and why

## Contents

1. [HBR Friedman AI Makes Individuals Faster but Teams Slower](#hbr-friedman-ai-makes-individuals-faster-but-teams-slower) - Measurement type: Self-report survey (author's own, per explainx) | Unit of analysis: Headline claim: individual speed versus team speed (team)
2. [DORA 2024 Accelerate State of DevOps](#dora-2024-accelerate-state-of-devops) - Measurement type: Self-report survey with modelled estimates; interviews | Unit of analysis: Individual (flow, productivity, job satisfaction, valuable work, burnout); team/applicatio
3. [DORA 2025 State of AI-assisted Software Development](#dora-2025-state-of-ai-assisted-software-development) - Measurement type: Self-report survey with modelled estimates; interviews | Unit of analysis: Individual (individual effectiveness, valuable work, friction, burnout); team/application 
4. [DORA 2026 insights posts](#dora-2026-insights-posts) - Measurement type: AI tensions: self-report open-text survey, thematic analysis | Unit of analysis: AI tensions: individual engineer comments (qualitative); the throughput/instability associ
5. [Faros AI Productivity Paradox report](#faros-ai-productivity-paradox-report) - Measurement type: Telemetry, correlational (within-company, within-team change over time) | Unit of analysis: Team-level per-developer metrics for the output findings (developers 'on teams with high A
6. [DX AI-assisted engineering impact reports](#dx-ai-assisted-engineering-impact-reports) - Measurement type: Telemetry (PR throughput, AI tool usage) plus self-report surveys (time savings, AI-author | Unit of analysis: Q4 and Q1 PR-per-week findings: individual developer, grouped by AI usage frequency (cross
7. [Jellyfish AI engineering trends and 2026 State of Engineering Management](#jellyfish-ai-engineering-trends-and-2026-state-of-engineering-management) - Measurement type: SEMR: self-report survey | Unit of analysis: SEMR: individual respondent
8. [LinearB benchmarks on AI pull requests](#linearb-benchmarks-on-ai-pull-requests) - Measurement type: Telemetry (observed Git and PR data) for size, time and acceptance; self-report survey for | Unit of analysis: Pull request for size, pickup and review time (P75 across PRs in each group)
9. [Raida and Hou Early Adoption of Agentic Coding Tools arXiv 2607.14037](#raida-and-hou-early-adoption-of-agentic-coding-tools-arxiv-260714037) - Measurement type: Telemetry (repository mining of observed GitHub records) | Unit of analysis: Pull request for collaboration patterns (78.9% / 11.3%); project for adoption and producti
10. [CodeRabbit State of AI vs Human Code Generation](#coderabbit-state-of-ai-vs-human-code-generation) - Measurement type: Observational comparison of code review findings on existing PRs (static review classifica | Unit of analysis: Pull request
11. [GitClear AI code quality research 2025](#gitclear-ai-code-quality-research-2025) - Measurement type: Telemetry: static classification of git change history, observational year-on-year trend | Unit of analysis: Codebase / changed lines and commits, aggregated across repositories by year
12. [METR 2025 randomised trial and 2026 redesign](#metr-2025-randomised-trial-and-2026-redesign) - Measurement type: Randomised trial (task-level randomisation), with self-reported time cross-checked by scre | Unit of analysis: Individual developer and task
13. [Paradis et al. Google RCT arXiv 2410.12944](#paradis-et-al-google-rct-arxiv-241012944) - Measurement type: Randomised controlled trial, lab-style task inside the real enterprise environment, with t | Unit of analysis: Individual developer for every finding (time on task, interaction effects)
14. [Hoffmann et al. Generative AI and the Nature of Work](#hoffmann-et-al-generative-ai-and-the-nature-of-work) - Measurement type: Natural experiment (regression discontinuity) on platform telemetry and public activity lo | Unit of analysis: Individual developer (developer-week panel) for all findings: task shares, distinct collab
15. [Dillon et al. Shifting Work Patterns with Generative AI](#dillon-et-al-shifting-work-patterns-with-generative-ai) - Measurement type: Randomised field trial with telemetry outcomes (difference-in-differences ITT plus IV) | Unit of analysis: Individual worker for main effects (worker-week)
16. [Dell'Acqua et al. The Cybernetic Teammate](#dellacqua-et-al-the-cybernetic-teammate) - Measurement type: Randomised trial (pre-registered field experiment) with expert-rated outputs plus self-rep | Unit of analysis: Individual and two-person team, compared across four conditions
17. [Ju and Aral Collaborating with AI Agents arXiv 2503.18238](#ju-and-aral-collaborating-with-ai-agents-arxiv-250318238) - Measurement type: Randomised trial (online experiment) with telemetry of messages and edits, human quality r | Unit of analysis: Individual human worker for productivity (ads per worker) and communication; ad for qualit
18. [Anthropic How AI is transforming work at Anthropic](#anthropic-how-ai-is-transforming-work-at-anthropic) - Measurement type: Self-report survey and interviews, plus telemetry (transcript analysis and merged-PR count | Unit of analysis: Individual (survey, interviews); transcript (usage data); organisation (merged PRs per eng
19. [LeadDev Socol solo shipping erodes team culture](#leaddev-socol-solo-shipping-erodes-team-culture) - Measurement type: Argument and personal anecdote | Unit of analysis: Team (one anecdotal team) and the Staff+ engineer as a culture carrier
20. [Atlassian State of Teams 2026](#atlassian-state-of-teams-2026) - Measurement type: Self-report survey and interviews; the dollar figure is a model built on survey answers | Unit of analysis: Individual respondents (knowledge workers and executives) reporting on themselves, their t
21. [Atlassian State of Developer Experience](#atlassian-state-of-developer-experience) - Measurement type: Self-report survey (both years) | Unit of analysis: Individual developers and managers reporting on their own time, friction and their organis
22. [Stanford and BetterUp workslop research](#stanford-and-betterup-workslop-research) - Measurement type: Self-report survey | Unit of analysis: Individual respondents reporting on work received from and sent to colleagues (dyadic, pee
23. [ActivTrak 2026 State of the Workplace](#activtrak-2026-state-of-the-workplace) - Measurement type: Telemetry, observational before/after with no control group | Unit of analysis: Individual user (before/after subset); workforce-wide aggregates for focus, workday length
24. [Miro State of Intelligent Collaboration and Acceleration Drift](#miro-state-of-intelligent-collaboration-and-acceleration-drift) - Measurement type: Self-report survey; blog is argument | Unit of analysis: Individual respondents' perceptions of individual output, collaboration and organisational
25. [Figge Anderson and Lewis AI-Human Learning Systems](#figge-anderson-and-lewis-ai-human-learning-systems) - Measurement type: Simulation (system dynamics model) | Unit of analysis: Simulated team / organisational learning system (individual, collective and AI knowledge s
26. [Background Theory of Constraints Little's law Amdahl's law Brooks's law](#background-theory-of-constraints-littles-law-amdahls-law-brookss-law) - Measurement type: Argument and mathematical theorem | Unit of analysis: System or workflow (TOC, Little, Amdahl); project team (Brooks)

## HBR Friedman AI Makes Individuals Faster but Teams Slower

### Source

- **Citation:** 
> Friedman, R. (2026, December 2). AI Makes Individuals Faster but Teams Slower. Harvard Business Review (Collaboration and teams). https://hbr.org/2026/12/ai-makes-individuals-faster-but-teams-slower. Secondary summary: Thakker, Y. (2026, December 3), explainx.ai, https://explainx.ai/blog/ai-individuals-faster-teams-slower-hbr-friedman-survey-december-2026.
- **Source tier:** 
> Practitioner article in a management magazine (HBR), reporting the author's own self-report survey. Not peer-reviewed. The two background statistics it opens with come from a working paper (USC Marshall-hosted, Jiang, Park, Xiao and Zhang) and vendor telemetry (ActivTrak).
- **Access status:** 
> Paywalled. Only the public portion of hbr.org was read: title, author, date, the start of the summary box (cut off mid-list), the opening paragraph with its two linked studies, and the author bio. The survey, its findings and the three practices were NOT read in the original; they are known only from the explainx.ai secondary summary. An attempt to download the full page was blocked and was not pursued further. Both cited background studies were opened at primary source.
- **Domain:** General knowledge work, not specifically software engineering.
- **Unit of analysis:** 
> Headline claim: individual speed versus team speed (team). Survey (per explainx): individual respondents reporting on their team. Work-hours paper: individual time diaries grouped by occupational AI exposure. ActivTrak: individual users' digital activity.
- **Measurement type:** 
> Self-report survey (author's own, per explainx). Background: natural-experiment style regression on time-diary data (work hours) and vendor telemetry before/after comparison (messaging).

### Individual effect

- **Work redistribution:** 
> Opening paragraph (seen, HBR public text): AI is 'making us work more'; recent studies found AI extended the work week by more than 3 hours and more than doubled time spent on email and other messaging. Traced: (1) Jiang et al.: an interquartile increase in generative-AI occupational exposure is associated with 3.75 more weekly work hours and 3.85 fewer leisure hours, 2023 vs 2022. This is an association across occupations, not a measured three-hour rise for the average worker; HBR's 'extended the work week by more than 3 hours' is a looser reading. (2) ActivTrak: among AI users, email time rose 104%, chat and messaging 145%, business management tools 94%; Saturday productive hours rose 46% (3h10m to 4h37m) across the wider dataset. Before/after only, vendor data.

### Mechanism

- **Cost bearer:** 
> Colleagues who receive and must review the extra material (stated in the HBR summary box, seen). By implication, recipients of workslop and the team as a whole.

### Caveats

- **Limitations stated:** 
> None visible in the public HBR text. explainx notes (as its own caveat, not Friedman's) that the survey is self-reported, shows how people report their work rather than how long tasks took, and cannot separate cause from correlation; it also raises selection bias. Work-hours paper (opened): it relies on occupation-level AI exposure measures rather than individual AI use, and reports the work-hours effect appears only among workers not already overworking (45+ usual hours). ActivTrak (opened): no control group or selection method given for the 10,584-user subset.
- **Figure provenance:** 
> 'more than 3 hours' work week: HBR public text (seen); traced to Jiang et al. working paper, 3.75 hours per interquartile exposure shift (primary, opened). 'more than doubled' email and messaging: HBR public text (seen); traced to ActivTrak blog, 104% and 145% (primary vendor page, opened). 1,021 knowledge workers: explainx.ai only. 'Three times more likely' leader figure: task brief only; not seen in any opened source.

### Essay use

- **Usable claim:** 
> In December 2026 the social psychologist Ron Friedman argued in Harvard Business Review that AI can make individuals more productive while slowing their teams, partly by producing more material for colleagues to review and encouraging unnecessary work. If the survey is used, attribute it: 'a survey of about a thousand knowledge workers, as summarised by explainx' and say its findings are self-reported. Background: time-diary data links greater occupational AI exposure to longer working weeks, and ActivTrak's telemetry found email time roughly doubled after workers adopted AI tools.
- **Do not use:** 
> The 'three times more likely to discourage AI use' leader statistic (not found in any source opened). Any survey figure stated as fact without the explainx attribution. 'AI added three hours to the work week' as a plain fact: the paper measures an association with occupational exposure, not an average increase. Do not present ActivTrak's before/after rises as causal.
- **Overlap with existing essays:** 
> No existing site essay cites Friedman, Superteams or ActivTrak (searched src/content and src/data). The work-intensification theme appears in human-directed-work-ai-accelerated-workplace.md (Berkeley researchers) and which-part-of-the-job-did-ai-take.md (time reallocation), so avoid repeating those angles.

### Fields with unverified values (those values omitted above)

- agentic_vs_assistant
- collaboration_change
- counter_evidence
- date_and_recency
- exact_quotes
- high_performer_contrast
- individual_speed_finding
- leader_actions
- mechanism
- quality_signal
- sample_and_method
- sponsor_and_incentive
- team_or_org_finding
- time_horizon
- verification_status

## DORA 2024 Accelerate State of DevOps

### Source

- **Citation:** 
> DORA (Google Cloud). (2024). Accelerate State of DevOps Report 2024 (v. 2024.3). https://services.google.com/fh/files/misc/2024_final_dora_report.pdf ; landing page https://dora.dev/research/2024/dora-report/
- **Source tier:** 
> Vendor or company research (Google Cloud's DORA programme). Large annual survey with structural equation / Bayesian modelling and interviews; not peer-reviewed.
- **Access status:** 
> Fully read for the relevant sections: executive summary, AI adoption and attitudes, 'Exploring the downstream impact of AI' (pp. 31-45) and the methodology's causality section. Read from the official PDF.
- **Sponsor and incentive:** 
> Published by Google Cloud, which sells AI coding tools (Gemini Code Assist) and cloud platforms. The negative delivery findings run against that commercial interest, which adds some credibility to them.
- **Sample and method:** 
> Online survey of technology professionals, fielded in early 2024, localised into six languages, nearly 3,000 respondents this year (the often-quoted 39,000 is the cumulative total over a decade, not the 2024 sample). Augmented with in-depth interviews. Estimates come from statistical models expressed as the change in an outcome for a 25% increase in an individual's AI adoption, with 89% uncertainty intervals. Recruitment by open call; response bias is assessed against the 2023 Stack Overflow survey.
- **Date and recency:** 
> Published late 2024 (report version 2024.3); survey fielded early 2024. Predates agentic coding tools: reflects autocomplete and chat assistants.
- **Domain:** Software engineering and adjacent technical roles.
- **Agentic vs assistant:** Chat assistants and code completion (2024-era Copilot/ChatGPT style). No agent measures.
- **Unit of analysis:** 
> Individual (flow, productivity, job satisfaction, valuable work, burnout); team/application (delivery throughput and stability, code review speed, code quality); team performance and organisational performance factors. All are reported by individual respondents and modelled against the individual's AI adoption.
- **Measurement type:** 
> Self-report survey with modelled estimates; interviews. Cross-sectional. The report says plainly it did not run longitudinal studies or experiments.
- **Time horizon:** 
> Snapshot in early 2024; productivity questions ask about the preceding three months. No measure of time since adoption.

### Individual effect

- **Individual speed finding:** 
> Per 25% increase in AI adoption (self-reported, modelled): flow +2.6%, job satisfaction +2.2%, productivity +2.1%, time on toilsome work +0.4%, burnout -0.6%, time doing valuable work -2.6%. Separately, 75% of respondents reported productivity gains from AI in the three months before the survey. 75.9% relied on AI for at least one daily task.
- **Work redistribution:** 
> Time spent on valuable work fell (-2.6%) while toil was unchanged. DORA's 'vacuum hypothesis': AI helps people finish valuable work faster, leaving extra time, rather than freeing time from toil. Stated as a hypothesis, not a finding.

### Team effect

- **Team or org finding:** 
> Per 25% increase in AI adoption: delivery throughput an estimated -1.5% ('small, but likely negative'); delivery stability an estimated -7.2%. Process measures improved at the same time: documentation quality +7.5%, code quality +3.4%, code review speed +3.1%, approval speed +1.3%, code complexity -1.8%, tech debt -0.8%, cross-functional coordination +0.1% (essentially flat). Downstream: organisational performance +2.3%, team performance +1.4%, product performance +0.2% (no obvious association). So the report does not show teams worse off overall: team and organisation performance scores rose slightly while delivery throughput and stability fell.
- **Collaboration change:** 
> Cross-functional (XFN) coordination: +0.1% per 25% adoption, effectively no change. Code review speed +3.1% and approval speed +1.3%. No direct measure of peer conversation or mentoring.
- **Quality signal:** 
> Delivery stability -7.2% per 25% adoption. Trust: 87.9% reported some trust in AI-generated code quality but 39.2% reported little (27.3%) or no (11.9%) trust. The report also warns faster reviews may reflect over-reliance on AI or trusting generated code 'a bit too much'.

### Mechanism

- **Mechanism:** 
> Speculated, not shown: larger batch sizes. The report hypothesises that because AI lets people produce much more code in the same time, 'it is possible, even likely, that changelists are growing in size', and DORA's prior research shows larger changes are slower and more prone to instability. Batch size was not measured against AI adoption in 2024. Also hypothesised: improving the development process does not automatically improve delivery without basics such as small batches and robust testing.
- **Cost bearer:** 
> Not stated directly. By implication: the delivery system and those running it (failed deployments, rework, recovery), and reviewers if review speed rises through over-reliance.

### Leader levers

- **High performer contrast:** 
> Not analysed by team archetype for AI in 2024. The report notes high-performing teams and organisations use AI but products don't seem to benefit, and recommends keeping DORA basics (small batches, robust testing).
- **Leader actions:** 
> Report recommendations: create a culture of continuous learning and experimentation with AI, with dedicated time and autonomy; build trust through hands-on experience in sandbox or low-risk environments; mitigate risk with robust test automation; measure AI 'not by sheer adoption but by meaningful downstream impacts'; acknowledge trade-offs including reduced valuable work, over-reliance, gains in one area causing problems in another, and impacts on delivery stability and throughput.

### Caveats

- **Limitations stated:** 
> 'we didn't do longitudinal studies or a proper experiment.' 'Our survey is capturing a moment in time, so temporal precedence is theoretical, not part of our data.' 'Drawing a connection from these outcomes to an individual adopting AI is difficult and noisy.' 'The adoption of AI is just starting. Some benefits and detriments may take time to materialize.'
- **Counter evidence:** 
> Team performance (+1.4%) and organisational performance (+2.3%) both rose with AI adoption, and code review and approval got faster. These cut against a simple 'teams slower' claim; the slowdown is specific to delivery throughput and stability. The 2025 report then found throughput turned positive.
- **Verification status:** 
> All figures and quotes below checked against the official PDF (v. 2024.3), opened and read: -1.5% throughput, -7.2% stability, the 25% framing (the report's own wording, not a secondary restatement), the batch-size hypothesis, the individual gains, the process and downstream estimates, trust figures and the causality caveat. Sample size of nearly 3,000 confirmed in the methodology chapter.
- **Figure provenance:** 
> All statistics seen in the primary PDF: Figure 7 (individual), Figure 9 (process), Figure 10 (throughput -1.5%, stability -7.2%), Figure 11 (org +2.3%, team +1.4%, product +0.2%), Figure 5 (trust 39.2%), AI adoption chapter (75.9% reliance), methodology (nearly 3,000 respondents; 39,000 over a decade).

### Essay use

- **Exact quotes:** 
> p. 40: 'Contrary to our expectations, our findings indicate that AI adoption is negatively impacting software delivery performance. We see that the effect on delivery throughput is small, but likely negative (an estimated 1.5% reduction for every 25% increase in AI adoption). The negative impact on delivery stability is larger (an estimated 7.2% reduction for every 25% increase in AI adoption).' p. 40: 'we hypothesize that the fundamental paradigm shift that AI has produced in terms of respondent productivity and code generation speed may have caused the field to forget one of DORA's most basic principles—the importance of small batch sizes. That is, since AI allows respondents to produce a much greater amount of code in the same amount of time, it is possible, even likely, that changelists are growing in size. DORA has consistently shown that larger changes are slower and more prone to creating instability.' p. 40: 'improving the development process does not automatically improve software delivery—at least not without proper adherence to the basics of successful software delivery, like small batch sizes and robust testing mechanisms.' p. 32: 'Productivity, for example, is likely to increase by approximately 2.1% when an individual's AI adoption is increased by 25%.' p. 33: 'AI does not steal value from respondents' work, it expedites its realization.' Methodology, Causality section (p. 110): 'we didn't do longitudinal studies or a proper experiment.' (Note: several quotes contain em dashes from the source; quote them verbatim or paraphrase.)
- **Usable claim:** 
> DORA's 2024 survey of nearly 3,000 technology professionals estimated that each 25% rise in an individual's AI adoption went with about 2% more self-reported productivity, but with a 1.5% drop in delivery throughput and a 7.2% drop in delivery stability. DORA suspected, without measuring it, that AI was making changes bigger. The same survey found small gains in team and organisational performance scores.
- **Do not use:** 
> '39,000 respondents' for 2024 (that is the decade total). Presenting the batch-size explanation as a finding (it is a hypothesis). Implying a causal effect (cross-sectional survey). Saying teams performed worse overall (team performance score rose 1.4%). Quoting the 2024 throughput drop as current (2025 reversed it).
- **Overlap with existing essays:** 
> ai-assisted-software-engineering.md already cites the 2024 stability figure ('every 25% rise in AI adoption... a drop of about 7% in delivery stability', via LeadDev). which-part-of-the-job-did-ai-take.md uses the 2024 report's flow, job satisfaction, valuable-work and vacuum-hypothesis findings and cites it as read in full ('nearly 3,000 respondents'). The throughput figure and batch-size hypothesis are not yet the centre of an essay.

## DORA 2025 State of AI-assisted Software Development

### Source

- **Citation:** 
> DORA (Google Cloud). (2025). State of AI-assisted Software Development (v. 2025.2). https://services.google.com/fh/files/misc/2025_state_of_ai_assisted_software_development.pdf ; landing page https://dora.dev/dora-report-2025/
- **Source tier:** 
> Vendor or company research (Google Cloud's DORA programme). Large survey with Bayesian modelling plus qualitative interviews; not peer-reviewed.
- **Access status:** 
> Read in part from the official PDF: executive summary, AI adoption and use (modes of use), 'Exploring AI's relationship to key outcomes' chapter in full, the DORA AI Capabilities Model chapter in full, and the demographics page. Value stream management, platform engineering and 'AI mirror' chapters only skimmed via the executive summary.
- **Sponsor and incentive:** 
> Published by Google Cloud, which sells AI coding tools and cloud platforms. The 'amplifier' framing and the capabilities model (platforms, data ecosystems) align with things Google sells; the persistent instability finding cuts against its interest.
- **Sample and method:** 
> Global online survey of 4,867 technology professionals, conducted 13 June to 21 July 2025, plus more than 100 hours of qualitative data including 78 in-depth interviews. AI adoption measured as a single factor combining reliance, trust and reflexive use over the last three months. Outcomes estimated as standardised effects with 89% credible intervals, interpreted as: between two people sharing the same traits, environment and processes, the one with higher AI adoption reports more or less of an outcome. Capabilities model: 15 candidate capabilities tested for interaction (moderation) with AI adoption; seven showed substantial evidence.
- **Date and recency:** 
> Published 2025 (report version 2025.2); survey June to July 2025. Early agentic period: 61% of respondents said they never used AI in 'agent mode'. Mostly chat and code completion.
- **Domain:** Software engineering and adjacent technical roles.
- **Agentic vs assistant:** 
> Mostly chat and predictive text. Agent mode ('AI autonomously operating in the background, possibly making changes without direct oversight') was the least common mode: 61% never used it. The report reads its ownership finding as showing today's tools 'function as sophisticated assistants rather than autonomous agents'.
- **Unit of analysis:** 
> Individual (individual effectiveness, valuable work, friction, burnout); team/application (software delivery throughput and instability, team performance, code quality); product performance; organisational performance. All reported by individuals and modelled against the individual's AI adoption.
- **Measurement type:** 
> Self-report survey with modelled estimates; interviews. Cross-sectional ('our survey is a snapshot, not a video of a dynamic process').
- **Time horizon:** 
> Snapshot in mid-2025. Adoption items cover the last three months. Monthly adoption data show a surge between late 2023 and mid-2024. Median AI user interacted with AI about 2 hours on a recent workday.

### Individual effect

- **Individual speed finding:** 
> 90% use AI at work and more than 80% believe it has increased their productivity (self-report). Higher AI adoption is associated with higher individual effectiveness, the largest of the estimated effects in Figure 1/28, and with a higher share of time doing valuable work (reversed from 2024).
- **Work redistribution:** 
> The report suggests friction does not vanish but 'shifts from manual grind to deciding and verifying', through prompt iteration, result vetting and checking code that looks correct; this 'could net out to roughly no change in total friction'. Qualitative signals of work intensification: perceived capacity gains 'have invited higher expectations of work output in some organizations', so the balance of demands and resources stays the same. Valuable-work time rose with AI adoption.

### Team effect

- **Team or org finding:** 
> Higher AI adoption is associated with higher team performance, organisational performance, product performance and software delivery throughput, and with higher software delivery instability. Throughput turned 'from negative to positive' since 2024 ('a key shift from last year'), product performance from neutral to positive. Instability still rises: 'AI adoption not only fails to fix instability, it is currently associated with increasing instability.' No relationship with friction or burnout. Effects are standardised, not percentages. The executive summary's framing: 'Without this foundation, AI creates localized pockets of productivity that are often lost to downstream chaos.'
- **Collaboration change:** 
> The report tested whether relying on AI and less on colleagues weakens workplace relationships: 'Our research, however, found no link between AI adoption and a developer's sense of existential connection.' It also found (78% certainty) no association between AI adoption and a diminished sense of code ownership. Possible explanations offered: too early to see an impact, or AI creating new chances for connection through shared knowledge.
- **Quality signal:** 
> Software delivery instability (two factors, including change fail rate) rises with AI adoption. Code quality as self-assessed rises. 30% report little to no trust in AI-generated code. Instability is found to still harm product performance and burnout, with no evidence that AI weakens those harms.

### Mechanism

- **Mechanism:** 
> Amplifier framing: AI 'magnifies the strengths of high-performing organizations and the dysfunctions of struggling ones'. AI 'tends to turn up at the keyboard', so code quality and productivity benefit while friction, burnout and instability, which 'may reside beyond the individual's purview', do not. Batch size (hypothesised): instability is 'likely, in part, because it is harder to review larger batches of code'; small batches reduce the individual-effectiveness gain, supporting the theory that 'AI predominantly increases perceptions of individual effectiveness by helping developers to quickly generate a large amount of code' (moderation shown; the causal story is hypothesis). More change volume without evolved guardrails 'could increase verification and coordination costs' (speculated). Teams 'adapting for speed' while 'underlying systems have not yet evolved to safely manage AI-accelerated development' (interpretation).
- **Cost bearer:** 
> Reviewers and verifiers (friction moves to deciding and verifying); the delivery system and end users through instability; developers facing raised output expectations (work intensification, qualitative).

### Leader levers

- **High performer contrast:** 
> Seven AI capabilities amplify AI's benefits (moderation analysis): (1) clear and communicated AI stance: amplifies individual effectiveness and organisational performance, makes friction decrease, and (lesser certainty) amplifies throughput; (2) healthy data ecosystems: amplify organisational performance; (3) AI-accessible internal data: amplifies individual effectiveness and code quality; (4) strong version control practices: frequent commits amplify individual effectiveness, frequent rollback use amplifies team performance; (5) working in small batches: amplifies product performance and makes friction decrease, but slightly reduces the individual-effectiveness gain; (6) user-centric focus: amplifies team performance, and without it 'AI adoption has a negative impact on team performance'; (7) quality internal platforms: amplify organisational performance but also increase friction. Value stream management is described as a 'force multiplier' that turns local productivity gains into team and product performance (VSM chapter not read in full).
- **Leader actions:** 
> Treat AI adoption as an organisational transformation and invest in the platform, data ecosystem and core engineering disciplines. Make the AI stance clear and communicated (clarity matters more than content). Shift 'from adoption to effective use': training should teach teams 'to critically guide, evaluate, and validate AI-generated work, rather than simply encouraging usage.' Keep work in small batches. Centre users. Use the seven team profiles to diagnose team health. Treat individual effectiveness as a means, not a goal.

### Caveats

- **Limitations stated:** 
> 'our survey is a snapshot, not a video of a dynamic process.' On why some effects adapted and others did not: 'The survey data doesn't put us in a good position to answer that question.' Findings are offered to 'form hypotheses, run experiments, and measure the results' in each context. Cites METR's finding that developers slowed by 19% believed they were 20% faster, as a caution on self-report.
- **Counter evidence:** 
> Strongest counter-evidence among these sources: in 2025 AI adoption is associated with higher team performance, organisational performance, product performance and delivery throughput, not lower. No link to weaker workplace relationships or ownership. The 'teams slower' reading survives only as rising instability and as the qualitative warning that local gains are 'often lost to downstream chaos' without the right foundations, and the user-centric-focus finding that AI hurts team performance where that focus is absent.
- **Verification status:** 
> Checked against the official PDF (v. 2025.2), opened and read: 4,867 respondents; 13 June to 21 July 2025; 90% use, >80% productivity belief, 30% little or no trust; amplifier quotes; throughput reversal; instability; no link to friction, burnout or existential connection; the seven capabilities and each moderation result; small-batch quotes; agent-mode 61% never; the 2024 recap. Not checked in full: VSM and platform chapters (executive summary only), so the 'force multiplier' claim is from the summary.
- **Figure provenance:** 
> All figures from the primary PDF: executive summary (90%, >80%, 30%, seven capabilities, 90% platform adoption), Figure 1/28 (standardised effects), Figure 22 area (agent mode 61% never), demographics page (4,867), capabilities model chapter (78 interviews, 15 candidates, Figures 31-43). The report's own recap of 2024 restates it as 'an estimated 7.2% increase in software delivery instability'.

### Essay use

- **Exact quotes:** 
> Executive summary (p. 3): 'AI's primary role in software development is that of an amplifier. It magnifies the strengths of high-performing organizations and the dysfunctions of struggling ones.' (p. 3): 'Without this foundation, AI creates localized pockets of productivity that are often lost to downstream chaos.' Key findings (p. 4): 'AI adoption now improves software delivery throughput, a key shift from last year. However, it still increases delivery instability. This suggests that while teams are adapting for speed, their underlying systems have not yet evolved to safely manage AI-accelerated development.' Outcomes chapter: 'As of now, AI tends to turn up at the keyboard, which can help explain why code quality and productivity benefit, but friction, burnout, and instability may not.' 'For an individual, friction doesn't vanish so much as move: It shifts from manual grind to deciding and verifying.' 'our data shows AI adoption not only fails to fix instability, it is currently associated with increasing instability.' On connection: 'Our research, however, found no link between AI adoption and a developer's sense of existential connection.' Capabilities chapter (small batches): 'We have hypothesized that this is likely, in part, because it is harder to review larger batches of code.' 'individual effectiveness should not necessarily be pursued as a goal in and of itself.' User-centric focus: 'in the absence of a user-centric focus, AI adoption has a negative impact on team performance.'
- **Usable claim:** 
> DORA's 2025 survey of 4,867 technology professionals describes AI as an amplifier: it magnifies what is already strong or broken in an organisation. Higher AI use went with higher individual effectiveness and, by 2025, higher throughput and team performance too, but also with more delivery instability, and it had no relationship with friction or burnout. DORA warns that without the right foundations, AI creates 'localized pockets of productivity that are often lost to downstream chaos'. Teams with a clear AI stance, small batches and a strong user focus got more from AI; teams without a user focus saw AI drag their team performance down.
- **Do not use:** 
> Do not cite 2025 as showing teams slower: team performance and throughput associations are positive. Do not convert standardised effects into percentages. Do not call the batch-size explanation a finding (it is a hypothesis; moderation is what was measured). Do not say AI isolates developers; this report found no such link. Do not quote 'proven to amplify' as proof of causation (cross-sectional).
- **Overlap with existing essays:** 
> Heavily used already: would-anyone-notice-if-we-stopped.md (4,867 respondents, >80% belief), human-directed-work-ai-accelerated-workplace.md (throughput up, stability down), verification-gap-ai-code.md and contextual-anchor-ai-coding-agents.md (amplifier framing), stop-testing-what-the-agent-does-best.md ('critically guide, evaluate, and validate'), which-part-of-the-job-did-ai-take.md (wellbeing, friction, valuable-work reversal), checking-isnt-catching.md (DORA versus Faros on foundations). Fresh angles not yet used: 'localized pockets of productivity... lost to downstream chaos', friction moving to verifying, no link to existential connection, and the user-centric-focus finding that AI harms team performance without it.

## DORA 2026 insights posts

### Source

- **Citation:** 
> Three DORA (Google Cloud) insights posts, all on dora.dev/insights: (1) Baolin, J. & Harvey, N. 'Balancing AI tensions: Moving from AI adoption to effective SDLC use'. DORA, 10 March 2026. https://dora.dev/insights/balancing-ai-tensions/ (this is the 'March post on Google engineers'). (2) Conaway, E. 'Finding balance in the era of tokenmaxxing'. DORA, 2 June 2026. https://dora.dev/insights/finding-balance-in-the-era-of-tokenmaxxing/. (3) Harlan, A., Ly, K. & Tsai, M. 'Managing AI dependency: How students are establishing guardrails with AI'. DORA, 17 February 2026. https://dora.dev/insights/managing-ai-dependency/. Dates and bylines confirmed on the pages and on the dora.dev/insights index.
- **Source tier:** 
> Company research and practitioner commentary from Google's DORA programme. Balancing AI tensions: qualitative thematic analysis of an internal Google survey, not peer reviewed. Tokenmaxxing: opinion piece built on press and blog sources (WSJ, TechCrunch, Pragmatic Engineer, Medium), no new data. Managing AI dependency: mixed-methods UX study of university students, not peer reviewed.
- **Access status:** 
> Fully read: all three posts fetched directly from dora.dev and read as full page text. The 2025 DORA report that Balancing AI tensions cites for the throughput/instability finding was not opened in this pass.
- **Sponsor and incentive:** 
> DORA is 'a program run by Google Cloud' (site footer). Google sells AI coding tools (Gemini Code Assist, etc.) and cloud AI services, so it has an interest in AI adoption continuing; the posts nonetheless stress costs and trade-offs. The tokenmaxxing post is partly a pitch for DORA's own AI Capabilities Model and DORA metrics. Balancing AI tensions studies Google's own engineers using Google's internal tools.
- **Sample and method:** 
> Balancing AI tensions: 'a thematic deep dive into 1,110 open-ended survey responses from Google software engineers in Q3 2025'. The item asked how AI tools had affected their workflows 'over the previous three months'. Comments coded by use case (code generation 600+ comments; info seeking, code review, testing 150+ each; six others 50+ each) and by positive/negative theme. Use-case frequency is treated as a signal of visibility, not impact. The throughput/instability finding it repeats comes from the separate 2025 DORA survey report, not from the 1,110 comments. Tokenmaxxing: no sample; argument from DORA's prior research plus 11 cited press, blog and podcast sources accessed 4 May to 1 June 2026. Managing AI dependency: eight-month mixed-methods study (in-depth interviews and survey) of UC Berkeley students in EECS, Design and Data Science; number of participants not stated.
- **Date and recency:** 
> Published 17 Feb 2026 (dependency), 10 Mar 2026 (AI tensions), 2 Jun 2026 (tokenmaxxing). Google survey data collected Q3 2025, so it covers the period when agentic tools were arriving but mostly reflects assistant-era use. Tokenmaxxing post is about a practice the post says 'emerged in early 2026', so it is current to the agentic period.
- **Domain:** Software engineering (AI tensions, tokenmaxxing). Computing and design education (dependency post).
- **Agentic vs assistant:** 
> AI tensions: generic 'AI-powered tools' in the SDLC, mostly code generation, info seeking, review and testing; the post says AI 'has primarily targeted inner loop activities' and expects agents to move into outer loop. Tokenmaxxing: explicitly about token consumption including 'autonomous agents' and Shopify 'circuit breakers to catch runaway autonomous agents'. Dependency: chat assistants used by students.
- **Unit of analysis:** 
> AI tensions: individual engineer comments (qualitative); the throughput/instability association it cites is from the DORA 2025 survey (individual respondents describing their team/application). Tokenmaxxing: argues about individual vs team vs company measurement; no measured unit. Dependency: individual students.
- **Measurement type:** 
> AI tensions: self-report open-text survey, thematic analysis. Tokenmaxxing: argument and secondary reporting. Dependency: interviews and survey (self-report).
- **Time horizon:** 
> AI tensions: respondents asked about the previous three months of AI use (Q3 2025). Tokenmaxxing: none measured. Dependency: eight-month study window, dates not given.

### Individual effect

- **Individual speed finding:** 
> AI tensions (self-reported): 'AI successfully drives increased velocity across all ten use cases, from code generation to learning.' AI 'accelerates initial code generation and reduces the friction of starting new tasks'. Engineer quote: 'AI tools increase my productivity, they write code faster than I could, but the code is (currently) lower quality than I could write myself.' Cites the 2025 DORA report: 90% of technology professionals use AI at work and over 80% believe it has increased their productivity. No speed figures from the Google data itself.
- **Work redistribution:** 
> AI tensions: 'the time saved in creation is frequently re-allocated to auditing and verification.' Fuller wording: 'the time saved during initial code or content generation is often re-allocated to verification overhead and prompting overhead, where engineers spend significant time auditing output or fine-tuning instructions to achieve correctness.' Also shifts to the reviewer: 'Velocity gains for an individual author frequently translate into a significantly increased cognitive load for the reviewer.' And to the end of the job: the 'final stretch' of production integration 'can take more effort than if the project had been built manually from the start.' Tokenmaxxing: effort redirected into 'productivity theater', e.g. 'reports of developers running autonomous agents on nonsense projects' to stay above the average.

### Team effect

- **Collaboration change:** 
> Tokenmaxxing: leaderboards 'can also incentivize knowledge hoarding; instead of collaborating, we have heard reports of developers withholding their most effective AI use cases, strategies, and prompts to out-compete colleagues' (anecdotal, cites an On Point podcast). AI tensions: engineers use AI as 'a sounding board to externalize logic and verify assumptions before peer review', i.e. some thinking moves from peers to the tool before review; review burden on peers rises. No measured change in interaction.
- **Quality signal:** 
> AI tensions: negative themes include verification overhead, hallucinations, knowledge limitations, skill degradation and 'creating debt'. 'The drive for rapid output risks introducing subtle bugs, technical debt, and hollow documentation, at least in the short term.' 'the combination of mediocre code and generic documentation risks lowering codebase quality, effectively polluting the ecosystem.' 30% of developers report little to no trust in AI-generated code (2025 DORA report). Instability rises with adoption (2025 DORA report). Tokenmaxxing: incentives make developers 'more willing to accept low-quality, AI-generated code without rigorous review'.

### Mechanism

- **Mechanism:** 
> Shown only qualitatively (engineer comments), speculated as the link to the survey result: (1) Verification tax: low trust and confident hallucinations force engineers to audit output, eating the time saved. (2) Review bottleneck: authors generate large changelists quickly while 'the reviewer is still expected to manually audit every single line'; quote: 'AI tools are increasing the rate at which people can churn out code that needs to be reviewed'. (3) Large batches: post recommends small batches as the 'critical countermeasure' that 'translates individual efficiency gains into real-world product performance'. (4) Workflow gap: fast prototype, slow production integration. (5) Tool sprawl adds decision toil. (6) Skill erosion / false expertise. DORA itself hedges: the tension 'may explain some of our own findings'. Tokenmaxxing adds misaligned incentives (Goodhart's law) and knowledge hoarding as reasons individual activity does not become team capability, argued not shown.
- **Cost bearer:** 
> Reviewers ('significantly increased cognitive load for the reviewer'); future maintainers and the codebase (technical debt, 'polluting the ecosystem'); juniors whose learning is bypassed; budgets and infrastructure under tokenmaxxing ('low ROI and infrastructure outages'); developers under leaderboard pressure ('stress, and burnout').

### Leader levers

- **High performer contrast:** 
> AI tensions: AI 'magnifies the strengths of high-performing organizations'; organisations with 'a high-quality internal platform, strong APIs, clear workflows, and strong testing practices' get a 'powerful collaborator', while fragmented tooling and fragile infrastructure lets teams 'generate technical debt faster'. Tokenmaxxing: examples of Shopify (usage dashboard instead of leaderboard, circuit breakers), Salesforce (Agentic Work Units) and Starburst (measures AI against DORA metrics, developer velocity and incident resolution times), all from press reports.
- **Leader actions:** 
> AI tensions: measure impact, not output (stop relying on 'narrow, output-based metrics'; use SEQ, SPACE, HEART, Value Stream Management); adapt code review (AI feedback to the author while writing, context-aware review agents, 'Work in small batches', question whether async review is still optimal and invest in test automation); adjust estimates ('Don't reduce estimates before investing to close this gap'); connect AI to internal data; reduce tool sprawl; pair juniors with senior mentors and encourage manual coding for complex components. Tokenmaxxing: 'We need to start treating AI adoption and experimentation as a team activity, rather than an individual sport'; measure token use 'by team, by application, or by use case' rather than company-wide or per person; pair DORA metrics with 'cost per accepted change and code rework rates'; build 'a culture of testing, learning, and innovation' rather than forced adoption; use the DORA AI Capabilities Model.

### Caveats

- **Limitations stated:** 
> AI tensions: 'respondents may have been primed to some extent to comment on code generation based on preceding survey questions.' Use-case frequency is a signal of prominence only. Single company (Google), open-text comments, no quantification of time saved or lost. Tokenmaxxing: does not state limits; it is opinion relying on press reports ('we have seen reports', 'we have heard reports'), and its throughput-at-10x-cost line is attributed to Adnan Masood. Dependency: no participant count given.
- **Counter evidence:** 
> The 2025 DORA finding cited in AI tensions has throughput going UP with adoption at the team/application level, so it is not 'teams slower' on throughput; the cost shows up as instability. AI tensions also reports positive themes across all ten use cases and expects the trade-offs to 'diminish' as tools mature. Tokenmaxxing concedes benefits: leaderboards encourage exploration and help identify power users who can become 'AI champions'. 'Adoption does not guarantee impact, but teams cannot achieve impact without baseline adoption.'
- **Figure provenance:** 
> 1,110 responses, Q3 2025, 600+/150+/50+ comment counts: primary text of Balancing AI tensions. 90% use AI, over 80% believe productivity increased, 30% little or no trust: quoted in AI tensions from the 2025 DORA report (report itself not opened here). '~30% of developers trust AI outputs "a little" or "not at all"': primary text of tokenmaxxing post, citing the same DORA report. 'marginal increase in software delivery throughput at a 10x increase in cost': tokenmaxxing post, attributed to Masood (Medium, 20 April 2026), not DORA data. 80% report increased productivity, 30% low trust: Managing AI dependency sidebar.

### Essay use

- **Exact quotes:** 
> Balancing AI tensions (intro): 'While AI successfully accelerates initial code generation and reduces the friction of starting new tasks, the time saved in creation is frequently re-allocated to auditing and verification. This tension may explain some of our own findings: higher AI adoption is associated with an increase in both software delivery throughput and software delivery instability.' | (Research methodology): 'researchers conducted a thematic deep dive into 1,110 open-ended survey responses from Google software engineers in Q3 2025.' | (1. The push and pull on velocity): 'Consequently, the time saved during initial code or content generation is often re-allocated to verification overhead and prompting overhead, where engineers spend significant time auditing output or fine-tuning instructions to achieve correctness.' | Same section: 'Velocity gains for an individual author frequently translate into a significantly increased cognitive load for the reviewer.' | Engineer quote: 'I feel somewhat more productive, but it's at a cost. While I end up spending less time writing code, I spend more time babysitting the AI and reviewing what it is trying to do.' | Engineer quote: 'Reviewing [another's] code is so much harder than writing it. AI tools are increasing the rate at which people can churn out code that needs to be reviewed...' | (Adapt the code review process): 'Forcing large AI-generated changes into reviewable, testable units translates individual efficiency gains into real-world product performance.' | Intro: 'AI's primary role in software development is that of an amplifier. It magnifies the strengths of high-performing organizations and the dysfunctions of struggling ones.' | Finding balance in the era of tokenmaxxing (Alternatives to tokenmaxxing): 'We need to start treating AI adoption and experimentation as a team activity, rather than an individual sport.' | Same section: 'At DORA, we believe company-wide aggregates are meaningless, and individual scores are harmful.' | (Pros and cons): 'instead of collaborating, we have heard reports of developers withholding their most effective AI use cases, strategies, and prompts to out-compete colleagues.' | Conclusion: 'True, sustainable performance comes from empowering teams to collaborate, measuring holistic outcomes, and finding balance in how we build.' | Managing AI dependency (DORA Perspective sidebar): 'Without a quality internal platform and clear workflows, individual efficiency gains are often lost to "downstream chaos."'
- **Usable claim:** 
> DORA's analysis of 1,110 Google engineers' survey comments (Q3 2025) found that time saved writing code is often spent again on verification, and that an author's speed-up often becomes a heavier load for the reviewer. DORA suggests this tension may help explain its survey finding that higher AI adoption goes with both higher delivery throughput and higher instability. In June 2026 DORA argued adoption should be treated 'as a team activity, rather than an individual sport' and that individual AI usage scores are harmful.
- **Do not use:** 
> Do not present throughput/instability as a finding from the Google engineer data: it comes from the 2025 DORA survey report and DORA only says the tension 'may explain' it. Do not quote any Google-specific speed or time figure (none exists). Do not attribute the 'marginal throughput at 10x cost' line to DORA research; it is Masood's claim. Do not present prompt-hoarding or nonsense-agent anecdotes as measured. Do not say the tokenmaxxing post contains Google engineer data or mentions instability. Managing AI dependency is about students and adds little to the team argument beyond a sidebar.
- **Overlap with existing essays:** 
> Finding balance in the era of tokenmaxxing is already cited and quoted in 'Would Anyone Notice If We Stopped?' (the 'company-wide aggregates are meaningless, and individual scores are harmful' line). Balancing AI tensions and Managing AI dependency are not cited in any site essay found (grep of src/content/essays). The 2025 DORA report itself is cited in several essays (Which Part of the Job Did AI Take?, Would Anyone Notice If We Stopped?, verification-gap, human-directed-work, stop-testing). 'Overseeing Agents Is the Tiring Part' cites a different tokenmaxxing source (LeadDev).

### Fields with unverified values (those values omitted above)

- team_or_org_finding
- verification_status

## Faros AI Productivity Paradox report

### Source

- **Citation:** 
> Faros Research (Faros AI). 'The AI Productivity Paradox Report 2025' (blog summary titled 'AI coding assistants increase developer output, but not company productivity'). Faros AI blog, 23 July 2025. https://www.faros.ai/blog/ai-productivity-paradox-report-2025. Versioning note on page: 'reflects analysis as of June 2025.' Full gated report not opened.
- **Source tier:** 
> Vendor research (engineering-intelligence vendor analysing its own customers' telemetry). Not peer reviewed.
- **Access status:** 
> Blog summary with methodology note fully read (page fetched directly). The full downloadable report, which holds the 'specific strategies' and five enablers in detail, was not opened (gated).
- **Sponsor and incentive:** 
> Published by Faros, which sells engineering analytics and now AI spend, governance and ROI products ('Track token spend, outcomes, and AI engineering efficiency across your teams'). A finding that AI gains are invisible without lifecycle-wide measurement supports demand for its product.
- **Sample and method:** 
> Telemetry 'from 1,255 teams and over 10,000 developers across multiple companies' (number of companies not stated; the minimum per reported metric is 6). Sources: task management, IDEs, static analysis, CI/CD, version control, incident management and HR metadata. Up to two years of history aggregated by quarter. AI adoption = use of coding assistants such as GitHub Copilot, Cursor, Claude Code, Windsurf. Metrics standardised per company; Spearman rank correlation with AI usage; only metrics with data from at least 6 companies and p < 0.05 reported; for each team, percent change between the two lowest-AI-adoption quarters and the two highest; outliers and metrics with thin history excluded. Faros customers, so self-selected.
- **Date and recency:** 
> Published 23 July 2025; analysis as of June 2025; data up to two years before that (roughly mid-2023 to mid-2025). Predates most agentic use: the report says 'most developers use only autocomplete features' and agentic task execution remains 'largely untapped'.
- **Domain:** Software engineering.
- **Agentic vs assistant:** 
> Mostly autocomplete-style coding assistants. Definition includes tools with agentic modes, but the report finds 'Advanced capabilities like chat, context-aware review, or agentic task execution remain largely untapped.'
- **Unit of analysis:** 
> Team-level per-developer metrics for the output findings (developers 'on teams with high AI adoption'); company level for the null organisational finding.
- **Measurement type:** Telemetry, correlational (within-company, within-team change over time).
- **Time horizon:** 
> Up to two years, comparing a team's two lowest-adoption quarters with its two highest. Report notes widespread usage (>60% weekly active) 'only began in the last two to three quarters'.

### Individual effect

- **Individual speed finding:** 
> Measured (telemetry), reported per developer on high-adoption teams: 'complete 21% more tasks and merge 98% more pull requests'; 'touch 9% more tasks and 47% more pull requests per day'.
- **Work redistribution:** 
> Into review: 'PR review time increases 91%'. Into orchestration and context switching: developers are 'initiating, unblocking, and validating AI-generated contributions across multiple workstreams', so 'higher context switching is expected'. Into bigger changes: '154% increase in average PR size'.

### Team effect

- **Team or org finding:** 
> No organisational gain: 'we observed no significant correlation between AI adoption and improvements at the company level. Across overall throughput, DORA metrics, and quality KPIs, the gains observed in team behavior do not scale when aggregated.' Team-level: more tasks and PRs, PR review time up 91%, bugs per developer up 9%, PR size up 154%.
- **Collaboration change:** 
> Not measured directly. Inferred: more review load on peers (review time up 91%), more workstreams per developer. Uneven adoption across interdependent teams: 'because software delivery is inherently cross-functional, accelerating one team in isolation rarely translates to meaningful gains at the organizational level.'
- **Quality signal:** 
> 'AI adoption is consistently associated with a 9% increase in bugs per developer and a 154% increase in average PR size.' Modest correlation with 'fewer code smells and higher test coverage' from 'limited time series data'.

### Mechanism

- **Mechanism:** 
> Stated as interpretation of correlations (suggested, not shown causally): review bottleneck ('a critical bottleneck: human approval'); Amdahl's law framing ('a system moves only as fast as its slowest link'); 'review bottlenecks, brittle testing, and slow release pipelines can't match the new velocity'; bigger batches (PR size up 154%); uneven adoption across interdependent teams; adoption only recently at critical mass; adoption skewed to less tenured engineers; surface-level (autocomplete-only) use. 'This suggests that downstream bottlenecks are absorbing the value created by AI tools'.
- **Cost bearer:** 
> Reviewers and approvers (review time), downstream testing and release systems ('placing greater pressure on review and testing systems downstream'), and developers juggling more workstreams.

### Leader levers

- **Leader actions:** 
> Blog: most organisations run 'bottom-up experimentation with no structure, training, overarching strategy, instrumentation, or best practice sharing'; points to five enablers (workflow design, governance, infrastructure, training, cross-functional alignment) and 'lifecycle-wide modernization'. Detailed actions are in the gated report and not verified.

### Caveats

- **Limitations stated:** 
> 'Versioning note: This version of the report reflects analysis as of June 2025. Future editions may expand coverage as AI usage matures across more organizations and product features evolve.' Quality improvements come 'from limited time series data'. Methodology is correlational (Spearman). The report attributes part of the plateau to adoption being recent and shallow. Not stated but evident: customer sample, company count not given, no causal identification.
- **Counter evidence:** 
> Individual and team output does rise (21% more tasks, 98% more merged PRs), so teams are not slower in raw output; the claim is that gains do not show at company level. Some quality indicators improve modestly (fewer code smells, higher test coverage). Faros reads higher context switching as a possible new operating model rather than purely negative. The null company result could reflect recency of adoption rather than a structural ceiling, as the report itself suggests.
- **Figure provenance:** 
> All figures (21%, 98%, 91%, 9% more tasks touched, 47% more PRs per day, 9% bugs, 154% PR size, >60% weekly active users, 10,000+ developers, 1,255 teams, >=6 companies, p < 0.05, over 75% of developers use assistants) seen in the primary Faros blog text. The 75% figure is attributed by search snippets to a Stack Overflow survey but the page itself gives no source. A 135,000 developers / 435 companies figure seen in a LinkedIn snippet belongs to DX's Q4 report, not Faros. The 22,000 developers / 4,000 teams figure belongs to Faros's separate 2026 'Acceleration Whiplash' report.

### Essay use

- **Exact quotes:** 
> Finding #1: 'Developers on teams with high AI adoption complete 21% more tasks and merge 98% more pull requests, but PR review time increases 91%, revealing a critical bottleneck: human approval.' | Finding #1: 'AI-driven coding gains evaporate when review bottlenecks, brittle testing, and slow release pipelines can't match the new velocity, a reality captured by Amdahl's Law: a system moves only as fast as its slowest link.' (original uses a dash before 'a reality') | Finding #3: 'AI adoption is consistently associated with a 9% increase in bugs per developer and a 154% increase in average PR size.' | Finding #4: 'Despite these team-level changes, we observed no significant correlation between AI adoption and improvements at the company level. Across overall throughput, DORA metrics, and quality KPIs, the gains observed in team behavior do not scale when aggregated.' | Finding #4: 'This suggests that downstream bottlenecks are absorbing the value created by AI tools, and that inconsistent AI adoption patterns throughout the organization ... are erasing team-level gains.' | Adoption patterns: 'accelerating one team in isolation rarely translates to meaningful gains at the organizational level.' | Leaders: 'In most organizations, AI usage is still driven by bottom-up experimentation with no structure, training, overarching strategy, instrumentation, or best practice sharing.'
- **Usable claim:** 
> Faros's telemetry from over 10,000 developers in 1,255 teams (data to June 2025) found that developers on high-AI-adoption teams completed 21% more tasks and merged 98% more pull requests, while PR review time rose 91% and average PR size rose 154%. At company level it found no significant correlation between AI adoption and improvement in throughput, DORA metrics or quality. These are correlations from a vendor analysing its own customers.
- **Do not use:** 
> Do not say Faros proved AI causes the review slowdown (correlational). Do not give a company count (not stated). Do not mix in the 2026 Acceleration Whiplash figures (22,000 developers, 441% review time) as if from this report. Do not cite the 135,000 developers figure (DX, not Faros). Do not describe the 'rare companies' strategies; they were not read. Do not present the data as agent-era: most usage was autocomplete.
- **Overlap with existing essays:** 
> Already used in 'Who Owns the Review Queue?' (98% more PRs, 154% bigger PRs, 91% review time, no company-level correlation) and in 'human-directed-work-ai-accelerated-workplace'. The 2026 Faros Acceleration Whiplash report is used in 'Would Anyone Notice If We Stopped?', 'verification-gap-ai-code' and 'checking-isnt-catching'. Reuse would repeat 'Who Owns the Review Queue?' closely.

### Fields with unverified values (those values omitted above)

- high_performer_contrast
- verification_status

## DX AI-assisted engineering impact reports

### Source

- **Citation:** 
> Three DX (getdx.com) publications: (1) Tacho, L. 'AI-assisted engineering: Q4 impact report'. DX, PDF created 4 Nov 2025. https://getdx.com/uploads/ai-assisted-engineering-q4-impact-report.pdf. (2) Reock, J. 'AI-assisted engineering: Q1 impact report'. DX, released 14 April 2026 (newsletter date). https://getdx.com/uploads/ai-assisted-engineering-q1-impact-report.pdf. (3) DX (author page: Abi Noda). 'AI and engineering velocity: A longitudinal analysis'. DX, released 28 April 2026 (news release date). https://getdx.com/report/ai-and-engineering-velocity-a-longitudinal-analysis/. Supporting DX posts: Reock, J. 'AI productivity gains are 10%, not 10x', Engineering Enablement newsletter, 11 March 2026 (later edited); Noda, A. 'AI productivity gains: More modest than expected' (transcript with Brian Houck), getdx.com/blog; DX news release 'New data: AI's impact on engineering velocity is more modest than expected', 28 April 2026.
- **Source tier:** 
> Vendor research (developer-productivity analytics vendor analysing its customer data). Not peer reviewed.
- **Access status:** 
> Q4 report PDF: fully read (text extracted). Q1 2026 report PDF: key pages read as rendered images (adoption, time savings, AI-authored code, PR throughput, quality, methodology); body text did not extract cleanly so not every page read. Longitudinal report: executive summary on landing page, DX news release, DX blog transcript and newsletter fully read; full gated PDF not opened.
- **Sample and method:** 
> Q4 2025 report: 'data from 435 companies, across a combined sample of over 135,000 developers, from the time period of July 1, 2025 to October 16, 2025'; each chart uses a subset (e.g. 85,350 developers for adoption, 61,800 developers at 376 companies for PR throughput, 58,330 for time savings). Usage levels from AI tool telemetry (Copilot, Cursor, Claude Code) over previous 4 weeks; time savings self-reported via closed-option survey. Cross-sectional comparison by usage frequency. Q1 2026 report: 'data from close to 500 companies for the time period of 10/17/2025 to 02/01/2026'; charts labelled 'Sample from 400+ companies'; no developer count given. Longitudinal analysis: PR throughput 'from November 2024 to February 2026 across a sample of more than 400 companies where AI adoption rose sharply'; per Noda, companies had over 75% monthly active AI use, over 100 engineers, excluded M&A, IPOs, liquidity or regulatory events; organisation-level longitudinal comparison rather than users vs non-users; excluded teams with individual PR throughput targets; plus qualitative developer interviews. The newsletter describes 'a random sample out of 400 companies'.
- **Date and recency:** 
> Q4 report data Jul to Oct 2025, published Nov 2025. Q1 report data Oct 2025 to Feb 2026, published April 2026. Longitudinal data Nov 2024 to Feb 2026, published April 2026 (preliminary figures March 2026). These span the arrival of agentic tools; Q1 report credits Opus 4.5 and spec-driven development in Nov-Dec 2025.
- **Domain:** Software engineering.
- **Agentic vs assistant:** 
> AI coding assistants including agentic IDEs and CLI agents (GitHub Copilot, Cursor, Claude Code). Q4 report notes 'agentic IDEs are associated with higher throughput'. Longitudinal interviews mention waiting on agents. Mixed assistant and agentic.
- **Unit of analysis:** 
> Q4 and Q1 PR-per-week findings: individual developer, grouped by AI usage frequency (cross-sectional). Time savings: individual self-report. Longitudinal throughput: organisation (median change across 400+ companies). Quality: company-level quarter-over-quarter change.
- **Measurement type:** 
> Telemetry (PR throughput, AI tool usage) plus self-report surveys (time savings, AI-authored code, change confidence) plus qualitative interviews (longitudinal report).
- **Time horizon:** 
> Longitudinal: about 16 months (Nov 2024 to Feb 2026). Quarterly reports: point-in-time snapshots of about 3.5 months each, usage level based on prior 4 weeks.

### Individual effect

- **Individual speed finding:** 
> Q4 2025 (telemetry, cross-sectional): 'Daily users of AI merge a median average of 2.3 PRs per week, followed by 1.8 PRs/week for weekly AI users, and 1.5 PRs/week for monthly AI users', non-users 1.4; headline 'Daily AI users ship 60% more PRs than non-users'. Q1 2026: 'Daily users of AI merge a median of 2.4 PRs per week (compared to 2.2 in previous report)'; weekly 1.9, monthly 1.6, non-users 1.5. Self-reported time savings: 3.6 h/week average (Q4), 3.9 h/week (Q1), daily users 4.72 h/week (Q1). DX says these are correlations: 'it's still possible that this increase in speed doesn't lead to better business results.' Brian Houck (in DX transcript, his own research): about 40% more PRs per hour of hands-on coding time.
- **Work redistribution:** 
> News release: developers described 'a "net-zero" dynamic: time saved writing code is consumed by increased review, validation, and remediation of AI-generated output.' Self-reported savings 'aren't translating proportionally into throughput. Where that time is going is still an open question.' Noda hypotheses: savings spread across all activities since coding is about 14% of time; side effects 'like overseeing the work, QAing it, reviewing it'; time spent waiting for agents. Q1: engineering managers using AI daily now ship 4x as much code (managers returning to coding).

### Team effect

- **Team or org finding:** 
> Longitudinal: 'AI tool usage increased by an average of 65%, while median PR throughput increased by an average 7.76%. For most organizations, a 5-15% throughput gain is what the current generation of AI coding tools is delivering.' News release: mean 13.1% 'driven by a small number of outliers'; 'Even at the 90th percentile, gains reached only ~44%.' (Noda in the transcript gives mean 'around 11%'.) Quality (Q1): 'some companies increasing [Change Failure Rate] by almost 2%. Given an industry benchmark of 4%, this indicates that some companies are shipping as many as 50% more defects than before'; quality 'varied and volatile'. Q4: 'some organizations are seeing clear improvement to quality as AI usage increases, others are seeing serious degradation.'
- **Collaboration change:** 
> Not measured. News release lists 'team-level friction that prevents shared workflows from forming' and 'Cognitive debt: shared understanding of systems erodes as AI-generated code outpaces what teams can absorb' as contributing factors (from interviews). Noda: 'a lot of social friction and cultural clashes that are inhibiting full adoption.'
- **Quality signal:** 
> Change failure rate swings by company; some up almost 2 points on a 4% benchmark ('as many as 50% more defects'). Change confidence and maintainability scores swing widely quarter to quarter by company (Q1 charts). News release: 'AI-generated defects reaching production', cognitive debt, 'False velocity: more PRs merged without a corresponding increase in business outcomes'. AI-authored share of merged code 22% (Q4) to 27.4% (Q1), self-reported.

### Mechanism

- **Mechanism:** 
> From qualitative interviews (reported themes, not shown causally): coding is a small share of the job ('Coding represents only ~16% of a developer's day' in the release; Noda cites Houck's Microsoft study at about 14%); 'writing code was never the bottleneck'; new bottlenecks 'like review burden, technical debt, cognitive debt'; skill gaps; tools lacking institutional context; 'team-level friction that prevents shared workflows from forming'; adoption friction. Newsletter: 'Planning, alignment, scoping, code review, and handoffs, the human parts of the SDLC, remain largely untouched.' Noda on why time savings do not show: 'We don't know yet, this requires more research.'
- **Cost bearer:** 
> Reviewers and validators (review, validation, remediation); production users and on-call (defects reaching production); the team's shared understanding (cognitive debt); budgets (cost named as a top customer concern).

### Leader levers

- **High performer contrast:** 
> Not established. Noda: 'We don't have a great answer to this yet.' He offers an anecdotal view: 'an all-in culture, a fully bought-in organization with centralized rollout and championing of AI tools ... infusing AI into the entire SDLC, not just coding'. DX is still checking whether top-range gains are 'real, material gains or superficial, inflated numbers'. Q4 report: structured enablement in traditional enterprises is 'a key indicator of AI success'.
- **Leader actions:** 
> Reset expectations ('leaders may need to reset expectations internally'); look 'left and right of code' at the other 86% of the SDLC; improve developer experience (deep work, documentation); separate 'acceleration' (faster humans) from 'augmentation' (agent capacity) when measuring; keep consistent measures pre, during and post; beware 'false velocity'; Q4/Q1: 'thoughtful measurement, implementation strategies, and proper training'; structured rollout and enablement.

### Caveats

- **Limitations stated:** 
> Quarterly reports: 'there is no "average experience" when it comes to AI impact'; comparing users with non-users is increasingly hard as non-user samples shrink; 'Each analysis in this report reflects the subset of developers and companies with available data'; point-in-time snapshot expected to change rapidly; PR throughput is 'not a perfect measure'. Noda: 'it's really hard to single out causality'; cross-sectional comparisons flatter AI users because 'the developers using AI were already the ones coding the most'; PR throughput chosen for practicality; TrueThroughput explored. Q1 PR figures correlational: 'it's still possible that this increase in speed doesn't lead to better business results.'
- **Counter evidence:** 
> Throughput did rise (median 7.76%, mean 13.1%, 90th percentile ~44%); DX calls a 10% gain real and equal to 50 extra engineers in a 500-engineer organisation. Some organisations see quality improve. Q1 notes non-users' throughput also rose, 'possibly indicating cascading effects to entire development organizations'. The data show modest team/org gains, not team slowdowns.

### Essay use

- **Exact quotes:** 
> Longitudinal landing page (Executive summary): 'During the study period, AI tool usage increased by an average of 65%, while median PR throughput increased by an average 7.76%. For most organizations, a 5-15% throughput gain is what the current generation of AI coding tools is delivering.' (original uses an en dash in 5-15%) | DX news release, 28 Apr 2026: 'Developers described a "net-zero" dynamic: time saved writing code is consumed by increased review, validation, and remediation of AI-generated output.' | Same: 'Self-reported time savings are real, but they aren't translating proportionally into throughput. Where that time is going is still an open question.' | Same: 'Cognitive debt' described as 'shared understanding of systems erodes as AI-generated code outpaces what teams can absorb'. | Newsletter, 11 Mar 2026: 'writing code was never the bottleneck.' and developer quote: 'A four-day task might take three. But that doesn't mean I'm shipping 3x more PRs.' | Noda, blog transcript: 'it's really hard to single out causality.' and on time savings: 'We don't know yet, this requires more research.' | Q4 report p.6: 'Daily users of AI merge a median average of 2.3 PRs per week' and 'it's still possible that this increase in speed doesn't lead to better business results.' | Q1 report p.6: 'Daily users of AI merge a median of 2.4 PRs per week (compared to 2.2 in previous report)'. | Q1 report p.7: 'some companies are shipping as many as 50% more defects than before.'
- **Usable claim:** 
> Across more than 400 companies DX tracked from November 2024 to February 2026, AI tool usage rose by an average of 65% while median PR throughput rose 7.76%; DX says most organisations land in a 5-15% range. Developers told DX that time saved writing code was taken up by review, validation and fixing AI output, and DX says it does not yet know where the rest of the self-reported time savings go. Daily AI users merge more PRs than light users (2.4 vs 1.6 a week, Q1 2026), but DX notes this is a correlation and heavy users may already be the most prolific coders.
- **Do not use:** 
> '121,000 developers': not found in any DX source; drop it. Do not treat daily-user vs non-user PR gaps as AI's causal effect (DX itself warns of selection). Do not cite the 13.1% mean without noting it is outlier-driven and that Noda gave ~11%. Do not say the Q1 report covers a stated number of developers. Do not use Q1's '10-15% increases' line for the longitudinal study; it conflicts with the 7.76% median. Do not cite 'previous quarter 2.2' as Q4's figure (Q4 says 2.3). Do not present the Amazon outage number as DX research.
- **Overlap with existing essays:** 
> No site essay found citing DX, getdx.com, the 7.76% figure or the longitudinal study (grep of src/content/essays). 'Which Part of the Job Did AI Take?' and 'Would Anyone Notice If We Stopped?' cite Atlassian's State of Developer Experience 2026, a related but different source.

### Fields with unverified values (those values omitted above)

- figure_provenance
- sponsor_and_incentive
- verification_status

## Jellyfish AI engineering trends and 2026 State of Engineering Management

### Source

- **Citation:** 
> Two separate Jellyfish publications, often conflated. (1) Jellyfish, '2026 State of Engineering Management Report' (SEMR), web summary https://jellyfish.co/2026-state-of-engineering-management/ and press release 'AI Adoption Improving Engineering Productivity and Job Satisfaction, Jellyfish Report Finds', 7 May 2026, https://jellyfish.co/blog/ai-adoption-improving-engineering-productivity-and-job-satisfaction-jellyfish-report-finds/. (2) Jellyfish Research, 'AI Engineering Trends', a monthly-updated telemetry page, https://jellyfish.co/ai-engineering-trends/ (editions read via Wayback Machine: 'Last updated February 17, 2026' captured 7 Mar 2026; 'February 2026' captured 18 Apr 2026; July 2026 edition captured 16 Jul 2026; 'August 2026' captured 31 Aug 2026; October edition captured 11 Oct 2026; 'November 2026' captured 18 Nov 2026; live December 2026 edition fetched 15 Dec 2026).
- **Source tier:** 
> Vendor or company research (survey report plus vendor platform telemetry dashboard). Not peer reviewed.
- **Access status:** 
> SEMR: web summary page fully read; the 18-page full PDF is email-gated and was NOT read. Press release fully read. AI Engineering Trends: page text of seven editions read (archived HTML via Wayback, plus live page); chart data embedded in JavaScript was not parsed, so only figures stated in text or stat blocks are used. The New Stack coverage (19 Mar 2026) returned HTTP 403 and was seen only as a search snippet.
- **Sponsor and incentive:** 
> Jellyfish publishes both and sells an engineering management and AI-impact measurement platform. Its pages close with 'Request a demo' and report downloads that collect work email. Findings that AI adoption pays off but needs measurement support its product. The SEMR quotes Jellyfish's CEO on 'improvements of 100-150% and beyond' at advanced teams.
- **Sample and method:** 
> SEMR (SURVEY, self-report): 636 full-time engineering professionals globally across IC, management and executive roles, team sizes from under 10 to 500+ engineers, online survey conducted March 2026. Sampling, recruitment and weighting not described on the summary page. AI Engineering Trends (TELEMETRY, observed): Jellyfish customer platform data from GitHub, Jira, AI coding tools (Copilot, Claude Code, Cursor, Devin, review bots and others). Scope grows each edition: Feb 2026 editions '200K' engineers, '20M' PRs (later '37M'), '700+' companies; July 2026 '200K', '37M', '1000+'; August 2026 '276K', '99M', '1300+'; November 2026 '302K', '113M', '1300+'; December 2026 '308K', '121M', '1300+'. Metrics are computed per company and shown as distributions or by adoption tier. Autonomous agent PR = opened by an agent identity or containing commits by an agent identity (definition changed across editions; the July edition counted only the opening user). AI-only review ('agentic-merged') = merged PRs whose only review activity, comments or formal reviews, came from AI tools.
- **Date and recency:** 
> SEMR survey March 2026, published 7 May 2026. AI Engineering Trends data run from late 2025 to November 2026, updated monthly. All of it is within the agentic period (Claude Code, Copilot coding agent, Devin).
- **Domain:** Software engineering.
- **Agentic vs assistant:** 
> Both. SEMR asks about AI coding tools generally (use cases: writing, review, explanation). Trends page separates AI-assisted code (AI Code %), autonomous agent PRs, AI-only review and 'software factory' agent pipelines.
- **Unit of analysis:** 
> SEMR: individual respondent. Trends: company (per-company percentages shown as medians and percentiles, or companies grouped by adoption tier); token productivity at the developer-week level.
- **Measurement type:** 
> SEMR: self-report survey. Trends: telemetry (observed platform data), correlational only; the December edition states correlations are not causal.
- **Time horizon:** 
> Cross-sectional snapshots. Trends PR throughput comparisons use trailing three-month averages by adoption tier; cost per PR and bug rate compare about a year (Oct 2025 to Oct or Nov 2026). No before/after within-firm design (that is the separate Chen and Stratton paper).

### Individual effect

- **Individual speed finding:** 
> SEMR (self-report): 64% believe they achieve at least a 25% increase in developer velocity and productivity using AI; 'Only four respondents said AI is slowing them down.' 97% of very high adopters vs 60% of low adopters say AI boosts team productivity. Trends (telemetry, developer-week): a tenfold rise in weekly tokens from the median developer-week buys about 2.3x (Nov edition) or 2.4x (Dec edition) the merged PRs, with gains tapering. No task-time measure.
- **Work redistribution:** 
> SEMR: code review rose as an AI USE CASE, from about 20% of respondents in 2025 to 49.2% in 2026 (second after code writing, 53.1%). This is the share of respondents using AI for review, NOT a share of time spent on review. One anonymous IC quote: 'Less time spent reviewing code and analyzing exceptional or edge cases.' 60% of very high adopters vs 38% of low adopters expect time on roadmap work to increase. Trends: review shifts to AI; median company merges a small share of PRs with AI as the only reviewer (0.7% in Aug/Sep 2026 and Nov 2026 editions; 0.6% Oct; 0.9% Dec) while leading adopters reach 3.5%+ (Aug), 9%+ (Oct), 10% (Nov), 12.8% (Dec).

### Team effect

- **Team or org finding:** 
> All telemetry, company level, correlational. PR throughput: top AI adoption tier about 2x merged PRs per engineer vs lowest (Feb 2026), +79% / 1.8x (July 2026; SEMR page cites 1.8x). Agent share of PRs at top adopters rose quickly: 'PR throughput from autonomous agents for top adopters' 8% (Feb 17 edition) and 14% (Feb edition captured April); 42% (July); 48% (August, Jellyfish banner: 'Nearly half of PRs at top AI adopters are now opened by agents'); SEMR page says 21% for top adopters. By November the median company had 35% of merged PRs with agent involvement and leading companies 67% (December: 41% and 72%), under the broader 'agent identity opened or committed' definition. Cost per merged PR fell by about half over a year (Nov: $1,377 to $685; Dec: $1,577 to $800) because throughput rose while salary cost held about flat. Headcount: the median company ended Q3 at 98% of Q1 headcount while spending 3.6x as much per engineer (Dec). No team-level lead time, review wait or coordination measure appears in the text of any edition read.
- **Collaboration change:** 
> No measured change in peer interaction. Indirect: rising AI-only review (PRs merged with no human review input) at leading adopters, which removes a human-to-human review step for that slice. SEMR quotes only: an executive describing smaller team structures; an IC saying people 'go rogue and use AI for own benefit, but not always the organizations.'
- **Quality signal:** 
> Telemetry: PR revert rate rose 4-8% relative to baseline in higher adoption tiers (+0.02 to 0.04 percentage points), and the July edition notes the relative gap came from the baseline falling. Bug rate per 100 merged PRs did not rise while tokens per engineer rose about eightfold (median 16.6 in Oct 2025 to 14.1 in Oct 2026; Dec edition 16.7 to 12.2). Survey quotes raise quality drift, duplicated logic, 'harder reviews' and tech debt as concerns.

### Mechanism

- **Mechanism:** 
> Mostly not addressed. The Trends page poses 'Are there new bottlenecks (e.g. delayed PR reviews) limiting broader productivity gains?' as a question for leaders but publishes no review-time metric in the text read. SEMR quotes speculate: an executive says Product Management 'is becoming more and more a bottleneck'; an IC says 'AI can amplify throughput without improving alignment, so teams may ship more while accumulating more tech debt'. Both are opinion, not shown. The review-time mechanism from Jellyfish DATA is in Chen and Stratton (separate paper), not here.
- **Cost bearer:** 
> Not measured. Survey quotes point to reviewers ('harder reviews'), future maintainers (tech debt, KTLO) and product management. Telemetry shows AI-only review spreading, so for that slice the cost of review shifts from human reviewers to whoever handles defects later [uncertain: inference, not stated by Jellyfish].

### Leader levers

- **High performer contrast:** 
> Very high adopters report better productivity, satisfaction, efficiency and growth outlook (97/71/81/92% vs 60/45/56/69% for low adopters, self-report). Only 10% report strong enablement and high adoption. Telemetry top adopters show about 1.8x to 2x PR throughput and much higher agent PR shares. No evidence on what high performers do differently in review or coordination.
- **Leader actions:** 
> Vendor framing only: measure adoption, impact and cost; ask whether delayed PR reviews or runaway costs limit returns; watch token cost and ROI. SEMR advisor quote expects 'the industry to pay more attention to token costs and ROI'. An executive quote describes adapting process and team structure and sharing best practice. No tested intervention.

### Caveats

- **Limitations stated:** 
> Trends page (Dec 2026): 'As with all comparisons in this report, the relationship is correlational rather than causal.' July edition: revert-rate relative increase 'is due to a decline in the metric for the baseline (as opposed to an increase in metric for the higher tiers)'. SEMR summary gives no sampling method. Unstated but visible: customer base only (firms that buy engineering analytics); scope and metric definitions change between monthly editions, so figures from different editions are not comparable; the agent PR definition widened from 'opening user id' to 'opening or committing identity'; PRs are not a measure of value; the survey is vendor-run and self-selected.
- **Counter evidence:** 
> Cuts against 'teams slower': company-level telemetry shows higher merged-PR throughput at higher adoption tiers, cost per merged PR halving, and bug rate flat or falling as token use rose eightfold. Almost no respondents (four of 636) said AI slows them down. However, throughput is counted in PRs, not delivered outcomes, and nothing here measures review wait or lead time.
- **Verification status:** 
> CHECKED in primary pages opened: SEMR 636 respondents, March 2026; code review use case 49.2% (2026) vs about 20% (2025); 64% report 25%+ gain; top adopters 1.8x PR throughput and 21% agent PRs (SEMR page); Trends Feb 2026 scope 200K engineers, 20M PRs, 700+ companies; agent PR share for top adopters 8%, 14%, 42%, 48% across editions; median company 'auto-merges just 0.7%' (Aug/Sep and Nov editions); 35%/67% and 41%/72% agent involvement; cost per PR; bug rate; revert rate. NOT SUPPORTED: 'code review became the number two time sink (49%, up from 20%)'. The 49% is the second most common AI use case, not a time sink [uncertain whether the gated full PDF has a separate time-sink question; not opened]. 'Agents open nearly half of PRs at top adopters' is a Jellyfish banner and the August edition (48%), but varies by edition. NOT CHECKED: The New Stack article (403).
- **Figure provenance:** 
> 49.2% / 20% code review: SEMR web summary text and chart (primary). 636 respondents, March 2026: SEMR methodology box and press release (primary). 200K engineers / 20M PRs / 700+ companies: Trends stat block, Feb 17 2026 edition, archived (primary). 37M PRs / 1,000+ companies: Feb-Apr Trends editions and SEMR press release (primary). 0.7% median auto-merge: Trends 'AI-Only Reviews' section, Aug 2026 and Nov 2026 editions, archived (primary); 0.6% Oct, 0.9% Dec live page. 48% / 42% / 14% / 8% agent PRs at top adopters: Trends stat blocks, archived editions (primary). 21% agent PRs and 1.8x: SEMR web page (primary). 'Nearly half of PRs at top AI adopters are now opened by agents': Jellyfish site banner seen in search result titles (search snippet). The New Stack review-burden summary: search snippet only.

### Essay use

- **Exact quotes:** 
- "Code writing is still the top use case at 53%. The bigger shift is in code review. In 2025, it sat near the bottom of the pack at 20%. In 2026, it's second at 49%, behind only writing." (SEMR web summary, 'AI usage patterns')
- "AI's role has expanded beyond generation. Engineers are using it to review, explain, and debug code at rates that didn't exist a year ago." (SEMR web summary, 'AI usage patterns')
- "Number Surveyed 636 respondents ... Survey Conducted March 2026" (SEMR methodology box)
- "Only four respondents said AI is slowing them down." (SEMR key findings)
- "Jellyfish data from 1,000+ companies tells a similar story: top AI adopters see 1.8x PR throughput, and autonomous agents are now generating 21% of PRs for those teams." (SEMR web summary, 'Jellyfish platform data')
- "Engineers pushed to deliver more, faster means less code ownership and increased potential for lower code quality. Less time spent reviewing code and analyzing exceptional or edge cases." (SEMR respondent quote, unattributed)
- "Increasing engineering productivity doesn't mean they are building the right things. ... Product Management is becoming more and more a bottleneck" (SEMR respondent quote)
- "Total Engineers 200K | Pull Requests 20M | Companies 700+" (AI Engineering Trends stat block, 'Last updated: February 17, 2026', archived 7 Mar 2026)
- "Jellyfish measures AI-Only Review as the fraction of a company's merged pull requests whose only review activity, whether comments or formal reviews, came from AI tools, with no human review input before merge." (AI Engineering Trends, August 2026 edition)
- "While the median company auto-merges just 0.7% of its PRs, lead adopters of this workflow are shipping 3.5%+ of their PRs without human review." (AI Engineering Trends, August 2026 edition)
- "While the median company auto-merges just 0.7% of its PRs, lead adopters of this workflow merge 10% of their PRs with no human review, and the gap between the two keeps widening." (AI Engineering Trends, November 2026 edition)
- "Autonomous agent PRs | of PR throughput for top adopters | 48%" (AI Engineering Trends stat block, August 2026 edition)
- "Agent involvement rose again in October: the median company now has 35% of its merged PRs with agent involvement, and leading companies 67%." (AI Engineering Trends, November 2026 edition)
- "Are there new bottlenecks (e.g. delayed PR reviews) limiting broader productivity gains?" (AI Engineering Trends, 'Impact' section, Feb to July 2026 editions)
- "As with all comparisons in this report, the relationship is correlational rather than causal." (AI Engineering Trends, December 2026 edition)
- **Usable claim:** 
> In Jellyfish's March 2026 survey of 636 engineering professionals, code review became the second most common use of AI tools (49%, up from 20% a year earlier). Separately, Jellyfish's customer telemetry shows agents opening a large and fast-growing share of PRs at the heaviest adopters (48% in its August 2026 data), while the median company merged only about 0.7% of its PRs with an AI tool as the only reviewer. Both are vendor figures and correlational.
- **Do not use:** 
> Do not call code review a 'time sink' or say 49% of time goes to review: 49% is the share of respondents using AI for review. Do not attribute survey figures to the 200K-engineer / 20M-PR telemetry, or telemetry figures to the 636-person survey. Do not say '0.7% auto-merge' means merged without any review: it means AI was the only reviewer. Do not combine figures from different monthly editions as one dataset (scope, definitions and values shift: 0.6% to 0.9%, 8% to 48%). Do not use Jellyfish throughput or bug-rate trends as evidence that teams got slower; they point the other way.
- **Overlap with existing essays:** 
> This SEMR and Trends material is not used in any site essay. Jellyfish DATA is already used in 'Who Owns the Review Queue?' through the Chen and Stratton Harvard paper (445M events, 655 firms). Keep the two clearly distinct. Not used in Would Anyone Notice If We Stopped?, Overseeing Agents Is the Tiring Part or The First Rung.

### Fields with unverified values (those values omitted above)

- cost_bearer: shift of review cost to later defect handling is an inference
- verification_status: whether the gated full SEMR PDF contains a separate time-sink question

## LinearB benchmarks on AI pull requests

### Source

- **Citation:** 
> LinearB, '2026 Software Engineering Benchmarks Report: The AI productivity edition', PDF created 9 Dec 2025. https://assets.linearb.io/image/upload/v1765300694/resources/LinearB_2026_Software_Engineering_Benchmarks_Report.pdf (landing page https://linearb.io/resources/engineering-benchmarks-report).
- **Source tier:** 
> Vendor or company research (benchmark telemetry plus a vendor-run leadership survey). Not peer reviewed.
- **Access status:** 
> Fully read for the relevant sections: PDF re-downloaded on 15 Dec 2026 and text-extracted (pdftotext). Pages read: method (p.3), PR type definitions (p.16), PR size (p.17-18), pickup and review time (p.19-20), acceptance (p.12-13, p.21-23). Also cross-checked against the earlier project research file research/ai-review-bottleneck/results/LinearB_2026_Benchmarks_AI_PRs.json; figures match.
- **Sponsor and incentive:** 
> Published by LinearB, which sells software engineering intelligence and AI-productivity tooling. A finding that AI PRs stall in review supports demand for its workflow and metrics products. The survey respondents were recruited by LinearB.
- **Date and recency:** 
> Published December 2025. Telemetry window not stated; survey around November 2025. Covers early agentic tools (Devin, Copilot coding agent, Codex), so within the agentic period but early in it.
- **Domain:** Software engineering.
- **Agentic vs assistant:** 
> Both, kept as separate groups: Agentic AI PRs (agent opens the PR) and AI-Assisted PRs (developer uses AI, opens PR). Findings differ by group and must not be merged.
- **Unit of analysis:** 
> Pull request for size, pickup and review time (P75 across PRs in each group). Organisation for acceptance-versus-adoption comparison (Insight 04). Individual leader for survey quotes.
- **Measurement type:** 
> Telemetry (observed Git and PR data) for size, time and acceptance; self-report survey for qualitative explanations.
- **Time horizon:** 
> Cross-sectional snapshot; no before/after comparison. Acceptance is merge within 30 days of creation.

### Individual effect

- **Individual speed finding:** 
> Not measured directly. The report asserts 'AI helps developers write code faster' but gives no individual speed figure. Commit-level: AI-assisted commits are smaller (about 4.2 files and 273 lines vs 7.51 files and 498 lines unassisted), checked on p.18.
- **Work redistribution:** 
> Work moves to review. PR size at P75 (lines changed): Agentic 293, AI-Assisted 408, Unassisted 157. Medians: Agentic 89, AI-Assisted 96, Unassisted 26. Report headline: 'AI-Assisted PRs are 2.6x larger than Unassisted ones' (408/157 at P75). The report says reviewers 'are being asked to shoulder more complexity'.

### Team effect

- **Collaboration change:** 
> No measured interaction data. Survey leaders describe reviewers hesitating to open AI PRs and then reviewing quickly and at a high level. The report says AI PRs often lack 'a natural human owner whose goal is to get them approved and merged.'
- **Quality signal:** 
> Acceptance gap (84.4% vs 32.7%); survey reports of 'rubber stamping', distrust, 'slop', 'lower quality code sent for review'. No defect or incident data tied to AI PR groups in the sections read.

### Mechanism

- **Mechanism:** 
> Review bottleneck and ownership gap, partly SHOWN and partly SPECULATED. Shown (telemetry): AI PRs are larger and wait longer for pickup; agentic PRs merge far less often. Speculated by the report: hesitation 'possibly due to larger diffs ..., unfamiliar code patterns, or a sense that "ownership" of the work is less clear'; low acceptance 'likely stems from unclear ownership'; agents are given 'low-priority work' that commands less focus (a confounder the report concedes). Survey: missing context is the main barrier to merging.
- **Cost bearer:** 
> Reviewers (larger diffs, more complexity, 'The workload increases for the reviewer' survey quote). Agent PRs with no owner are 'ignored and left to rot', so the cost also falls on whoever owns the backlog.

### Leader levers

- **High performer contrast:** 
> Weak evidence only: one outlier organisation using Devin at very high adoption had acceptance near parity with manual PRs. The report concludes 'Process maturity, tooling, and reviewer confidence appear to matter far more than volume' (hedged with 'appear').
- **Leader actions:** 
> Implied rather than tested: give AI PRs a clear human owner; supply context so reviewers can trust intent; track pickup time and acceptance separately for AI PRs. The report does not show that any of these changes the numbers.

### Caveats

- **Limitations stated:** 
> Stated: P75 used because it 'is less sensitive to extreme values or outliers'; agentic flows are often 'deployed to create PRs for low-priority work, catching up on small backlog items' (a confounder); MTTR was dropped because definitions vary. Not stated but visible: no per-group counts, no detection method, no data window, vendor sample, correlation only, 30-day merge treats abandonment as rejection.
- **Counter evidence:** 
> AI-Assisted PRs are reviewed FASTER than unassisted once picked up (194 vs 252 min at P75). The report's own narrative says AI PRs are 'reviewed in significantly less time once picked up', but its agentic figure (382 min) is slower than unassisted (252 min), so that statement holds only for AI-assisted PRs. AI-assisted commits are smaller than unassisted commits.
- **Figure provenance:** 
> All statistics from the primary PDF text and its chart tables: cover p.1 (8.1M PRs, 4,800 teams); p.3 (P75 method); benchmark page headers (8,109,244 PRs, 4,813 teams, 163,820 contributors); p.17 table (sizes); p.19 table (pickup and review time); p.21 (84.4% / 32.7%). 2.5x AI-assisted pickup ratio is my calculation from the p.19 table, not a report figure.

### Essay use

- **Exact quotes:** 
- "For aggregation, we used the P75 (75th percentile) calculation." (p.3)
- "We define Agentic AI PRs as pull requests created by AI agents, such as Devin, Copilot Coding Agent, OpenAI Codex, and others." (p.16)
- "AI-Assisted PRs are 2.6x larger than Unassisted ones." (p.17, Insight 01)
- "At the p75 mark, Agentic AI PRs reach 293 lines of code compared to 157 lines for Unassisted PRs, which means reviewers suddenly have much more to process." (p.17)
- "Agentic AI PRs have a PR Pickup Time 5.3x longer than Unassisted ones." (p.19, Insight 02)
- "At the P75 mark, Agentic AI PRs sit idle for 1,055 minutes before a reviewer even opens them, compared to just 201 minutes for Unassisted PRs. AI-Assisted PRs fall between the two, with a P75 Pickup Time of 496 minutes" (p.20)
- "At the P75 mark, AI-assisted PRs are reviewed in just 194 minutes, faster than the 252-minute review time for Unassisted PRs. Agentic AI PRs are reviewed in 382 minutes, the slowest of the three." (p.20)
- "in AI-generated PRs, there is often no clear owner for the PR who will push to finalize the review and get the PR accepted." (p.20)
- "With manual PRs merging at 84.4% and AI PRs merging at just 32.7%, teams are clearly treating AI-generated code differently." (p.21)
- "in many cases, agentic AI flows are deployed to create PRs for low-priority work, catching up on small backlog items, etc. - work that commands less team focus to begin with." (p.21)
- "A larger amount of code slips into production without proper review (rubber stamping)." (p.20, survey quote)
- **Usable claim:** 
> In LinearB's data on 8.1 million pull requests, at the 75th percentile, PRs opened by coding agents waited 5.3 times longer for a reviewer to pick them up than unassisted PRs (1,055 minutes against 201). AI-assisted PRs waited about 2.5 times longer (496 minutes). At the same percentile, AI-assisted PRs were 408 lines and agentic PRs 293, against 157 unassisted. LinearB notes that agents are often given low-priority work.
- **Do not use:** 
> Do not say 'AI PRs wait 5x longer' without 'agentic': AI-assisted is about 2.5x. Do not call 157/408/293 averages or medians; they are P75. Do not pair '2.6x larger' with '5.3x wait' as if one group. Do not say AI PRs are reviewed faster once picked up: true for AI-assisted (194 vs 252), false for agentic (382). Do not present 32.7% as covering all AI PRs. Do not cite as causal.
- **Overlap with existing essays:** 
> Already used in 'Who Owns the Review Queue?' (same P75 sizes, 5.3x pickup, low-priority caveat, ownership quote) and listed as a reference in 'Checking Isn't Catching'. Any new essay should reference it briefly or use a different angle (AI-assisted vs agentic contrast) rather than repeat the same figures.

### Fields with unverified values (those values omitted above)

- sample_and_method: per-group PR counts, detection method, data window and survey n not stated
- team_or_org_finding: whether the 32.7% acceptance figure covers agentic PRs only
- verification_status: 32.7% group scope

## Raida and Hou Early Adoption of Agentic Coding Tools arXiv 2607.14037

### Source

- **Citation:** 
> Maliha Noushin Raida and Daqing Hou (Rochester Institute of Technology), 'Early Adoption of Agentic Coding Tools by GitHub Projects', arXiv:2607.14037 [cs.SE], v1 15 Jul 2026, v2 16 Jul 2026. Accepted for presentation at the KDD 2026 Workshop on Agentic Software Engineering (SE 3.0), 9 Aug 2026, Jeju. https://arxiv.org/abs/2607.14037
- **Source tier:** 
> Preprint (workshop paper, accepted for presentation; not a full peer-reviewed journal or main-track paper).
- **Access status:** Fully read: v2 PDF downloaded from arXiv and text-extracted on 15 Dec 2026.
- **Sponsor and incentive:** 
> University authors (RIT). No funding or commercial interest stated in the text read. Uses the public AIDev-pop dataset (Li, Zhang and Hassan).
- **Sample and method:** 
> Mining study of the public AIDev-pop dataset (agentic PRs in GitHub repositories with 100+ stars). Filtered to 25,264 merged or closed agentic PRs from 2,361 repositories (291,866 commits), created May to July 2025, by three agents: GitHub Copilot, OpenAI Codex and Claude Code. Humans identified from commits, reviews, review comments and timeline (merge/close) actors, with bots removed by keyword. Projects stratified by contributor count from the GitHub API: small 1-5 (343), medium 6-15 (456), large 16+ (1,562). Each PR classified into five mutually exclusive participation patterns by number and identity of human reviewers and committers; two rare multi-reviewer patterns were excluded. Descriptive statistics plus Kruskal-Wallis, Dunn and Cliff's delta tests.
- **Date and recency:** 
> Data May to July 2025; published July 2026. Covers early agentic tools, so it reflects the start of the agentic period.
- **Domain:** Software engineering (open source only).
- **Agentic vs assistant:** Autonomous coding agents only (agent-opened PRs from Copilot coding agent, Codex, Claude Code).
- **Unit of analysis:** 
> Pull request for collaboration patterns (78.9% / 11.3%); project for adoption and productivity (participation ratio, agentic PRs per repository, agentic PRs per participant).
- **Measurement type:** Telemetry (repository mining of observed GitHub records).
- **Time horizon:** Three-month window early in adoption (May to July 2025). No before/after or longitudinal comparison.

### Individual effect

- **Individual speed finding:** 
> Not measured. 'Productivity' is agentic PRs per human participant over three months; only 25 of 2,361 projects (1%) exceeded an industry reference of 36 PRs per developer per quarter. The authors say this measure 'does not account for differences in PR size, complexity, quality, or review effort.'
- **Work redistribution:** 
> Review and integration of agent output falls on one developer in most PRs. 1 Reviewer + 1 Committer (Same Person): 19,488 PRs (78.9%). 1 Reviewer, No Committer: 2,476 (9.8%). Single-human total 88.7%. The authors: 'current agentic PR workflows place substantial responsibility on individual developers.'

### Team effect

- **Team or org finding:** 
> PRs with two or more human participants: 11.3% of agentic PRs. Larger projects show 'somewhat more distributed review practices', but single-human oversight dominates in every size band. Adoption is concentrated: median repository produced one to two agentic PRs in three months; mean 50.2 per small project vs 5.6 medium and 6.7 large; 42.27% of projects had fewer than 5% of contributors involved in agentic PRs. Participation ratio differs strongly by project size (Kruskal-Wallis H = 1211.79, p < 0.001, eta-squared 0.6157).
- **Collaboration change:** 
> Cross-sectional pattern only, no comparison with human PRs or with before adoption: most agentic PRs involve one human who both reviews and commits; team-based oversight (different reviewer and committer, or several humans) is uncommon. The paper does not measure whether this is less collaboration than on human-authored PRs.
- **Quality signal:** None measured. The paper does not report defects, reverts or review quality.

### Mechanism

- **Mechanism:** 
> Relevant to 'the team step disappears': SHOWN that review of agent PRs is mostly a one-person loop in open source (78.9% same person reviews and commits; 11.3% multi-human). NOT SHOWN that this causes team slowdown, lower quality or lost shared understanding; the paper is descriptive. The authors interpret it as reliance on individual oversight and say projects 'may need to adapt review practices, accountability structures, and collaboration processes'. Note: the same-person pattern likely includes the developer who launched the agent reviewing their own agent's PR, which removes a second pair of eyes [uncertain: inference, not stated by the authors].
- **Cost bearer:** 
> Individual developers who oversee agents: 'current agentic PR workflows place substantial responsibility on individual developers.' Maintainers in general per the authors' call for review capacity.

### Leader levers

- **High performer contrast:** 
> Not addressed. The authors say high agentic PR productivity 'may depend on project-specific factors such as development practices, contributor engagement, or workflow design' and leave this to future work.
- **Leader actions:** 
> Only general: the findings 'highlight the importance of human review capacity and project governance'; projects 'may need to adapt review practices, accountability structures, and collaboration processes to support sustainable human-agent software development.' No tested action.

### Caveats

- **Limitations stated:** 
> "our findings may not generalize to less popular projects, private projects, commercial software development environments, or projects that use agentic coding tools differently." Three agents and three months only. Keyword bot filtering may misclassify accounts. Contributor count is 'an approximate measure of project size rather than a direct measure of organizational structure.' Productivity measure ignores PR size, complexity, quality and review effort. Findings are 'an empirical snapshot ... during an early stage of agentic coding tool adoption.'
- **Counter evidence:** 
> Does not show any slowdown; it measures neither speed nor team outcome. Larger projects do show more multi-human review. Single-human review may be normal in small open-source projects for human PRs too (many have one active maintainer), and there is no human-PR baseline, so the 78.9% cannot be read as a change caused by agents.
- **Verification status:** 
> CHECKED in the opened v2 PDF: 25,264 PRs, 2,361 repositories, May-July 2025, Copilot/Codex/Claude Code; 78.9% (19,488) one person reviews and commits; 9.8% (2,476) one reviewer, no human commit; 88.7% single-human; 11.3% two or more humans; KDD 2026 SE 3.0 workshop acceptance; limitations quotes. Internal inconsistency noted: the Discussion says 'More than two-thirds of agentic PRs involve a single developer who both reviews and modifies', and the abstract says 'reviews and/or modifies', while Results give 78.9% for 'both reviews and commits'. Use the Results figure.
- **Figure provenance:** 
> All figures from the primary PDF: Table 1 (dataset), Section 3.3 (project size counts), Section 4.1 (participation ratios, PR counts, test statistics), Section 4.2 (25 of 2,361 above 36 PRs), Section 4.3 and RQ3 summary (78.9%, 9.8%, 88.7%, 11.3%).

### Essay use

- **Exact quotes:** 
- "we analyze 25,264 agentic PRs from 2,361 popular GitHub repositories" (Abstract)
- "The most common collaboration pattern is 1 Reviewer + 1 Committer (Same Person), accounting for 19,488 PRs (78.9%). In this workflow, a single developer both reviews and modifies the agent-generated contribution." (Section 4.3)
- "Together, these two single-human workflows account for 88.7% of all agentic PRs, indicating that human-agent collaboration is overwhelmingly centered on individual oversight rather than team-based coordination." (Section 4.3)
- "PRs involving two or more human participants account for only 11.3% of all agentic PRs." (Section 4.3)
- "These findings suggest that current agentic PR workflows place substantial responsibility on individual developers." (Section 4.3)
- "Although larger projects show greater evidence of distributed collaboration, team-based oversight remains relatively uncommon in the current generation of agentic software engineering practices." (Section 4.3)
- "projects may need to adapt review practices, accountability structures, and collaboration processes to support sustainable human-agent software development." (Section 5, Discussion)
- "our findings may not generalize to less popular projects, private projects, commercial software development environments, or projects that use agentic coding tools differently." (Section 6, Threats to Validity)
- "the findings from this study should be interpreted as an empirical snapshot of current human-agent collaboration practices in popular open-source projects during an early stage of agentic coding tool adoption." (Section 6)
- **Usable claim:** 
> In a study of 25,264 agent-made pull requests across 2,361 popular open-source GitHub projects (May to July 2025), 78.9% had one person both review and commit, and only 11.3% involved two or more humans. The authors read this as oversight concentrated in individual developers rather than teams. It is open source only and has no comparison with human-written PRs.
- **Do not use:** 
> Do not generalise to companies or private repositories (authors say so). Do not claim agents caused a drop in team review: there is no baseline. Do not cite the 36-PR 'productivity' line as a productivity finding; it is a volume proxy against an industry blog benchmark. Do not use the Discussion's 'more than two-thirds' wording in place of 78.9%.
- **Overlap with existing essays:** 
> Not used in any site essay (no match for Raida, Hou or 2607.14037 in src/content). Fits the 'team step disappears' point and connects to the ownership theme in Who Owns the Review Queue? without repeating its sources.

### Fields with unverified values (those values omitted above)

- mechanism: that the same-person pattern often means the agent's launcher reviews their own agent's PR is an inference

## CodeRabbit State of AI vs Human Code Generation

### Source

- **Citation:** 
> David Loker (Director of AI, CodeRabbit), 'Our new report: AI code creates 1.7x more problems', CodeRabbit blog, 17 December 2025 (datePublished 2025-12-17 in page metadata), https://www.coderabbit.ai/blog/state-of-ai-vs-human-code-generation-report . Underlying report: CodeRabbit, 'State of AI vs Human Code Generation Report' (whitepaper, gated), https://www.coderabbit.ai/whitepapers/state-of-AI-vs-human-code-generation-report . Press release on BusinessWire, 17 December 2025.
- **Source tier:** Vendor or company research. Blog post plus a gated whitepaper; not peer reviewed.
- **Access status:** 
> Blog post fully read (raw HTML downloaded and converted to text, 15 December 2026). Whitepaper landing page read; the whitepaper itself sits behind a contact form and was NOT opened, so the 'full methodology ... at the end of the report' was not seen. BusinessWire press release returned HTTP 403; its methodology line (Poisson rate ratios, 95% confidence intervals) was seen only as a search snippet. The Register's coverage (17 December 2025) was read for the critical/major split and testability figures.
- **Domain:** Software engineering (open-source GitHub pull requests).
- **Unit of analysis:** 
> Pull request. All findings (1.7x issues, critical/major ratios, category ratios) are per-PR rates in two PR groups. No individual, team or firm outcome.
- **Measurement type:** 
> Observational comparison of code review findings on existing PRs (static review classification), not a randomised trial, not telemetry of delivery outcomes.
- **Time horizon:** Point in time at PR review. No measure of what happened after merge (incidents, reverts, rework).

### Individual effect

- **Individual speed finding:** 
> None measured. The post asserts that AI 'accelerates output' and that 'AI coding tools dramatically increase output' (Loker, quoted in The Register), but the study measures no speed or throughput. Its opening cites a separate 'recent report' that PRs per author rose 20% year-over-year while incidents per PR rose 23.5% (linked to a Cortex 2026 benchmark PDF, not opened).
- **Work redistribution:** 
> Implied, not measured: more issues per PR means more for reviewers to find. The post says 'high-issue outliers were much more common in AI PRs, creating heavy review workloads' and that naming inconsistencies were 'increasing cognitive load for reviewers'. No review time is reported.

### Team effect

- **Team or org finding:** 
> No team or organisation outcome is measured. The study compares two groups of PRs. The closest the post comes is the claim that 'Code review pipelines weren't created to handle the higher volume of code teams are currently shipping with the help of AI' and that 'Reviewer fatigue has been found to lead to more issues and missed bugs', neither backed by data in this study. The cited Cortex figure (PRs per author +20%, incidents per PR +23.5%) is a different source and was not checked.
- **Collaboration change:** Not measured.
- **Quality signal:** 
> This is the source's whole content. AI-co-authored PRs: 10.83 issues per PR against 6.45 for human-only PRs (~1.7x). Critical and major findings '~1.4-1.7x' in the blog; The Register reports 1.4x more critical and 1.7x more major issues. Logic and correctness issues 75% more common. Readability issues 'more than 3x' (largest difference). Error handling and exception-path gaps 'nearly 2x'. Security issues 'up to 2.74x'. Excessive I/O '~8x' but 'small in number'. Concurrency and dependency correctness '~2x'. Formatting 2.66x. Naming inconsistencies 'nearly 2x'. In the other direction (The Register only): spelling errors 1.76x more common in human PRs, testability issues 1.32x more common in human PRs. 'No issue category was uniquely AI.'

### Mechanism

- **Mechanism:** 
> Speculated, not shown. The post's account is that AI code carries more issues per PR, so each PR costs reviewers more: 'high-issue outliers ... creating heavy review workloads'. Its reasons for the issues are offered as analysis, not tested: AI 'lacks local business logic', produces 'surface-level correctness', 'doesn't adhere perfectly to repo idioms', degrades security patterns 'without explicit prompts', and 'favors clarity over efficiency'. For the essay this is a candidate mechanism (review bottleneck and rework) for longer review, not a measured one: review time, lead time and merge delay were not measured.
- **Cost bearer:** 
> Reviewers, per the post's framing (review workload, cognitive load for reviewers, reviewer fatigue). Downstream, the post links logic and error-handling gaps to 'downstream incidents' and 'real-world outages', which would land on on-call staff and maintainers; this link is asserted, not measured.

### Leader levers

- **High performer contrast:** None. The study has no comparison of teams.
- **Leader actions:** 
> The post recommends, without testing: give AI context (repo-specific instructions, configuration schemas); policy-as-code (CI formatters, linters, style guides); correctness rails (require tests for non-trivial control flow, mandate nullability/type assertions, standardise exception handling); stronger security defaults (centralised credential handling, SAST); prompt for efficient patterns; 'AI-aware PR checklists'; and AI code review tooling, which it sells.

### Caveats

- **Limitations stated:** 
> Blog, 'Limitations of our study': 'Since it was impossible to directly confirm authorship of each PR of a large enough OSS dataset, we checked for signals that a PR was co-authored by AI and assumed that those that didn't have it were human authored, for the purposes of the study.' And: 'we cannot guarantee all the PRs we labelled as human authored were actually authored only by humans. Our full methodology is shared at the end of the report.' No other limitation is stated in the blog. Unstated but material: vendor's own taxonomy (and likely tool) scored the PRs; unequal groups (320 vs 150); no control for PR size, repository, language or contributor; no window; no post-merge outcome.
- **Figure provenance:** 
> 1.7x, 10.83, 6.45, 470/320/150, 75%, >3x, ~2x, 2.74x, ~8x, 2.66x: primary text (CodeRabbit blog). '1.4-1.7x more critical and major': primary text as a range covering both severities. '1.4x more critical issues' as a standalone figure (as in the task brief): The Register's coverage, which splits it as 1.4x critical and 1.7x major. 1.76x spelling and 1.32x testability: The Register only. Poisson rate ratios with 95% CIs: press release via search snippet. Whitepaper landing page wording '1.7x more defects across every major category' overstates the blog, which says ~1.7x overall with category ratios ranging from 75% more to ~8x; that phrasing should not be reused. 20% PRs per author / 23.5% incidents per PR: Cortex report as cited in the blog.

### Essay use

- **Exact quotes:** 
- quote: We analyzed 470 open-source GitHub pull requests, including 320 AI-co-authored PRs and 150 human-only PRs, using CodeRabbit's structured issue taxonomy. Every finding was normalized to issues per 100 PRs and we used statistical rate ratios to compare how often different types of problems appeared in each group. | location: CodeRabbit blog, section 'Our State of AI vs Human Code Generation Report'
- quote: Since it was impossible to directly confirm authorship of each PR of a large enough OSS dataset, we checked for signals that a PR was co-authored by AI and assumed that those that didn't have it were human authored, for the purposes of the study. | location: CodeRabbit blog, 'Limitations of our study'
- quote: However, we cannot guarantee all the PRs we labelled as human authored were actually authored only by humans. | location: CodeRabbit blog, 'Limitations of our study'
- quote: Across 470 PRs, AI-authored changes produced 10.83 issues per PR, compared to 6.45 for human-only PRs. Even more striking: high-issue outliers were much more common in AI PRs, creating heavy review workloads. | location: CodeRabbit blog, finding 1
- quote: AI PRs show ~1.4–1.7× more critical and major findings. | location: CodeRabbit blog, finding 2
- quote: No issue category was uniquely AI but most categories saw significantly more errors in AI-authored PRs. | location: CodeRabbit blog, 'Top 10 findings from the report'
- quote: Code review pipelines weren't created to handle the higher volume of code teams are currently shipping with the help of AI. | location: CodeRabbit blog, recommendation 7
- quote: An AI code review tool could also help. Try CodeRabbit today. | location: CodeRabbit blog, 'The bottom line'
- quote: AI-authored PRs contain 1.4x more critical issues and 1.7x more major issues on average than human-written PRs, the report says. | location: The Register, 17 December 2025 (secondary)
- **Usable claim:** 
> CodeRabbit, which sells AI code review, examined 470 open-source pull requests in December 2025. The 320 it labelled AI-co-authored averaged 10.83 review issues each, against 6.45 for the 150 it treated as human-only, about 1.7 times as many, with roughly 1.4 to 1.7 times as many critical and major findings. Authorship was inferred from co-authorship signals, and the company says it cannot be sure the 'human' group had no AI help. The study counts issues found at review; it does not measure review time or what happened after merge.
- **Do not use:** 
> Do not call it independent, peer-reviewed or a measure of production bugs. Do not use the landing page's '1.7x more defects across every major category'. Do not present the ~8x I/O or 2.74x security figures as general facts (small counts, vendor taxonomy). Do not state Poisson/95% CI method, the 1.4x critical vs 1.7x major split, or the Cortex 20%/23.5% figures as checked. Do not claim it shows longer review times or team slowdown: neither was measured.
- **Overlap with existing essays:** 
> Not used in any site essay (grep of src/content/essays for 'CodeRabbit' finds only Who Owns the Review Queue?, which cites a different arXiv preprint about CodeRabbit review comments, not this report). Prior research file exists at research/trust-ai-agent-output/results/CodeRabbit_State_of_AI_vs_Human_Code_Generation.json but What It Takes to Trust Agent Output does not cite it.

### Fields with unverified values (those values omitted above)

- agentic_vs_assistant
- counter_evidence
- date_and_recency
- sample_and_method
- verification_status

## GitClear AI code quality research 2025

### Source

- **Citation:** 
> William Harding (Lead Researcher and CEO) / GitClear (Alloy.dev Research), 'AI Copilot Code Quality: 2025 Data Suggests 4x Growth in Code Clones' (report subtitle on the page: '2025 Look Back at 12 Months of Data'), published early 2025 (January 2025 on the report cover per earlier research; press coverage from February 2025), https://www.gitclear.com/ai_assistant_code_quality_2025_research . Follow-up: GitClear, 'The Maintainability Gap: AI Code Quality in 2026', https://www.gitclear.com/the_ai_code_quality_maintainability_gap .
- **Source tier:** Vendor or company research. Gated PDF report plus public landing page; not peer reviewed.
- **Access status:** 
> Landing page with abstract and the 'Percent of Commits Containing a Cloned Code Block' chart opened and read in full on 15 December 2026 (chart image downloaded and viewed). Full PDF is behind a business-email form and was NOT opened. 2026 'Maintainability Gap' landing page (extended abstract) opened. DevClass coverage (20 February 2025) opened for the 8x and 39.9% figures. Everything in the PDF body is secondary only.
- **Sponsor and incentive:** 
> GitClear sells developer analytics and code review tooling and promotes 'AI Velo & Code Quality Research' and live AI code-quality graphs; the report is a lead-generation asset behind a contact form. It does not sell an AI coding assistant. A finding that AI-era code is degrading supports demand for its measurement products.
- **Date and recency:** 
> Published early 2025; data January 2020 to December 2024. Predates the 2025-2026 agentic tools; it covers the autocomplete and chat-assistant era. The 2026 follow-up extends to 623 million changes from 2023 to mid-2026.
- **Domain:** Software engineering.
- **Agentic vs assistant:** 
> Assistant era (Copilot-style autocomplete and chat), inferred from the 2020-2024 window. No tool-level attribution on the page opened.
- **Unit of analysis:** 
> Codebase / changed lines and commits, aggregated across repositories by year. Not individual developers or teams. (The 2026 page refers to a separate January 2026 GitClear study at developer level.)
- **Measurement type:** Telemetry: static classification of git change history, observational year-on-year trend.
- **Time horizon:** 
> Five calendar years (2020-2024), comparing pre-AI years with the first two 'AI Influenced' years. Churn measured as code revised within two weeks.

### Individual effect

- **Work redistribution:** 
> Not measured directly. The data shows a shift in the kind of change: less moving (refactoring) and more copy/paste and new lines, plus more short-term churn. That implies future maintenance work rather than measured time.

### Team effect

- **Team or org finding:** 
> Codebase-level, not team throughput. Landing page abstract: moved lines 'associated with refactoring' fell 'from 25% of changed lines in 2021, to less than 10% in 2024', while copy/pasted (cloned) lines 'rose from 8.3% to 12.3%'. Page strapline: '"copy/paste" exceeds "moved" code for first time in history.' Chart (read from image, approximate): percent of commits containing a cloned code block about 0.7% (2020), 0.5% (2021), 0.45% (2022), 1.8% (2023), 6.7% (2024), i.e. roughly 3.7x from 2023 to 2024, which matches the '4x' headline. DevClass adds a 39.9% fall in moved lines. 2026 follow-up (623M changes, 2023 to mid-2026): moved code 21% (2022) to 13% (2023) to 3.8% (2026 YTD); copy/paste 9.4% (2022) to 15.7% (H1 2026); block duplication per million changed lines 40.3 (2023) to 73.0 (2026 YTD), +81%; cross-file function calls -35%; two-week churn +15%. No delivery, lead-time or stability measure.

### Mechanism

- **Mechanism:** 
> Argued, not shown. GitClear frames codebase-level duplication as a maintainability cost: the 2025 abstract says sustained velocity needs a 'DRY (Don't Repeat Yourself), modular approach'; the 2026 page says 'when a developer changes one copy of a five-line block, they inherit the obligation to find and evaluate every sibling'. The fit to 'individuals faster, teams slower' is duplicated work and eroding reuse: code written faster by one person becomes a shared future maintenance bill. The causal link to AI is temporal correlation only (adoption years vs trend), not line-level attribution.
- **Cost bearer:** 
> Future maintainers of the codebase, per GitClear's framing ('the bill arrives when you can least afford it', 2026 page). Not measured.

### Leader levers

- **Leader actions:** 
> 2025 page poses questions ('What do Technical Leaders need to be on the lookout for 2025?', 'How can you measure the impact of AI on your team's code quality?') without prescriptions on the public page. 2026 page lists five moves: '(1) budget for refactoring and legacy maintenance, (2) put a tripwire on duplicate blocks, (3) review for error-masking explicitly, (4) direct coaching where judgment is thinnest, (5) measure structure, not (just) volume.'

### Caveats

- **Limitations stated:** 
> None stated on the public landing page. The page does not separate correlation from causation, does not attribute duplicated blocks to AI line by line, and does not describe repository selection or how the mix changed year to year. GitClear's own figures disagree about the size of the clone rise: '4x' (2025 page), 'roughly 10x over two years' (2026 page describing the 2025 report). The 2026 page says 'eight quality signals' in one place and 'seven' in another.
- **Counter evidence:** 
> The data is a population trend, so changes in which repositories and customers are in the sample, or industry events over 2022-2024 (a third-party reviewer cited in earlier site research named tech layoffs), could drive part of it. Copy/paste as a share rose about 1.5x (8.3% to 12.3%), much less dramatic than the 4x or 8x headlines on cloned blocks. Some duplication is deliberate. Nothing here measures team throughput or speed, so it supports a quality cost, not slower teams.
- **Figure provenance:** 
> 211M lines, 25%->10%, 8.3%->12.3%, 'copy/paste exceeds moved': GitClear 2025 landing page (primary abstract). 4x: GitClear page title and strapline; consistent with its own chart (about 1.8% to 6.7% of commits containing a cloned block, 2023 to 2024). 8x: DevClass ('the number of code blocks with 5 or more duplicated lines increased by 8 times during 2024') and secondary posts that repeat it; not on GitClear's public pages, and it conflicts with GitClear's own 4x headline for the same year. Verdict on 8x: drop. 10x: GitClear's 2026 landing page restating the 2025 report over two years (2022 to 2024). 39.9%: DevClass only. 30% review participation: earlier site research, source not traced.

### Essay use

- **Exact quotes:** 
- quote: 211 million changed lines of code, authored between January 2020 and December 2024, are assessed on quantifiable "code quality" metrics. The research finds that the percentage of changed code lines (associated with refactoring) sunk from 25% of changed lines in 2021, to less than 10% in 2024, while lines classified as "copy/pasted" (cloned) rose from 8.3% to 12.3% in the same period. | location: GitClear 2025 report landing page, Abstract
- quote: Emerging trends: 4x more code cloning, "copy/paste" exceeds "moved" code for first time in history. | location: GitClear 2025 report landing page, strapline
- quote: We observe a spike in the prevalence of duplicate code blocks, along with increases in short-term churn code, and the continued decline of moved lines (code reuse). | location: GitClear 2025 report landing page, introduction
- quote: To retain high project velocity over years, research suggests that a DRY (Don't Repeat Yourself), modular approach to building is essential | location: GitClear 2025 report landing page, Abstract
- quote: documented that 2024 was the first year on record where within-commit copy/paste exceeded "moved" (refactored) code, and that commits containing a duplicated block rose roughly 10x over two years. | location: GitClear 'The Maintainability Gap' 2026 landing page, describing the 2025 report
- quote: when a developer changes one copy of a five-line block, they inherit the obligation to find and evaluate every sibling | location: GitClear 'The Maintainability Gap' 2026 landing page
- quote: The researchers found that the number of code blocks with 5 or more duplicated lines increased by 8 times during 2024. | location: DevClass, 20 February 2025 (secondary; source of the disputed 8x)
- **Usable claim:** 
> GitClear, which sells code analytics, classified 211 million changed lines from 2020 to 2024. Moved code, its proxy for refactoring, fell from 25% of changed lines in 2021 to under 10% in 2024, while copy/pasted lines rose from 8.3% to 12.3%, and in 2024 copy/paste overtook moved code for the first time in its data. It reports roughly four times as many commits containing a cloned block in 2024 as in 2023. These are trends over the years AI assistants spread, not lines traced to AI.
- **Do not use:** 
> Drop the '8x' duplication figure: it appears in DevClass and repeats, not on GitClear's public pages, and conflicts with GitClear's own 4x for 2024. Do not use the ~30% review-participation fall without a primary. Do not mix 4x, 8x and 10x; if used, say '4x' with the metric (share of commits with a cloned block, 2023 to 2024). Do not present it as causal or as a team-throughput finding.
- **Overlap with existing essays:** 
> Already used in 'The Verification Gap' essay (src/content/essays/leadership/verification-gap-ai-code.md): 211M lines, refactored share falling, copy/paste overtaking moved, and the unverified ~30% review-participation figure. 'AI-assisted software engineering' (ai-assisted-software-engineering.md) cites the 2026 GitClear/GitKraken work via LeadDev (+81% duplication). Not used in Who Owns the Review Queue?, Would Anyone Notice If We Stopped?, Overseeing Agents Is the Tiring Part or The First Rung.

### Fields with unverified values (those values omitted above)

- collaboration_change
- high_performer_contrast
- individual_speed_finding
- quality_signal
- sample_and_method
- verification_status

## METR 2025 randomised trial and 2026 redesign

### Source

- **Citation:** 
> (1) Joel Becker, Nate Rush, Elizabeth Barnes, David Rein (METR), 'Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity', arXiv:2507.09089, v1 12 July 2025, v2 25 July 2025, https://arxiv.org/abs/2507.09089 ; companion METR blog post, 10 July 2025, https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ . (2) Joel Becker, Nate Rush, Tom Cunningham, David Rein, Khalid Mahamud, 'We are Changing our Developer Productivity Experiment Design', METR blog, 24 February 2026, https://metr.org/blog/2026-02-24-uplift-update/ ; data and code at https://github.com/METR/Measuring-Late-2025-AI-on-OSS-Devs .
- **Source tier:** 
> Randomised trial. (1) is a preprint (arXiv, no journal reference seen); (2) is an interim blog update on the follow-up trial. Published by a research nonprofit, not a vendor.
- **Access status:** 
> Fully read. arXiv abstract re-opened 15 December 2026 and the February 2026 post re-opened and its key passages checked verbatim the same day. The paper's v2 full text, the 2025 blog post and the GitHub README/regression script were read in full in the earlier site research (research/ai-productivity-control-group/, 12 October 2026); figures and quotes from the paper body below come from that reading. Figure 1 of the paper was not readable as text.
- **Sponsor and incentive:** 
> METR, a donation-funded research nonprofit focused on AI R&D acceleration and catastrophic risk. It sells nothing related to the finding. The authors say they 'initially were broadly expecting to see positive speedup' (2025 blog). Developers were paid $150/hour in 2025 and $50/hour in the follow-up.
- **Sample and method:** 
> 2025: randomised controlled trial at task level, within developer. 16 experienced open-source developers (about 5 years and 1,500 commits on their own repository, recruited from METR's networks and outreach to large GitHub repos) completed 246 real issues in mature projects (average 23,000 stars, 1.1M lines). Each issue was forecast, then randomly assigned to AI-allowed (any tool, mainly Cursor Pro with Claude 3.5/3.7 Sonnet) or AI-disallowed. Outcome: self-reported total implementation time including post-review work, checked against screen recordings; estimate from a log-linear regression controlling for the developer's forecast. Data February to June 2025. 2026 follow-up: same design, started August 2025, 57 developers (10 returning, 47 new from 'smaller, more greenfield, and less mature repositories'), median 10 years' experience, 143 repos, 800+ tasks, $50/hour, plus surveys and interviews (no n or wording given for the surveys).
- **Date and recency:** 
> 2025 trial: data February to June 2025, published July 2025, early-2025 tools (pre-agentic for most participants). Follow-up: data August 2025 to February 2026 with agentic tools 'such as Claude Code and Codex', published 24 February 2026. METR has marked the 2025 post as out of date. A later METR note (30 November 2026, 'Measuring AI Uplift on a Fixed Research Task', 14 developers, fixed RE-Bench task, 1.8x speed-up with 95% CI 0.98-3.7x, not significant) is a different pilot, not presented as the redesigned developer study.
- **Domain:** Software engineering (open-source maintainers working on their own repositories).
- **Agentic vs assistant:** 
> 2025: chat and agent modes in an AI editor (Cursor) with Claude 3.5/3.7 Sonnet; mostly assistant-era. 2026 follow-up: agentic tools, including developers running 'multiple AI agents concurrently'.
- **Unit of analysis:** 
> Individual developer and task. Every finding (19% slower, perception gap, -18% and -4%) is a per-task time effect for an individual. No team, review-queue or organisation outcome is measured.
- **Measurement type:** 
> Randomised trial (task-level randomisation), with self-reported time cross-checked by screen recordings in 2025; surveys and interviews for the 2026 selection claims.
- **Time horizon:** 
> Per task (2025 tasks averaged about 2 hours). Participants had varying AI experience; METR says it 'can't rule out learning effects beyond 50 hours of Cursor usage'. No long-run follow-up of the same work.

### Individual effect

- **Individual speed finding:** 
> Measured, 2025: 'allowing AI actually increases completion time by 19%' (interval +2% to +39%, as stated in the 2026 post). Self-reported, same people: forecast 24% faster before, estimated 20% faster after. Experts forecast 39% (economics) and 38% (ML) shorter. 2026 follow-up, measured: returning developers -18% time with AI (interval -38% to +9%), new developers -4% (interval -15% to +9%); negative means less time with AI, and both intervals include zero. METR: 'our data is only very weak evidence for the size of this increase' and the estimate is likely 'a lower-bound' because of selection. Self-reports in 2026 are 'very high' but METR repeats they 'can be quite unreliable'. So: no measured individual speed-up in 2025, a possible but non-significant one by early 2026, and a consistent gap between felt and measured speed.
- **Work redistribution:** 
> 2025 screen recordings (paper appendix, earlier reading): developers accepted fewer than 44% of AI generations; about 9% of AI-allowed time went on reviewing and cleaning AI output and about 4% on waiting for generations; AI-allowed time shifted away from active coding and reading towards prompting, waiting and reviewing. 2026: developers 'would often work an unrelated task while waiting for the agent to complete its work', and some produced different amounts of documentation or tests by condition.

### Team effect

- **Team or org finding:** 
> None. The trials do not measure team throughput, review delay, lead time or coordination. Post-review time is folded into each task's time, but reviewer effort and review latency are not reported separately. For the essay, METR speaks only to the individual half of the claim.
- **Collaboration change:** Not measured.
- **Quality signal:** 
> Not a primary outcome. 2025: tasks had to meet the repositories' high review standards, which the authors list among factors that may slow AI use; AI-allowed issues had 47% more lines of code per forecasted hour (scope creep rated 'unclear'). 2026: 'Some developers told us the quality of the final work, for a given task, was different between AI-allowed and AI-disallowed conditions, e.g. differences in subjective code quality, or the amount of documentation or tests they chose to create.'

### Mechanism

- **Mechanism:** 
> For individual slowdown (2025), the authors find evidence that 5 of 21 candidate factors contribute (abstract page says 20), including over-optimism about AI usefulness, high familiarity with the repository, large and complex repositories, low AI reliability (time spent reviewing and correcting output) and implicit repository context the AI lacks; they call this 'speculative, suggestive evidence'. For the perception gap, no mechanism is shown. Nothing in METR shows why individual gains fail to reach a team; any team-level mechanism would be speculation beyond the source.
- **Cost bearer:** 
> In 2025, the developer: time spent prompting, waiting for, reviewing and cleaning AI output. Reviewers' cost is not separated. In 2026 the cost of the design problem falls on the evidence base: selection means the most enthusiastic developers and tasks are missing.

### Leader levers

- **High performer contrast:** 
> Weak and within-individual only. In 2025, the one developer with more than 50 hours of Cursor experience showed a speed-up, but v2 adds a second such developer who was slowed, so the authors draw no conclusion. No team contrast.
- **Leader actions:** 
> No leadership advice. The paper says the result 'underscores the importance of conducting field experiments with robust outcome measures, compared to relying solely on expert forecasts or developer surveys'. The 2026 post lists future designs it is considering (shorter, more intensive experiments, possibly at higher pay; observational data; questionnaires with time-use studies; fixed-task experiments; evaluations; developer-level randomisation) without choosing one.

### Caveats

- **Limitations stated:** 
> 2025: 'We caution readers against overgeneralizing on the basis of our results. The slowdown we observe does not imply that current AI tools do not often improve developer's productivity'; factors behind the slowdown are 'specific to the setting we study'; 'not powered for statistically significant multiple comparisons when subsetting our data'; possible selection of developers who rely less on AI; self-reported time; learning effects beyond 50 hours cannot be ruled out. 2026: data is 'an unreliable signal'; 'a significant increase in developers choosing not to participate in the study because they do not wish to work without AI'; '30% to 50% of developers told us that they were choosing not to submit some tasks because they did not want to do them without AI'; pay cut from $150 to $50/hour 'also likely contributed'; time measurement unreliable 'for the fraction of developers who use multiple AI agents concurrently'; selection affects 'a minority share of developers and of tasks, which limits the degree of bias'.
- **Counter evidence:** 
> The 2026 follow-up points towards a speed-up (-18% and -4% time with AI), and METR believes developers are 'likely' more sped up in early 2026, so the 2025 slowdown should not be presented as current. The 2025 slowdown interval (+2% to +39%) only just excludes zero. The 2025 setting (expert maintainers, huge mature repos they know well) is one the authors say favours slowdown. None of this addresses teams, so METR neither supports nor undercuts 'teams slower'.
- **Figure provenance:** 
> 19%, 24%, 20%, 39%, 38%, 16, 246: primary text (paper abstract). +2% to +39%: primary text of the February 2026 post (the 2025 paper shows it only in Figure 1). The same post opens with 'a 20% slowdown' for the same 2025 result; 19% is the paper's figure. -18%, -4% and their intervals, 57/10/47, 143 repos, 800+ tasks, 30% to 50%: primary text of the February 2026 post; point estimates reproducible from METR's public data (earlier reading). 9% reviewing and 4% waiting, 44% acceptance: paper appendix, primary, earlier reading. 1.8x fixed-task result: METR note via summarising fetch.

### Essay use

- **Exact quotes:** 
- quote: Before starting tasks, developers forecast that allowing AI will reduce completion time by 24%. After completing the study, developers estimate that allowing AI reduced completion time by 20%. Surprisingly, we find that allowing AI actually increases completion time by 19%--AI tooling slowed developers down. | location: arXiv 2507.09089, Abstract
- quote: 16 developers with moderate AI experience complete 246 tasks in mature projects on which they have an average of 5 years of prior experience. | location: arXiv 2507.09089, Abstract
- quote: We caution readers against overgeneralizing on the basis of our results. The slowdown we observe does not imply that current AI tools do not often improve developer's productivity | location: Paper, Section 4.1 Key Caveats (earlier full reading)
- quote: Our raw results show some evidence for speedup. Our early 2025 study found the use of AI causes tasks to take 19% longer, with a confidence interval between +2% and +39%. For the subset of the original developers who participated in the later study, we now estimate a speedup of -18% with a confidence interval between -38% and +9%. Among newly-recruited developers the estimated speedup is -4%, with a confidence interval between -15% and +9%. | location: METR, 24 February 2026, introduction
- quote: Based on conversations with study participants, we believe it is likely that developers are more sped up from AI tools now — in early 2026 — compared to our estimates from early 2025. However, because of the selection effects in our experiment, our data is only very weak evidence for the size of this increase. | location: METR, 24 February 2026, introduction
- quote: When surveyed, 30% to 50% of developers told us that they were choosing not to submit some tasks because they did not want to do them without AI. This implies we are systematically missing tasks which have high expected uplift from AI. | location: METR, 24 February 2026, section on wider adoption
- quote: The selection effects seem to affect a minority share of developers and of tasks, which limits the degree of bias. | location: METR, 24 February 2026, section on wider adoption
- quote: Some developers reported it was challenging to report time-spent in completing tasks when they used agentic tools, because they would often work an unrelated task while waiting for the agent to complete its work. | location: METR, 24 February 2026, other problems
- **Usable claim:** 
> In METR's 2025 randomised trial, 16 experienced open-source developers took 19% longer on tasks where AI was allowed, while believing it had made them about 20% faster. METR's follow-up with newer tools, reported in February 2026, leaned the other way (18% less time for returning developers, 4% for new ones), but both intervals include no effect and METR calls the data very weak evidence because developers were holding back tasks they did not want to do without AI. The individual speed gain is real in people's perception and uncertain in measurement. These trials measure individuals on single tasks; they say nothing about teams.
- **Do not use:** 
> Do not present the 19% slowdown as a current or general finding. Do not read -18% as a slowdown or as a confirmed speed-up. Do not say developers 'refused to take part' at a 30-50% rate (the figure is participants withholding some tasks), and do not say the most convinced developers were 'disproportionately' those who opted out beyond METR's wording. Do not use METR as evidence of team slowdown. Do not cite the November 2026 fixed-task note as the redesigned study.
- **Overlap with existing essays:** 
> Heavily used. Would Anyone Notice If We Stopped? cites both the 2025 trial and the February 2026 update (including the 30-50% withholding and the perception gap). What It Takes to Trust Agent Output uses the 2025 perception gap. The Verification Gap and Checking Isn't Catching cite both; the Verification Gap's wording that developers most convinced of AI 'were the ones most likely to avoid having that belief tested' is stronger than METR's text. Not used in Who Owns the Review Queue?, Overseeing Agents Is the Tiring Part or The First Rung. A new essay should use it briefly and for the individual half only.

### Fields with unverified values (those values omitted above)

- verification_status

## Paradis et al. Google RCT arXiv 2410.12944

### Source

- **Access status:** 
> Fully read: arXiv v3 PDF text, all sections (abstract, method, results, limitations, discussion, conclusion). ICSE proceedings version not opened.
- **Sponsor and incentive:** 
> Google. All nine authors are Google staff and the tools tested (AI Code Completion, Smart Paste, Natural Language to Code in the Cider V IDE) are Google's own internal tools. The authors say: 'We cannot, however, fully eliminate the risk associated with us evaluating our own team's developer tools.' Google sells AI coding products externally, though these specific internal tools are not sold.
- **Sample and method:** 
> 96 full-time Google software engineers, recruited by email in June and July 2024 by a team independent of the researchers. Eligibility: at least one year at Google, proficient in C++, submitting code to the Piper monorepo, Cider V as main IDE, some experience with the task domain. All were trained on the AI tools, then randomly assigned 48/48 to AI on or AI off. One standardised task: patch an existing changelist (10 files, 474 lines) and implement a logging service in C++, updating build, data structure and test files until all tests pass. Pre-tested to take 30 minutes to 2.5 hours. Outcome: IDE-logged time on task. Analysis: t-test on log time, then linear regressions with developer-level and task-level covariates, and interaction models. 93 of 96 (96.9%) completed.
- **Date and recency:** 
> Data collected June to July 2024 ('summer of 2024'). arXiv v1 October 2024, v3 11 November 2024. Predates agentic coding tools: the features are inline completion, smart paste and a natural-language-to-code prompt window.
- **Domain:** Software engineering (enterprise, Google).
- **Agentic vs assistant:** 
> Assistant only: autocomplete (AI Code Completion), context-aware paste (Smart Paste) and a prompt-driven code edit feature (Natural Language to Code). No autonomous agents.
- **Unit of analysis:** 
> Individual developer for every finding (time on task, interaction effects). No team, firm or codebase-level outcomes.
- **Measurement type:** 
> Randomised controlled trial, lab-style task inside the real enterprise environment, with telemetry (IDE-logged time) as the outcome plus self-report questionnaires for covariates.
- **Time horizon:** A single session of up to about three hours. No measurement after adoption over weeks or months.

### Individual effect

- **Individual speed finding:** 
> Measured, not self-reported. Raw means: AI group finished in 96 minutes (N = 47, SE 9.3) against 114 minutes (N = 46, SE 8.1) without AI; t-test on log time significant (t(83.6) = 2.11, p = .038). Adjusting for covariates, the best-fit regression (Model 2) gives about 21% faster (beta = -0.24, 95% CI [-0.51, 0.03], p = 0.086), which is not significant at the 5% level; Model 3 gives 26%. Developers coding five or more hours a day were 32% faster regardless of condition; each level of seniority about 15% faster. A large but non-significant interaction suggests people who code more hours daily gain more from AI.
- **Work redistribution:** Not measured. The study ends when tests pass; it does not track where saved time went.

### Team effect

- **Team or org finding:** 
> None measured. The authors say the three-hour cap on the task limits how far the findings generalise to the broader company or ecosystem levels (section V), and they 'invite further research that explores the impact of AI at the ecosystem level'.
- **Collaboration change:** Not measured. Single-person task with no colleague interaction.
- **Quality signal:** 
> Not measured. Completion criterion was all tests passing. Conclusion states 'questions about the impact of AI on code quality were not explored' and cites outside literature suggesting AI may lower code quality at ecosystem level and increase churn.

### Mechanism

- **Mechanism:** 
> The paper does not discuss why individual gains might not reach teams. Its only mechanism is speculative and individual: current tools 'require that developers spend a lot of time verifying and editing code generated by AI, which may confer an advantage to developers who spend more time working with code'. Speculated, not shown.
- **Cost bearer:** Not addressed. Review, downstream maintenance and colleagues are outside the study's scope.

### Leader levers

- **High performer contrast:** 
> Not about teams. At the individual level, developers coding five or more hours a day and more senior developers tended to gain more from AI, but the interaction effects were not statistically significant.
- **Leader actions:** 
> The authors say the findings 'support continued use of and investment in AI-enhanced feature[s]' and raise questions about upskilling, guarding against deskilling, and bringing resistant staff along. They recommend further research at ecosystem level and on code quality. No team-management actions.

### Caveats

- **Limitations stated:** 
> 'our confidence interval is large'; 'we cannot assume that the effect size obtained in our lab study will necessarily apply more broadly, or that the effect of AI found using internal Google tooling in the summer of 2024 will translate across tools and over time'; 'There may be external validity constraints on our estimates given how participants were all Google employees'; 'We cannot, however, fully eliminate the risk associated with us evaluating our own team's developer tools'; 'experiments like the one we conducted cannot perfectly match the complexity of developers' real-world work'; 'questions about the impact of AI on code quality were not explored'.
- **Counter evidence:** 
> This is the strongest evidence in the set that individuals are faster, so it supports the first half of the thesis. It says nothing about teams either way. Against using it as a strong speed-up claim: the covariate-adjusted 21% is not significant at 5%, and the significant unadjusted difference is about 16% less time (96 vs 114 minutes, my arithmetic). Its own conclusion cites literature that more contributions may come with lower quality and more churn, which fits the team-cost side of the thesis but is not evidence from this study.
- **Figure provenance:** 
> 96 engineers, 21%, wide CI: arXiv v3 abstract and section VI. 96 vs 114 minutes and t-test: section VI.B. beta, CI, p = 0.086: section VI.C and footnote 2. 32% and 15% covariate effects: section VI.C. About 16% raw reduction: my arithmetic from the section VI.B means, not stated in the paper. ICSE-SEIP 2025 pp. 618-629: dblp search snippet. Note: section VI.B gives mean log times as AI 4.6 and no-AI 4.3, which look swapped relative to the minute means; treat as a typo in the paper.

### Essay use

- **Exact quotes:** 
- Abstract: 'Our best estimate of the size of this effect, controlling for factors known to influence developer time on task, stands at about 21%, although our confidence interval is large.'
- Abstract: 'we cannot assume that the effect size obtained in our lab study will necessarily apply more broadly, or that the effect of AI found using internal Google tooling in the summer of 2024 will translate across tools and over time.'
- Section VI.B: 'On average, developers who were exposed to AI features completed the task in 96 min (N = 47, SE = 9.3), compared to 114 min (N = 46, SE = 8.1) for developers in the no-AI condition.'
- Section VI.C: 'However, our confidence intervals are large, and as a result the estimate is not statistically significant at the p < 0.05 level (estimate of experimental condition on best-fit Model 2, β1 = −0.24; 95%CI = [−0.51, 0.03], p = 0.086, NS).'
- Section V (Limitations): 'We cannot, however, fully eliminate the risk associated with us evaluating our own team's developer tools.'
- Section VIII (Conclusion): 'questions about the impact of AI on code quality were not explored.'
- **Usable claim:** 
> In a 2024 randomised trial run by Google on its own tools, 96 Google engineers given one enterprise coding task finished faster with AI features switched on: 96 minutes on average against 114 without. The authors' best adjusted estimate is about 21% faster, with a wide confidence interval. The study measured one person on one task of up to three hours; it did not measure teams, review or code quality.
- **Do not use:** 
> Do not present 21% as a statistically significant adjusted result (p = 0.086 in the best-fit model). Do not use the paper as evidence about team throughput, review load or quality: none were measured. Do not cite it for agentic tools; it covers 2024 autocomplete-style features. Do not call it independent research.
- **Overlap with existing essays:** 
> No published essay under src/content/essays cites Paradis by name (searched). It was already researched for research/ai-productivity-control-group (results/Other_randomised_trials_of_AI_coding_tools.json and report.md), with the same caveats. Who Owns the Review Queue?, Would Anyone Notice If We Stopped?, Overseeing Agents Is the Tiring Part and The First Rung do not cite it.

### Fields with unverified values (those values omitted above)

- citation
- source_tier
- verification_status

## Hoffmann et al. Generative AI and the Nature of Work

### Source

- **Citation:** 
> Hoffmann, M., Boysel, S., Nagle, F., Peng, S., Xu, K. 'Generative AI and the Nature of Work'. Harvard Business School Working Paper 25-021, version dated 27 October 2024; also CESifo Working Paper No. 11479 (2024) (https://ideas.repec.org/p/ces/ceswps/_11479.html). Companion summary: MIT Initiative on the Digital Economy Research Brief 2025, Vol. 2 (https://ide.mit.edu/wp-content/uploads/2025/08/GenAI-and-the-nature-of-work-Version-2.pdf). The 'Version 2' MIT IDE file is a 5-page research brief, not a revised paper.
- **Source tier:** 
> Natural experiment (regression discontinuity on GitHub's free-Copilot eligibility ranking). Working paper, not peer-reviewed. Co-written with vendor staff.
- **Access status:** 
> Full paper read (main text, Table A8, appendix notes) from a PDF of HBS Working Paper 25-021 hosted by a third party (aigl.blog); its abstract matches the RePEc listing for CESifo WP 11479. The official CESifo/ifo PDF could not be downloaded (served an error page). MIT IDE research brief read in full. MIT Sloan coverage seen only through a page summary.
- **Sponsor and incentive:** 
> Sida Peng is at Microsoft (Office of the Chief Economist, Microsoft Research) and Kevin Xu at GitHub; Microsoft owns GitHub, which sells Copilot. The acknowledgement thanks GitHub 'for financial and administrative support'; the HBS cover says funding came 'in part' from Harvard Business School. Proprietary Copilot usage and eligibility data came from GitHub. Frank Nagle and Sam Boysel are also linked to the Linux Foundation (per the MIT IDE brief).
- **Sample and method:** 
> Panel of 187,489 developers observed weekly, July 2022 to July 2024, built from public GitHub activity linked by GitHub to pseudonymised Copilot usage. Core sample: 50,032 'top developers' (maintainers of ranked open-source repositories) with no Copilot technical-preview experience. GitHub gave free Copilot to maintainers of repositories below an undisclosed ranking threshold; the paper uses a regression discontinuity design within a rank bandwidth of [-100, 100] and reports intent-to-treat effects of eligibility. Outcomes are cumulative shares of coding activity (pushes, forks, pull requests, repo creation) and project management activity (issues, reviews, project boards, etc.) in public repositories. Robustness: bandwidths, kernels, difference-in-differences, matching, firm-affiliated subsample.
- **Date and recency:** 
> Data July 2022 to July 2024 (main tables mostly July 2022 to July 2023). Paper dated 27 October 2024; CESifo listing 2024; MIT IDE brief 2025. Predates agentic coding tools.
- **Domain:** 
> Software engineering (open-source maintainers on GitHub). Authors argue, with suggestive evidence from firm-affiliated developers, that it generalises to knowledge work.
- **Agentic vs assistant:** Assistant: GitHub Copilot code completion as it existed 2022 to 2024. No autonomous agents.
- **Unit of analysis:** 
> Individual developer (developer-week panel) for all findings: task shares, distinct collaborators, exploration. No team, project or firm throughput outcome.
- **Measurement type:** 
> Natural experiment (regression discontinuity) on platform telemetry and public activity logs. Intent-to-treat estimates of eligibility, not of usage.
- **Time horizon:** 
> Up to two years after general availability (June 2022). Effects peak in the third quarter (coding up to 10%, project management down 27%), then settle around 2.5% and 8% from the fourth quarter on.

### Individual effect

- **Individual speed finding:** 
> No speed or time measure. The measured change is in task mix: coding as a share of all activity rose 5.4 percentage points (12.37% relative to baseline) and project management fell 10 percentage points (24.93% relative to baseline). Eligible developers engaged with 15 more new repositories and raised exposure to new languages by 21.79%. Effects larger for lower-ability developers. All measured from activity logs, not self-reported.
- **Work redistribution:** 
> Effort moved from project management (issue handling, reviewing pull requests, assigning issues, requesting reviewers) to coding, mainly pushes and new repositories rather than forks and pull requests. Developers also explored more new projects and languages. Authors say developers are 'less likely to seek out assistance from other humans' and use Copilot instead.

### Team effect

- **Team or org finding:** 
> Not measured directly. No measure of project throughput, stability or lead time. The collaboration measures are individual: Copilot-eligible developers made fewer review requests and issue assignments to others, reviewed fewer pull requests and worked in repositories with fewer distinct collaborators (Table A8: -17.25 against a baseline of 21.76, -79.3% without controls; -14.70 against 29.95, -49.1% with controls; July 2022 to July 2023). The authors read the results positively for teams and organisations: 'potential to flatten organizational hierarchies' and 'a more streamlined production process'. They do not test team outcomes.
- **Collaboration change:** 
> Measured. Shift from collaborative to autonomous work: fewer forks and pull requests, fewer reviewer requests and issue assignments to others, fewer pull requests reviewed, fewer issue subscriptions; a footnote says AI-access developers 'seem to comment substantially less' (result not shown). Distinct-collaborator count fell 79.3% without controls and 49.1% with controls (cumulative mean number of distinct collaborators across public projects). The authors interpret this as developers 'substituting work in larger repositories for work in smaller projects'.
- **Quality signal:** 
> Not measured. The authors say they do not observe the code written. Faster closing and merging of issues is reported but not as a quality measure.

### Mechanism

- **Mechanism:** 
> Shown (as an intent-to-treat effect on activity patterns): AI lowers the cost of autonomous work relative to collaborative work, so developers bypass 'collaboration frictions' and solve problems with Copilot instead of asking people. The authors frame this as a benefit (less overhead, more core work). The step from 'fewer interactions' to any team cost, such as eroding shared understanding or less mentoring, is NOT in the paper; any such reading would be the essay's inference.
- **Cost bearer:** 
> The paper names none; it frames reduced interaction as removing transaction costs. A possible inference (not the authors'): newcomers or contributors who lose maintainer review and issue help, and projects that lose collaborative review. Speculative.

### Leader levers

- **High performer contrast:** 
> Not about teams. Lower-ability developers (by centrality, achievements, followers, tenure) shifted toward coding and away from project management more than higher-ability developers.
- **Leader actions:** 
> The authors suggest generative AI 'may allow talented workers to refocus their attention to core work', may 'flatten organizational hierarchies', and speculate (explicitly 'not shown') that managers who stopped coding could return to core work. No guidance on protecting collaboration.

### Caveats

- **Limitations stated:** 
> 'a limitation of this study is that we are not observing the exact code that individuals are writing and we are not precisely observing how individuals are using Copilot'; 'Another limitation of this study is that we are only observing contributions to public repositories'; 45.51% of Copilot usage happens in weeks with no public activity, so they believe they are 'likely substantially underestimating the impact'; on managers returning to code, 'While we have not shown it directly in this paper, one may speculate'.
- **Counter evidence:** 
> The authors read the same evidence as good news: less coordination overhead, more core work, more exploration, help for lower-ability developers, flatter hierarchies. Nothing in the paper shows a team or project slowing down. It supports the 'collaboration falls' part of the thesis but not 'teams slower'.
- **Figure provenance:** 
> 187,489 developers and July 2022 to July 2024: paper section 1 and MIT IDE brief. 5.4 pp and 10 pp: paper section 5.2 and MIT IDE brief (brief misstates them as '5.4%' and '10%'). 12.37% and 24.93% relative: paper section 5.2. 17 fewer peers from a baseline of 22, 79.3%: paper section 5.3 and Table A8 (no controls); -49.1% with controls: Table A8 only. 'Nearly 80%' peer collaboration: MIT Sloan coverage (page summary), traceable to the 79.3% uncontrolled figure. 12% coding and 25% project management in coverage: search snippet, matches the relative figures. 15 new repositories, 21.79% languages, $1,683: section 5.4. 45.51% private-week usage: section 6.

### Essay use

- **Exact quotes:** 
- Abstract: 'We find that having access to Copilot induces such individuals to shift task allocation towards their core work of coding activities and away from non-core project management activities.'
- Abstract: 'We identify two underlying mechanisms driving this shift - an increase in autonomous rather than collaborative work, and an increase in exploration activities rather than exploitation.'
- Section 5.2: 'We find that coding activities as a percentage of all activity increase by 5.4 percentage points (12.37% relative to the baseline) while project management as a percentage of all activity drops by 10 percentage points (24.93% relative to the baseline).'
- Section 5.2: 'It implies that developers are less likely to seek out assistance from other humans.'
- Section 5.3: 'Copilot eligibility induces developers to reduce the number of peers they collaborate with dramatically: eligible developers work in repositories with 17 fewer peers relative to a baseline of 22 (79.3% lower).'
- Section 5.3: 'This implies that the Copilot AI allows developers to shift their attention towards their core work activity while working more by themselves and less with others.'
- Section 6: 'a limitation of this study is that we are not observing the exact code that individuals are writing and we are not precisely observing how individuals are using Copilot.'
- Acknowledgement: 'The authors are grateful for financial and administrative support from GitHub'.
- **Usable claim:** 
> When GitHub gave open-source maintainers free Copilot, they spent a larger share of their activity on coding and a smaller share on project management, and worked more on their own. Developers eligible for free access ended up working in repositories with far fewer distinct collaborators: about 79% fewer on the paper's headline estimate, about 49% once developer characteristics are controlled for. The authors, two of whom work at Microsoft and GitHub, see this as less coordination overhead; they did not measure whether projects or teams did better or worse.
- **Do not use:** 
> Do not say 'peer interaction fell by 80%': the measure is the cumulative mean number of distinct collaborators in the repositories a developer works in, not a count of interactions, and the controlled estimate is 49.1%. Do not claim the paper shows teams slowed or quality fell; neither was measured, and the authors read the shift as positive. Do not claim speed gains from this paper. Do not use the MIT IDE brief's '5.4%' and '10%' as relative changes; they are percentage points.
- **Overlap with existing essays:** 
> Not cited in any published essay under src/content/essays (searched for Hoffmann, Nagle, 'Nature of Work'). Not in earlier research folders.

### Fields with unverified values (those values omitted above)

- verification_status

## Dillon et al. Shifting Work Patterns with Generative AI

### Source

- **Citation:** 
> Dillon, E. W., Jaffe, S., Immorlica, N., Stanton, C. T. 'Shifting Work Patterns with Generative AI'. NBER Working Paper 33795 (May 2025) (https://www.nber.org/papers/w33795); arXiv:2504.11436, read as v4, 13 November 2025, paper dated 17 November 2025 (https://arxiv.org/abs/2504.11436).
- **Access status:** 
> Fully read: arXiv v4 PDF text, main text (sections 1 to 4), Table 2, Table 3 discussion and Appendices A and B. Later appendix tables skimmed only. NBER version not opened (status taken from a search result).
- **Sponsor and incentive:** 
> Microsoft. Dillon, Jaffe and Immorlica are at Microsoft Research; Stanton is at Harvard Business School. The experiment was 'overseen by Microsoft's marketing group', firms were recruited by Microsoft's marketing team, and Microsoft sells the product studied (Microsoft 365 Copilot). Firms received early findings and firm-level reports, not discounts.
- **Sample and method:** 
> 7,137 knowledge workers (3,684 treated) at 66 large firms across industries, mostly US and Europe. Firms bought 300 Copilot licences during the pilot, allocated at least 50 to the study and recruited at least twice as many workers; Microsoft randomised licences within each firm's list. Firms chose how to recruit (some targeted early adopters or functions, some open calls). Outcomes from Microsoft 365 telemetry: Outlook, Teams and Word time and counts, with no content observed. Difference-in-differences intent-to-treat and IV (LATE) estimates, main analysis on post-period months 4 to 6, sharpened q-values for multiple testing. Coworker spillovers via close-colleague network (average 7 coworkers). Earlier arXiv v1 described 'the 6,000 workers in the study'.
- **Date and recency:** 
> Pre-period data from 1 May 2023; treatment starts September 2023 to April 2024; up to 24 weeks post. Overall window September 2023 to October 2024. NBER May 2025; arXiv v4 November 2025. Predates agentic tools.
- **Domain:** General knowledge work (email, meetings, documents), not software engineering.
- **Agentic vs assistant:** 
> Office copilot: Microsoft 365 Copilot in Outlook, Teams, Word (plus PowerPoint, Excel and M365 Chat with low use). Summaries, drafts, Q&A. No autonomous agents.
- **Unit of analysis:** 
> Individual worker for main effects (worker-week). Close-coworker spillovers estimated at the individual level for connected colleagues. No team or firm output measure; firm explains most variation in adoption.
- **Measurement type:** Randomised field trial with telemetry outcomes (difference-in-differences ITT plus IV).
- **Time horizon:** 
> Months 4 to 6 after licence assignment for main estimates (weeks 0 to 12 excluded); event studies cover up to 24 weeks. Email effect visible from month one and stable.

### Individual effect

- **Individual speed finding:** 
> Measured by telemetry. Time in Outlook email sessions fell 1.37 hours a week ITT (12% of an 11.65-hour pre-period mean); LATE for users 2.03 hours (17%). Outlook sessions fell 11% (LATE 17%). Email-free blocks of 30+ minutes rose 1.48 hours a week (LATE 2.2). Emails read fell 4% (LATE 6%), with no change in threads replied to or time to reply. Word: regular users' document time to complete fell 2% ITT, not significant; collaborative documents fell most (about 17%, not significant after q-values).
- **Work redistribution:** 
> Workers cut total out-of-hours time by 0.25 hours a week (9%), so some saved time returned to workers. Authors: 'much of the time saved appears to have shifted to activities we cannot measure'. No increase in emails handled, meetings attended or documents completed. One small compositional change: slightly more short meetings with many participants (0.06 to 0.085 a week).

### Team effect

- **Team or org finding:** 
> No team or organisational change detected. Treated and control workers 'replied to the same number of email threads, participated in the same number of Teams meetings, and completed the same number of Word documents'. Teams meeting time: ITT +0.10 hours on a 5.22-hour mean, not significant; authors rule out effects outside -0.01 to +0.21 hours. Coworker spillovers: none for Teams or Word; email spillovers small, same sign as main effects, only threads replied to (falling) significant. Having treated close colleagues gave point estimates of 50% more email time saved, but imprecise and not distinguishable from zero. Authors: the 'co-creation of work and process restructuring' that literature identifies as a precondition 'did not seem to take place under the individual-level rollout'. They also say even 'high saturation' teams had only 39% of coworkers licensed, so 'we may simply be unable to detect team-level effects from this experimental design'. Adoption varied hugely by firm (6.3% to 70% weekly use).
- **Collaboration change:** 
> Meetings: no change in Teams meeting time, count, recurring meeting time or late/early attendance. Email: fewer emails read, same threads replied to. Collaborative documents: no increase in production or in share with collaborators. No measure of mentoring or questions to colleagues.
- **Quality signal:** 
> Content not observed. Indirect test only: no sign that coworkers spent more time on email 'to pick up the slack', which the authors call 'suggestive evidence that their gains did not come at the expense of quality'.

### Mechanism

- **Mechanism:** 
> Shown that individual time savings did not change coordination work; reason speculated by the authors: 'Email is solitary and each worker is free to develop her own process for inbox management. In contrast, shifting what work gets done in meetings, how long they last, or who takes primary responsibility for writing documents requires coordinating with colleagues and agreeing on new norms.' The gap is attributed to missing complementary process change at an early, individual-level rollout. This is a 'gains stay individual' finding, not a 'teams get slower' finding.
- **Cost bearer:** 
> No cost bearer found: coworkers did not absorb extra email work. The saved time went partly to shorter working days and partly to unmeasured activity.

### Leader levers

- **High performer contrast:** 
> No team contrast. Firm identity explained more of adoption than industry or individual behaviour, which the authors attribute to unobserved 'firm-specific managerial practices or training'. No heterogeneity in email effects detected (top and bottom CATE quintiles -1.65 vs -1.18 hours, not distinguishable).
- **Leader actions:** 
> Not prescriptive. The authors note that historically 'the main productivity gains from innovative technologies came only with the complementary process innovations that shift the nature of work' and call for 'further research' on how team- or firm-level changes may lead to broader shifts.

### Caveats

- **Limitations stated:** 
> 'we do not observe the content of any work nor any measures of productivity or performance evaluation'; 'participating workers may not be representative of the overall worker population at participating firms, or of knowledge workers more broadly'; 'our estimates may still overstate population average treatment effects if firms targeted the experiment to workers where they expected to see large gains'; 'we only observe activity within the Microsoft Office products we can track'; 'session-based measures may overstate the actual time spent on each activity'; 'we may simply be unable to detect team-level effects from this experimental design'.
- **Counter evidence:** 
> No team slowdown and no measurable cost to colleagues; time savings came with no rise in after-hours work (it fell). Coordination work was unchanged rather than worse. So it supports 'individual gains do not automatically become team gains' but not 'teams get slower'. The design (mostly lone licence holders in teams) limits what it can say about teams.
- **Figure provenance:** 
> 1.4 hours a week: arXiv v4 introduction and Table 2 (ITT -1.37). 'Two fewer hours' in the v4 abstract is the LATE for users, not the ITT. 7,137 workers: v4 abstract and Appendix A. 'About 6,000': arXiv v1 abstract page. Meeting interval -0.01 to 0.21 h: section 2.2.1. 0.25 h out-of-hours: Table 2 and introduction. 39% saturation: footnote 18. 6.3% to 70% firm adoption: section 1.2. NBER date May 2025: search result.

### Essay use

- **Exact quotes:** 
- Abstract (v4): 'Apart from these individual time savings, we do not detect shifts in the quantity or composition of workers' tasks resulting from individual-level AI provision.'
- Introduction: 'Intention-to-treat estimates suggest workers with Copilot reduced their time using Outlook for email by 1.4 hours per week, a 12% reduction relative to the pre-period mean.'
- Introduction: 'In contrast, we find no significant average changes in total time spent in video meetings or writing documents.'
- Introduction: 'In particular, treated and control workers replied to the same number of email threads, participated in the same number of Teams meetings, and completed the same number of Word documents.'
- Section 3: 'Email is solitary and each worker is free to develop her own process for inbox management. In contrast, shifting what work gets done in meetings, how long they last, or who takes primary responsibility for writing documents requires coordinating with colleagues and agreeing on new norms.'
- Section 3: 'These results suggest that the co-creation of work and process restructuring that the literature identifies as a pre-condition for effective technology adoption did not seem to take place under the individual-level rollout of the tool that our experiment assesses.'
- Footnote 18: 'even our "high saturation" teams had, on average, only 39% of coworkers with access to Copilot, so we may simply be unable to detect team-level effects from this experimental design.'
- Section 2.2.1: 'much of the time saved appears to have shifted to activities we cannot measure.'
- **Usable claim:** 
> In a Microsoft-run randomised trial at 66 large firms, workers given Microsoft 365 Copilot spent about 1.4 fewer hours a week on email, but time in meetings did not change, and they handled the same number of email threads, meetings and documents. The authors suggest email is something one person can change alone, while meetings and shared documents need colleagues to agree new ways of working, which an individual rollout did not produce.
- **Do not use:** 
> Do not say the study shows teams got slower or coworkers paid a cost; it found no negative spillovers. Do not use 'two hours' without saying it applies to users (LATE), not everyone offered the tool. Do not cite it as software-engineering evidence. Do not claim productivity changes; the authors measured no output or quality. Use 7,137 (current version) rather than 'about 6,000'.
- **Overlap with existing essays:** 
> Not cited in any published essay under src/content/essays (searched for Dillon, 'Shifting Work Patterns'). Not in earlier research folders.

### Fields with unverified values (those values omitted above)

- source_tier
- verification_status

## Dell'Acqua et al. The Cybernetic Teammate

### Source

- **Source tier:** 
> Pre-registered randomised field experiment inside one firm. Working paper in 2025; peer-reviewed (Organization Science) from June 2026.
- **Access status:** 
> Secondary summary only. SSRN, NBER, HBS and INFORMS pages all returned 403. Read: co-author Ethan Mollick's post 'The Cybernetic Teammate' (One Useful Thing, 22 March 2025), HBS Working Knowledge article (Scott Nover, 17 October 2025) and the LSE CEP abstract listing of the published version. Paper text, tables and limitations section not opened.
- **Sample and method:** 
> 776 P&G professionals in the working paper and Mollick's post; 791 in the published Organization Science abstract and HBS Working Knowledge. Commercial and R&D specialists from business units (baby care, feminine care, grooming, oral care) in one-day workshops in Europe and the US. Randomised 2x2: individual or two-person cross-functional team (one R&D, one Commercial), with or without AI (GPT-4 or GPT-4o, internal tool, with brief training and prompts). Tasks were real product, packaging and retail strategy ideas for their own units. Outcomes: solution quality scored by at least two expert judges, time spent, solution length, technical versus commercial balance, self-reported emotions. Run May to July 2024.
- **Date and recency:** 
> Data collected May to July 2024; working paper March/April 2025; journal version June 2026. Predates agentic tools: chat assistant only.
- **Domain:** General knowledge work (product innovation and commercial strategy), not software engineering.
- **Agentic vs assistant:** Chat assistant (GPT-4/GPT-4o through an internal P&G interface). No autonomous agents.
- **Unit of analysis:** 
> Individual and two-person team, compared across four conditions. Quality, time and emotion findings are at the individual-or-team submission level; silo findings at specialist (R&D vs Commercial) level.
- **Measurement type:** 
> Randomised trial (pre-registered field experiment) with expert-rated outputs plus self-report emotion survey.
- **Time horizon:** Same day. One-day workshop; effects measured on the day's output. No long-run follow-up.

### Individual effect

- **Individual speed finding:** 
> Measured. Per Mollick's post: individuals with AI scored 0.37 SD above the individual-without-AI baseline, versus 0.24 SD for teams without AI, so one person with AI roughly matched a two-person team. Teams with AI scored 0.39 SD; the individual-with-AI versus team-with-AI gap was not statistically significant. AI groups spent 12 to 16% less time (HBS Working Knowledge: 16% less for individuals, 13% for teams). AI-assisted solutions were longer and more detailed.
- **Work redistribution:** 
> Not a focus. Saved time went into a single fixed-length task; the study reports longer, more detailed solutions with AI, not what people did with the time. No review or messaging burden measured.

### Team effect

- **Team or org finding:** 
> Team without AI beat individual without AI by 0.24 SD; the individual with AI (0.37 SD) matched it. Teams with AI were highest (0.39 SD) and were significantly more likely to produce top-10% solutions; HBS Working Knowledge says top-10% ideas were about three times more likely from teams with AI than from individuals without AI. No organisation-level throughput, lead time or stability measures: this is a one-day task, not delivery over time. The study does not show teams getting slower; it shows AI can substitute for a teammate on this task.
- **Collaboration change:** 
> No measurement of peer interaction volume. The finding is structural: AI let one person do what needed two. Without AI, R&D staff proposed more technical and Commercial staff more market-focused ideas, and teams balanced the two; with AI, that gap largely disappeared for individuals and teams ('AI broke down functional silos'). Less-experienced employees with AI performed at levels comparable to teams that included experienced members (per Mollick).
- **Quality signal:** 
> Quality rose with AI (expert ratings). No defect, rework or trust measures. Mollick notes the value of human teams on top of AI for top-10% solutions. Published abstract says AI mainly improves idea generation while human judgment remains important for evaluating and selecting ideas.

### Mechanism

- **Mechanism:** 
> Not about a team slowdown. Shown: AI supplied the cross-functional knowledge a partner would bring, so individuals produced balanced solutions and did not need a teammate to match team quality. Shown (self-report): AI users had more positive and fewer negative emotions, which the authors read as AI partly filling the social and motivational role of a teammate. Speculated: organisations may need to redesign around changed expertise silos (Dell'Acqua quote). The study gives no evidence on batch size, review bottlenecks or workslop.
- **Cost bearer:** 
> Not addressed. A possible reading (not from the source): if one person with AI replaces a pair, the cross-functional conversation that built shared understanding is skipped, and any cost falls on later colleagues. The study does not measure this.

### Leader levers

- **High performer contrast:** 
> Teams with AI were the most likely to produce top-10% solutions. Dell'Acqua (HBS Working Knowledge): 'if you want to be in that top 10% of performers, a full human team plus AI seems like the recipe for success.'
- **Leader actions:** 
> HBS Working Knowledge lists authors' suggestions (not tested): treat AI as a teammate, give targeted training, choose strategy by goal (individual plus AI for efficiency, team plus AI for top results), and frame AI as empowering. Dell'Acqua says organisations 'may want to rethink the design of organizations' given changed expertise silos.

### Caveats

- **Counter evidence:** 
> Strong counter-case. Individuals with AI matched two-person teams without AI and saved 12 to 16% time; AI reduced functional silos and improved emotions. It suggests AI can substitute for teaming on bounded idea tasks rather than slow teams. But teams plus AI still did best at the top end, and the study did not measure delivery across a team over weeks, so it does not test whether individual speed reaches team throughput.
- **Figure provenance:** 
> 776: Mollick post and task brief. 791: LSE CEP listing of Organization Science abstract, HBS Working Knowledge, search snippet. 0.24, 0.37, 0.39 SD and 12-16% time: Mollick post. 16% (individuals) and 13% (teams) time, 3x top-10% likelihood, May to July 2024: HBS Working Knowledge. Psychology Today's 40%/37% figures: search snippet only, not used.

### Essay use

- **Usable claim:** 
> In a randomised experiment at Procter & Gamble, professionals working alone with AI on a one-day product innovation task produced ideas rated about as good as two-person teams without AI, and AI narrowed the gap between R&D and commercial specialists. Teams with AI were the most likely to produce the very best ideas.
- **Do not use:** 
> Do not say AI makes teams unnecessary: teams with AI led at the top end and larger teams and longer work were not tested. Do not cite exact SD figures or 776 vs 791 without opening the paper; they come from secondary sources and the sample size differs between versions. Do not use Psychology Today's 40%/37% figures.
- **Overlap with existing essays:** Not cited in any site essay (grep of src/content/essays for Cybernetic, Dell'Acqua found nothing).

### Fields with unverified values (those values omitted above)

- citation
- exact_quotes
- limitations_stated
- sponsor_and_incentive
- verification_status

## Ju and Aral Collaborating with AI Agents arXiv 2503.18238

### Source

- **Citation:** 
> Ju, H. and Aral, S. 'Collaborating with AI Agents: Field Experiments on Teamwork, Productivity, and Performance'. arXiv:2503.18238. Read as v4 (15 October 2026), https://arxiv.org/abs/2503.18238v4. Earlier versions: v1 23 March 2025, v2 15 August 2025, v3 5 February 2026.
- **Source tier:** 
> Preprint reporting a randomised online experiment (lab-style, Prolific) plus a field ad experiment on X. Not peer-reviewed as far as seen.
- **Access status:** 
> Fully read through a summarising fetch tool: arXiv HTML v4 in two passes (main text, Section 5 discussion and limitations, appendices). Earlier versions not opened.
- **Sponsor and incentive:** 
> MIT Initiative on the Digital Economy (Sloan School) funded the work; MIT IRB approved. Authors are MIT academics; they built the Pairit platform. No AI product sold by the authors as far as seen.
- **Sample and method:** 
> 2,234 US Prolific participants analysed (1,258 human-AI, 976 human-human) from 2,500 pre-registered, stratified by gender and ethnicity, 7.6% attrition. Randomised to a human-human pair or a human paired with a GPT-4o agent (gpt-4o-2024-08-06, DALL-E 3 for images) on Pairit, a real-time workspace with chat, text editing and image generation. 40-minute task creating ads for a think tank's annual report; $9 pay plus a possible $100 prize. 11,024 ads, 182,607 messages. Messages labelled by gpt-4o-mini. Quality rated by human raters; then ads run on X (about 4.9M impressions, 7,546 clicks over 20 days) to measure CTR, CPC and view time. Lab study 15-18 October 2024; rater survey 7-9 November 2024; field ads 21 January to 9 February 2025.
- **Date and recency:** 
> Data October 2024 to February 2025; v4 October 2026. The AI partner is an agent within the workspace (can edit and generate), but built on GPT-4o; predates current agentic coding tools.
- **Domain:** General knowledge work (marketing ad creation), not software engineering.
- **Agentic vs assistant:** 
> AI agent as teammate: a GPT-4o agent in a shared workspace that chats, edits text and generates images. Simple in-task agent, not an autonomous multi-step coding agent.
- **Unit of analysis:** 
> Individual human worker for productivity (ads per worker) and communication; ad for quality and field performance; team (pair) for total output.
- **Measurement type:** 
> Randomised trial (online experiment) with telemetry of messages and edits, human quality ratings, and a field experiment on ad performance.
- **Time horizon:** Single 40-minute session; field performance over 20 days of ad delivery.

### Individual effect

- **Individual speed finding:** 
> Measured. Participants in human-AI teams submitted 50% more ads per worker than those in human-human teams. Per-worker framing matters: at team level human-AI pairs submitted fewer total ads because they had half as many humans. Human-AI participants made 73% fewer direct copy edits, delegating more (58% vs 50% delegation, a 17% increase).
- **Work redistribution:** 
> Communication rose: human-AI participants sent 56% more messages. Direct editing fell 73%, replaced by instructing the agent. No data on review, rework or after-hours work.

### Team effect

- **Team or org finding:** 
> Pair-level output was lower for human-AI pairs (half the humans), but per-worker productivity was 50% higher. Text quality rose 0.323 points on a 7-point scale (p<0.001); image quality fell 0.136 (p<0.001). In the field on X, the paper states 'average human-AI teams do not outperform average human-human teams': the human-AI effect on CTR was null and on CPC small and not significant ($0.116 on a $7.53 mean). Higher text quality raised CTR about 3.5% per point and view time about 5.5% per point regardless of team type. Human-AI outputs were less diverse (beta = -0.094, p<0.001), which the authors call 'diversity collapse'. No organisational throughput, lead time or stability measures.
- **Quality signal:** 
> Mixed: text quality up, image quality down, output diversity down (homogenisation). Field performance similar to human-only teams. No defect or rework measures.

### Mechanism

- **Mechanism:** 
> Shown: AI partners remove social coordination overhead; people shift to task-oriented communication and delegate within AI's strengths ('bypassed much of this social overhead'). Shown: homogenised outputs. Speculated by authors: over-reliance causes 'collapsing onto the jagged frontier', where skills AI is weak at (image selection) decay. Does not show individual gains failing to reach a team; it shows AI substituting for a human partner with less social exchange, and the authors describe conflict being 'avoided rather than resolved'.
- **Cost bearer:** 
> Not directly measured. Implied: output diversity and image quality (the audience/organisation bears homogenised work), and skills in areas where AI is weak. Authors note conflict avoided rather than resolved in human-AI coordination.

### Leader levers

- **High performer contrast:** 
> Within human-AI teams, more task-oriented communication raised productivity and quality; interpersonal talk did not help. Within human-human teams, interpersonal communication improved productivity. No 'high-performing team' segment as such.
- **Leader actions:** 
> Section 5.1 suggestions, not tested: 'organizations should adopt a hybrid approach along the jagged frontier of AI capabilities'; keep human skills in AI-weak domains 'through deliberate practice or task rotation'; brainstorm without AI before AI-assisted execution to limit diversity loss (paraphrase); 'Managers could use this insight to scale team output without proportionally increasing headcount'; managers judging AI only by aggregate metrics may miss gains on tasks within AI capability.

### Caveats

- **Limitations stated:** 
> Section 5.2: no human-alone condition ('Without this baseline, we cannot precisely isolate AI's marginal contribution to productivity'); cannot separate whether communication patterns stem from AI communication style ('We cannot fully disentangle whether these patterns stem from the nature of AI communication'); 'Our findings may be less applicable to high-stakes decision tasks where errors are costly and irreversible'; 'AI is a moving target and image selection and design competency likely will improve over time.' Also: short online task, Prolific workers rather than an established team.
- **Counter evidence:** 
> Cuts against 'teams slower' in this setting: replacing a human partner with an AI agent raised per-worker output 50% with similar field ad performance. But it supports parts of the thesis: social and interpersonal communication fell, outputs homogenised, image quality fell, and field results showed no gain over human pairs, so faster individual output did not produce better outcomes.
- **Figure provenance:** 
> All figures from arXiv v4 HTML (primary text) as returned by WebFetch summary. Version history from arXiv abstract page. Task brief's '50% more productive' matches v4 Appendix B and Section 5.3.

### Essay use

- **Usable claim:** 
> In an MIT experiment with 2,234 people (arXiv v4), workers paired with an AI agent produced 50% more ads each than workers paired with another person, talked more about the task and less socially, and their ads performed about the same as human pairs' when run on X. Their output was also less varied.
- **Do not use:** 
> Do not cite message-share percentages without naming the version and checking the table. Do not say human-AI teams outperformed in the field. Do not present it as software engineering or as evidence about established teams; pairs were Prolific strangers in a 40-minute task. No human-alone baseline, so do not claim AI's marginal contribution.
- **Overlap with existing essays:** Not cited in any site essay (grep of src/content/essays for Aral found nothing).

### Fields with unverified values (those values omitted above)

- collaboration_change
- exact_quotes
- verification_status

## Anthropic How AI is transforming work at Anthropic

### Source

- **Citation:** 
> Huang, S., Seethor, B., Durmus, E., Handa, K., McCain, M., Stern, M., Ganguli, D. 'How AI is transforming work at Anthropic'. Anthropic (Societal Impacts team), 2 December 2025. https://www.anthropic.com/research/how-ai-is-transforming-work-at-anthropic
- **Source tier:** Vendor/company research (blog-format research report, not peer-reviewed).
- **Access status:** 
> Fully read through a summarising fetch tool (two passes); quotes returned verbatim by the tool, some surrounding text in paraphrase.
- **Sponsor and incentive:** 
> Anthropic, studying its own staff using its own product (Claude, Claude Code). Anthropic sells the tool studied and benefits from productivity claims. Responses were not anonymous (noted in the site's existing essay).
- **Sample and method:** 
> Survey of 132 Anthropic engineers and researchers in August 2025 (68 from internal Slack, 64 from direct outreach to 207 people across 20 teams, 31% response). 53 in-depth interviews with first volunteers. About 200,000 internal Claude Code transcripts from February and August 2025 analysed with Clio (privacy-preserving). Org-level merged-PR metric from Engineering.
- **Date and recency:** 
> Data February to August 2025; published 2 December 2025. Covers Claude Code (agentic coding) with Sonnet 4 and Opus 4, so it is within the agentic period but early.
- **Domain:** Software engineering and research at an AI lab.
- **Agentic vs assistant:** 
> Mainly Claude Code, an agentic coding tool (transcripts show rising autonomous tool-call chains), plus chat use of Claude.
- **Unit of analysis:** 
> Individual (survey, interviews); transcript (usage data); organisation (merged PRs per engineer per day across Engineering). Collaboration findings are individual self-reports.
- **Measurement type:** 
> Self-report survey and interviews, plus telemetry (transcript analysis and merged-PR counts). No randomisation.
- **Time horizon:** 
> About a year of Claude use compared (self-reported use 12 months earlier vs now); transcripts compared six months apart (February vs August 2025).

### Individual effect

- **Individual speed finding:** 
> Self-reported: Claude use rose from 28% of daily work a year earlier to 59%; average self-reported productivity gain rose from +20% to +50%; 14% reported gains above 100%. Telemetry: 67% increase in merged pull requests per engineer per day across Engineering after adopting Claude Code, which the authors say 'roughly corroborates' the self-reports. Human turns per Claude Code transcript fell 33% (6.2 to 4.1); max consecutive tool calls rose 116% (9.8 to 21.2).
- **Work redistribution:** 
> Into more output and new work: 27% of Claude-assisted work 'wouldn't have been done without it', including 'papercut' fixes (8.6% of tasks). Into work outside core expertise ('more full-stack'). Some engineers report more time debugging and cleaning up Claude's code. Feature implementation rose from 14.3% to 36.9% of transcripts; design/planning from 1.0% to 9.9%.

### Team effect

- **Team or org finding:** 
> Org-level: 67% more merged PRs per engineer per day across Engineering. No team throughput, lead time, stability or quality metrics reported; the article says productivity is 'very hard to measure directly'. Team-level usage profiles differ (e.g. Pre-training 54.6% feature building, Security 48.9% code understanding). Nothing shows teams slowing down; the collaboration findings are qualitative.
- **Collaboration change:** 
> Self-reported and qualitative: 'Claude has become the first stop for questions that once went to colleagues'; one employee said 'like 80-90% of them go to Claude'. 'About half reported unchanged team collaboration patterns'; others reported less interaction with colleagues ('I work way more with Claude than with any of my colleagues'). Claude provides coaching that junior staff used to get from seniors; a senior engineer said 'more junior people don't come to me with questions as often.' Some welcomed less social friction, others missed working with people. No counts of messages or meetings.
- **Quality signal:** 
> No formal quality metrics. Qualitative: some engineers spend more time debugging and cleaning up Claude's code; concerns about skill atrophy and the 'paradox of supervision' (supervising Claude needs the skills that may erode). Delegation is limited: more than half could fully delegate only 0 to 20% of work.

### Mechanism

- **Mechanism:** 
> Speculated/qualitative, not shown: fewer questions to colleagues and less mentorship could erode skills, knowledge sharing and junior development. The article frames these as concerns being discussed, not measured team effects. No evidence on review bottlenecks or batch size.
- **Cost bearer:** 
> Per interviews: junior staff (less mentorship from seniors), the engineers themselves (skill atrophy), and senior engineers whose mentoring role shrinks. Not quantified.

### Leader levers

- **High performer contrast:** 
> Not addressed at team level. Individual 'power users' (14%) report gains over 100%; some engineers deliberately practise without AI to keep skills.
- **Leader actions:** 
> No tested actions. 'We're talking to Anthropic engineers, researchers, and leadership' about the challenges; 'We expect to share more concrete plans in 2026 as our thinking matures', with areas including team collaboration, professional development and best practices for AI-augmented work.

### Caveats

- **Limitations stated:** 
> 'There is likely some selection bias here' (engaged or opinionated people more likely to respond); social desirability may mean 'respondents may have inflated positive assessments of Claude's impact'; recency bias; productivity is 'very hard to measure directly'; task-distribution analysis shows relative shifts, not absolute volume; findings reflect Sonnet 4 and Opus 4; 'our findings likely don't generalize to other organizations or contexts right now.'
- **Counter evidence:** 
> About half reported unchanged collaboration. Org-level merged PRs per engineer rose 67%, and 27% of AI work was new. Some welcomed reduced social friction. No evidence of team or org slowdown.
- **Figure provenance:** 
> All figures from the Anthropic article itself (primary text), via WebFetch summary. 59% vs 60% Claude use: article gives 59% in body, 60% in summary.

### Essay use

- **Exact quotes:** 
> Anthropic, 'How AI is transforming work at Anthropic' (2 December 2025), colleagues section: 'Claude has become the first stop for questions that once went to colleagues'; 'like 80-90% of them go to Claude'; 'About half reported unchanged team collaboration patterns'; 'I work way more with Claude than with any of my colleagues'; 'Claude can provide a lot of coaching to junior staff'; 'more junior people don't come to me with questions as often.' Full-stack section: 'Claude is enabling everyone to become more full-stack in their work'; 'where previously I would've been scared to touch stuff.' Productivity: 'roughly corroborates' (of the 67% merged-PR increase); 'Employees estimated that 27% of their Claude-assisted work wouldn't have been done without it.' Limitations: 'There is likely some selection bias here'; 'our findings likely don't generalize to other organizations or contexts right now.' Next steps: 'We expect to share more concrete plans in 2026 as our thinking matures.'
- **Usable claim:** 
> When Anthropic surveyed and interviewed its own engineers in 2025, many said Claude had become their first stop for questions they once put to colleagues, some said they interacted less with colleagues, and several said juniors now get from Claude coaching they used to get from senior engineers. About half said collaboration was unchanged. Merged pull requests per engineer rose 67%.
- **Do not use:** 
> Do not present the collaboration change as measured or org-wide; it is self-report from a non-random, non-anonymous sample at a vendor. Do not say teams got slower. Do not cite the +50% productivity as measured. Do not generalise beyond Anthropic, per the authors.
- **Overlap with existing essays:** 
> Already cited in 'Which Part of the Job Did AI Take?' (src/content/essays/leadership/which-part-of-the-job-did-ai-take.md) for the 44% enjoyment figure, delegation 'moving target' and craft quotes. The colleagues/mentorship findings are not used there. Not seen in Who Owns the Review Queue?, Would Anyone Notice If We Stopped?, Overseeing Agents Is the Tiring Part or The First Rung.

### Fields with unverified values (those values omitted above)

- verification_status

## LeadDev Socol solo shipping erodes team culture

### Source

- **Citation:** 
> Socol, J. (2026, August 18). Staff+ engineers must rebuild team culture. LeadDev (Leadership section). https://leaddev.com/leadership/staff-engineers-must-rebuild-team-culture
- **Source tier:** Practitioner post (opinion article on an industry site). Not research; no data.
- **Access status:** 
> Fully read. Full article text extracted from the LeadDev page HTML on 2026-12-15 (byline, key-takeaways box, all body sections, author bio). Publication time from the page metadata: 2026-08-18T07:12:10Z.
- **Sponsor and incentive:** 
> Published by LeadDev (White October Events), which sells conferences, memberships and sponsorship to engineering leaders. Socol is described as 'a senior staff engineer, currently on sabbatical'; no employer named and nothing for sale is promoted in the article. Low commercial incentive on the specific claim.
- **Sample and method:** 
> None. First-person argument built on one unnamed team the author worked on ('A year or two ago...' versus 'Now, thanks to AI...'), plus general claims about what makes a team. It says 'Research over the past 25 years has consistently found a few markers of what makes a team' but cites no study; it links Tuckman's stages of group development (Wikipedia) and paraphrases Richard Dalton (chief design officer at Verizon) without a link.
- **Date and recency:** 
> Published 18 August 2026. Describes a change over 'a year or two', so it sits in the agentic-tools period (2025-2026), but no dates or tools are named.
- **Domain:** Software engineering (engineering and cross-functional product teams).
- **Unit of analysis:** Team (one anecdotal team) and the Staff+ engineer as a culture carrier. No measured unit.
- **Measurement type:** Argument and personal anecdote.
- **Time horizon:** Informal: a comparison between 'a year or two ago' and now. Nothing measured.

### Individual effect

- **Individual speed finding:** 
> No figures. Asserts that 'thanks to AI, we are shipping more than ever' and that 'AI has helped some engineers ship entire features on their own'. Anecdotal, not measured or surveyed.
- **Work redistribution:** 
> Saved effort went into more parallel goals: 'We have as many goals every sprint as engineers' and the team now parallelises experiments rather than splitting one feature. Implicitly, less time pairing, planning and designing together. No figures.

### Team effect

- **Team or org finding:** 
> No measured team effect. The author reports, for one team, that the 'vibe has shifted': help is hard to find when someone is stuck, meetings have become status updates that people half-listen to and see as 'a waste of time', and the group may be 'a collection of individuals' rather than a team. Output is said to be higher ('shipping more than ever'), so the claim is about cohesion and culture, not throughput.
- **Collaboration change:** 
> Anecdotal only: fewer people helping when stuck, meetings turned into status updates, answers obtained from AI instead of colleagues, fewer shared experiences. The article's frame is that collaboration used to be a side effect of interdependent work (shared goals, complementary skills, code review) and AI-enabled independence removes it. No measured change in interaction.
- **Quality signal:** 
> None given. Mentions in passing that the team used to pay down tech debt regularly; does not say whether that stopped. No defect, rework or trust data.

### Mechanism

- **Mechanism:** 
> Speculated, not shown. Chain: AI lets individuals finish whole features alone, so team goals multiply until each engineer has their own; work stops being interdependent; the 'friction' of communication and collaboration that used to carry and reinforce norms disappears; peers stop learning from each other's 'stories, battle scars, and lessons' because AI supplies distilled answers; culture (defined as 'the way we do things around here') weakens. Draws an analogy to the shift to remote work.
- **Cost bearer:** 
> The team as a whole (weaker bond, no shared norms) and the person who gets stuck and cannot find help. The author places the repair cost on Staff+ engineers, who must now do deliberately what used to happen automatically.

### Leader levers

- **High performer contrast:** 
> None from data. The 'before' state of the author's own team (one or two shared goals per sprint, parallel work on one feature, quick help, upbeat meetings) is offered as the model of a high-performing team.
- **Leader actions:** 
> Addressed to Staff+ engineers, not managers. (1) Celebrate specific choices publicly, in the team or in channels such as Slack #kudos, and create those venues if they do not exist (example: a former employer's company-wide 'Legend award' passed from IC to IC). (2) Lead the writing of a team charter or working agreement with the team's input, refer back to it and update it so it does not become 'a write-only document'. (3) Model the behaviour: give shout-outs yourself and explain your decision-making so others see how 'it depends' works in practice. Also: use the existing Staff+ 'glue' work (communicating, documenting, planning, reviewing) to reinforce norms, and keep goals shared. The takeaway box says Staff+ engineers 'must deliberately rebuild what once happened automatically'.

### Caveats

- **Limitations stated:** None stated. The author does not qualify the anecdote or say how general it is.
- **Counter evidence:** 
> The article itself concedes the trade-off has a benefit: 'Independence may mean less friction' and the team is 'shipping more than ever'. It does not claim team throughput fell, so it does not support 'teams slower' on delivery; it supports 'teams weaker' on cohesion. It also notes AI-era meetings are 'honestly' a waste in their current form, which could be read as a process problem rather than an AI one.
- **Figure provenance:** 
> No statistics in the source. Date from page metadata; author description from the bio box on the same page.

### Essay use

- **Exact quotes:** 
- "AI has helped some engineers ship entire features on their own, at a cost of being more isolated." (body, section 'Are we a team or collection of individuals?')
- "Independence may mean less friction, but it also means a weaker team bond." (same section)
- "Now, thanks to AI, we are shipping more than ever. We have as many goals every sprint as engineers." (opening)
- "Instead of getting answers from each other, with the stories, battle scars, and lessons that came along with them, they get answers distilled by the AI." (section 'Collaboration reinforces culture')
- "Staff+ engineers must deliberately rebuild what once happened automatically: celebrating good behavior, writing charters, and modeling collaboration." (key takeaways box)
- "It's important to refer to the charter, and update it as necessary, to avoid it becoming a write-only document." (section 'How staff+ engineers influence culture')
- **Usable claim:** 
> A senior staff engineer, writing in LeadDev in August 2026, argues from his own team's experience that AI lets some engineers ship whole features alone, that the team now has as many goals as engineers, and that the everyday collaboration that used to carry team culture has thinned as a result. He says Staff+ engineers now have to do on purpose what used to happen by default: public recognition, a team charter that is actually used, and modelling collaboration. Present it as one practitioner's argument and anecdote, not evidence.
- **Do not use:** 
> Do not present it as a study or say 'research shows'; it has no data. Do not attribute the '25 years of research' line to any study. Do not say it shows teams got slower: it says output went up and cohesion went down. Do not cite Dalton through this article as if verified. Do not call Socol a manager or director; he is a senior staff engineer on sabbatical.
- **Overlap with existing essays:** 
> Not cited in any essay under src/content/essays (grep for 'Socol' and the article slug found nothing). It is logged in article_ideas.md as the 2026-10-02 idea 'Shipping solo is eroding the team AI was supposed to free up', still unwritten. Related but distinct: 'The Myth of the Heroic Developer' (credit and heroics) and 'Who Owns the Review Queue?' (review load).

### Fields with unverified values (those values omitted above)

- agentic_vs_assistant
- verification_status

## Atlassian State of Teams 2026

### Source

- **Citation:** 
> Atlassian Teamwork Lab. (2026, April 27). The State of Teams 2026: How top teams avoid the fragmentation tax and use AI to work better together. Atlassian. Report PDF: https://atlassianblog.wpengine.com/wp-content/uploads/2026/04/the-state-of-teams-2026.pdf ; landing post: https://www.atlassian.com/blog/state-of-teams-2026 . Companion posts: 'How Amdahl's Law still applies to modern-day AI inefficiencies' (Atlassian, 3 April 2026, https://www.atlassian.com/blog/ai-at-work/how-amdahls-law-still-applies-to-modern-day-ai-inefficiencies); 'AI's speed paradox: why faster individuals don't mean faster organizations' (Atlassian, 10 April 2026, https://www.atlassian.com/blog/ai-at-work/ais-speed-paradox-why-faster-individuals-dont-mean-faster-organizations); 'The AI efficiency paradox: What to do when AI boosts productivity but not results' (Atlassian, 15 May 2026, https://www.atlassian.com/blog/ai-at-work/the-ai-efficiency-paradox-what-to-do-when-ai-boosts-productivity-but-not-results).
- **Source tier:** 
> Vendor research (Atlassian's in-house Teamwork Lab): self-report survey plus executive interviews. Not peer-reviewed. The blog posts are vendor marketing content.
- **Access status:** 
> Report PDF fully read as extracted text (pages 1-28, including 'About the research'); some chart labels extracted imperfectly. All three companion blog posts and the landing post read in full from the HTML. The fragmentation-tax scoring method and the 6.4-hour figure appear only in the 15 May 'AI efficiency paradox' post, not in the report PDF.
- **Sponsor and incentive:** 
> Atlassian funded, ran and published it. Atlassian sells Jira, Confluence, Loom and Rovo, and the posts promote its 'Teamwork Graph' as the fix ('At Atlassian, our answer to this problem is the Atlassian Teamwork Graph'). A finding that coordination, shared context and a 'system for teamwork' are the bottleneck directly supports its products. High incentive.
- **Sample and method:** 
> Per the report's 'About the research': 12,035 knowledge workers in the US, UK, Australia, India, Germany and France, 'representative of a broad variety of departments, roles, and seniorities' (top industries: technology 16%, manufacturing 13%, public sector and education 12%); and 172 Fortune 1000 executives at VP level or higher (leading IT and software development 43%, marketing 38%, HR 19%). 'Double-blind survey data was collected in January and February 2026', plus live interviews with 25 Fortune 1000 executives. Recruitment method, response rate and margin of error not stated. The fragmentation tax is a composite score (0-100) built from respondents who say AI helps their team move faster, combining how often they report unclear goals, shifting priorities, duplicative work, and whether AI creates more work or problems (method described in the 15 May blog post only).
- **Date and recency:** 
> Fieldwork January-February 2026; report published 27 April 2026 (PDF uploaded April 2026). Within the agentic-tools period; the report discusses agents but mostly measures general AI use.
- **Domain:** 
> General knowledge work, with executive sample weighted to IT and software development (43%). Not specific to software engineering, though several scenarios and the Amdahl post use software examples.
- **Agentic vs assistant:** 
> Mostly general AI use in knowledge work (chat assistants, office tools); 85% use AI, 29% daily. Agents appear in scenarios and executive predictions ('With agents, coordination will get worse before it gets better'), not as a measured category.
- **Unit of analysis:** 
> Individual respondents (knowledge workers and executives) reporting on themselves, their team and their organisation. Fragmentation tax: team-level score from individual answers. $161B: Fortune 500 extrapolation (modelled). Executive figures (89%, 6%, 48%): individual executives' views of their organisation.
- **Measurement type:** Self-report survey and interviews; the dollar figure is a model built on survey answers.
- **Time horizon:** Cross-sectional snapshot, January-February 2026. No before/after or longitudinal measure.

### Individual effect

- **Individual speed finding:** 
> Self-reported only. 89% of executives say AI has increased the speed of work. Knowledge workers who use AI daily work on 2.3 more projects at a time than less frequent users. No measured individual speed-up.
- **Work redistribution:** 
> More parallel work (2.3 more projects for daily users). 87% of knowledge workers say that 'with everyone in execution mode, they often lack time or capacity to coordinate'. Workslop: top pain points are 'Extra work for those not responsible', 'Work took longer than if no AI were involved', and unclear responsibility for fixing. Scenario (illustrative, not data): a designer's AI-generated concepts flood engineering with tickets.

### Team effect

- **Team or org finding:** 
> Survey percentages, not throughput data. Executives: 89% say AI increased speed of work; 48% say AI has improved collaboration (so roughly half do not say so); only 6% are sure they have clear examples of AI's ROI; 58% do not know how to measure AI ROI; 73% measure AI success through productivity and 59% through efficiency; only 24% of AI implementations focus on teams; 55% say AI is widening performance and opportunity gaps across teams. Knowledge workers: 71% find other teams working on duplicative projects; 84% have unclear or conflicting goals and priorities; 70% say processes are not optimised for AI; 49% say AI outputs are not reliably high quality. Fragmentation tax: Atlassian estimates it costs the Fortune 500 about $161B a year, derived by taking a gap of about 6.4 hours per person per week in coordination overhead between high-tax and low-tax teams and extrapolating across average Fortune 500 salaries and headcounts (modelled, not observed). Teams practising all three 'pillars' (context, workflows, culture), only 14% of teams, have a fragmentation tax 46% lower than teams practising none.
- **Collaboration change:** 
> No measured change over time. Point-in-time: 48% of executives say AI improved collaboration; 87% of workers lack time to coordinate; 62% say their technology does not support collaboration well. Top teams are '9.4x more likely to say AI increases collaboration' and '13x more likely to feel increasingly connected to their teammates'. The speed paradox post reframes the executive figure as 'half of those same leaders say cross-team coordination hasn't improved at all', which is a looser wording than the report's '48% ... say AI has improved collaboration'.
- **Quality signal:** 
> Self-reported: 49% of knowledge workers say AI outputs are not reliably high quality; 48% say their AI use requires a compromise between speed and quality; only 22% fully trust AI to produce accurate, high-standard deliverables. Workslop is described as producing extra work for others. The Amdahl post (illustrative narrative) describes reviewers skimming and batch approvals as queues grow.

### Mechanism

- **Mechanism:** 
> Argued by Atlassian and partly supported by correlational survey data. Core claim: AI speeds 'execution' but not 'coordination', so output piles up at human gates (reviews, approvals, decisions). Elements: (1) Amdahl's Law: if about 20% of work is individual, even instant individual work caps system speed-up at about 1.25x (illustrative arithmetic, the 20/80 split cited to 'one study' and an HBR figure, not measured here); (2) review and decision bottlenecks, with queues growing and review quality falling (narrative scenario, not data); (3) duplicated work and misaligned priorities (survey percentages); (4) workslop shifting work to others (survey); (5) missing shared context and organisational knowledge (argued); (6) flatter, more horizontal organisations raising coordination load (executive predictions). Shown: correlations between practising the three pillars and lower fragmentation-tax scores. Speculated: causation, and the 20/80 split.
- **Cost bearer:** 
> Reviewers, approvers and decision-makers (queues, cognitive load, rubber-stamping); colleagues who receive workslop ('Extra work for those not responsible'); downstream teams flooded by one power user's output; individual workers who now carry coordination as structures flatten ('responsibility for coordination increasingly falls on individual workers'); the firm (the $161B modelled cost).

### Leader levers

- **High performer contrast:** 
> Top teams practise three 'AI coordination pillars': Context (documented shared goals across teams and trusted data accessible to people and agents), Workflows (clear paths for how work moves across people and agents), Culture (continuous learning and experimentation, celebrating human-AI collaboration). The 14% that do all three have a 46% lower fragmentation tax than teams doing none, and are 5.6x more likely to say AI helps them plan and prioritise, 9.4x more likely to say AI increases collaboration, 13x more likely to feel connected to teammates. Correlational, self-reported. The speed paradox post gives a different figure: teams that 'adopt a system for teamwork see a 68% reduction' in fragmentation tax.
- **Leader actions:** 
> Atlassian recommends, in its own words: focus AI on teams rather than individual productivity; be explicit about what problems AI is for; treat organisational knowledge as infrastructure (shared place where decisions live, clear owners for key concepts, tools integrated so AI can see them); design workflows for people and agents; use internal champions and let people closest to the work shape AI use; celebrate wins and share lessons. The Amdahl post adds: map how time splits between individual work and collaboration, find and measure the real constraints (review queues, decisions, sign-offs), and experiment with fewer decision-makers, smaller batches and earlier alignment so reviews focus on quality. These are recommendations, not tested interventions.

### Caveats

- **Limitations stated:** 
> Few. The report notes some charts do not sum to 100% due to rounding. The $161B figure carries a footnote: 'Calculated by mapping wasted time and AI-induced team coordination friction against average Fortune 500 labor costs.' The 15 May post says the dollar figure was 'extrapolated'. The Amdahl post says 'The point is not to debate the exact percentage' of the 20/80 split. No margin of error, response rate or causal caveat is given.
- **Counter evidence:** 
> 48% of executives say AI has improved collaboration, so nearly half see a team-level gain. Top teams report AI increases collaboration and connectedness. Atlassian's framing is that the slowdown is avoidable with better coordination, not inherent. The report measures perceptions, not throughput, so it cannot show teams actually got slower.
- **Figure provenance:** 
> 89%, 6%, 48%, 58%, 73%, 24%, 2.3, 87%, 70%, 71%, 84%, 49%, 48%, 22%, 55%, 77%, 14%, 46%, 5.6x, 9.4x, 13x, $161B, 12,035, 172: report PDF (primary). 6.4 hours per person per week and the 0-100 score: 'The AI efficiency paradox' blog post, 15 May 2026 (primary vendor text). Gottlieb-Cohen 'about six hours' quote: same post. 'Half ... coordination hasn't improved', 12,000 and 170+, 68% reduction: 'AI's speed paradox' post, 10 April 2026. 1.25x Amdahl ceiling, 20/80 split, 43% gap: Amdahl post, 3 April 2026. Search snippets and HC Amag / Deccan Chronicle coverage were not relied on.

### Essay use

- **Exact quotes:** 
- "89% of executives say AI has accelerated speed, but only 6% are sure they can point to specific ROI across their organizations." (report, executive summary, p.2)
- "While AI is supercharging individual output, it's not doing the same for teamwork." (report, introduction, p.4)
- "Without a teams-first approach, AI acts as an accelerant for individual output that the broader team is not equipped to process." (report, 'power-user paradox' scenario, p.9)
- "we compared how much time high-tax and low-tax teams spend on coordination overhead — a gap of about 6.4 hours per person per week — and extrapolated that lost time across average Fortune 500 salaries and head counts" ('The AI efficiency paradox' post, 15 May 2026, section 'How we define and measure the AI fragmentation tax')
- "If you only accelerate one slice of the work, the rest of the workflow sets a hard ceiling on how fast the whole thing can go." (Amdahl post, 3 April 2026, opening)
- "Unfortunately, half of those same leaders say cross-team coordination hasn't improved at all." ('AI's speed paradox' post, 10 April 2026)
- **Usable claim:** 
> In Atlassian's own survey of about 12,000 knowledge workers and 172 Fortune 1000 executives (January-February 2026), 89% of executives said AI had sped up work, but only 48% said it had improved collaboration and only 6% were sure they could point to organisation-wide returns. Atlassian estimates that coordination problems linked to unstrategic AI use cost the Fortune 500 about $161B a year; that is a model, built from a gap of about 6.4 hours a week between teams with high and low coordination overhead. Atlassian's explanation is that AI speeds up individual work while reviews, decisions and alignment still run at human speed. Present it as a vendor survey with a product to sell.
- **Do not use:** 
> Do not say workers 'lose 6.4 hours a week to AI': it is the gap between high-tax and low-tax teams, used to model a dollar figure. Do not present $161B as measured. Do not use 'half say coordination has not improved at all' as a report finding; the report says 48% say collaboration improved. Do not use the 68% reduction (conflicts with 46%) or the Amdahl post's unsourced '43% gap between felt speed and actual output'. Do not present the 20/80 split or the 1.25x ceiling as Atlassian data; they are illustrative. Do not cite top-team multipliers as causal.
- **Overlap with existing essays:** 
> Not cited in any site essay (grep for 'fragmentation tax' and 'State of Teams' in src/content/essays found nothing). Atlassian's separate State of Developer Experience 2026 is already used in 'Would Anyone Notice If We Stopped?' and 'Which Part of the Job Did AI Take?', so a new essay should avoid leaning on Atlassian twice without saying both are from the same vendor.

### Fields with unverified values (those values omitted above)

- verification_status

## Atlassian State of Developer Experience

### Source

- **Citation:** 
> (1) Atlassian. (2025). The State of Developer Experience in 2025. Survey run with Wakefield Research. Report page: https://www.atlassian.com/teams/software-development/state-of-developer-experience-2025 ; PDF: https://dam-cdn.atl.orangelogic.com/AssetLink/5yt05dl5q8s1xljrs8747h8x6240c32p.pdf (PDF created 8 July 2025). (2) Atlassian. (2026). The State of Developer Experience in 2026. Report page: https://www.atlassian.com/teams/software-development/state-of-developer-experience-2026 ; PDF: https://dam-cdn.atl.orangelogic.com/CDNLink/AT12P1R5.pdf (PDF created 14 October 2026). Companion post: Boyagi, A. (2026, October 20). AI is making developers faster. It's also exposing what's broken in software delivery. Atlassian blog. https://www.atlassian.com/blog/developer/developer-experience-report-2026
- **Source tier:** 
> Vendor or company research: self-report surveys. Not peer-reviewed. The 2025 edition was fielded by Wakefield Research for Atlassian; the 2026 edition is branded Atlassian and cites 'Atlassian DX' research.
- **Access status:** 
> 2025 PDF fully read as extracted text (all parts, including methodology). 2026 PDF is image-only: pages 1-9 and 21-24 (cover, CTO note, executive summary, snapshot, section 01, final thoughts, methodology) were read as page images; pages 10-20 (sections 02-04 on AI strategy, role development and measurement) were not read. 2026 companion blog post read in full.
- **Sponsor and incentive:** 
> Atlassian funded and published both. It sells developer tooling (Jira, Bitbucket, Compass, Rovo) and owns DX, a developer-productivity measurement product; the 2025 report promotes Rovo Search, Rovo CLI and Compass as remedies for the friction it measures, and the 2026 report promotes an 'engineering system of work' and the DX Core 4. A finding that friction sits outside coding, in information-finding and coordination, supports its products. High incentive.
- **Sample and method:** 
> 2025: online survey of 3,500 developers in the US, Australia, France, Germany, UK and India, run with Wakefield Research; 1,750 respondents at software developer manager level or above and 1,750 below; recruited by email invitation; fielded 13-23 March 2025; stated margin of error ±1.66 points for the global sample. 2026: survey responses from 1,155 individual contributors and 405 engineering leaders 'collected in 2026 across a range of organization sizes, industries, and geographies'; no fieldwork dates, countries, recruitment or margin of error given in the pages read. Both are self-report; hours saved and lost are respondents' estimates in bands.
- **Date and recency:** 
> 2025 edition: fielded March 2025, published around July 2025 (before widespread agentic coding). 2026 edition: collected in 2026 (dates not stated), PDF dated 14 October 2026, blog post 20 October 2026; covers the agentic period (the CTO note mentions running 'tens of thousands of agents').
- **Domain:** Software engineering (developers and engineering managers/leaders).
- **Unit of analysis:** 
> Individual developers and managers reporting on their own time, friction and their organisation. The 2026 report also cites a DX telemetry comparison across 500+ companies (Q1 to Q2 2026) for code maintainability and change confidence.
- **Measurement type:** 
> Self-report survey (both years). One cited figure in the 2026 report comes from DX's quarterly AI impact research (not described in the pages read).
- **Time horizon:** 
> Annual cross-sectional snapshots; year-on-year comparison of different samples (2024, 2025, 2026). No panel.

### Individual effect

- **Individual speed finding:** 
> Self-reported. 2025: 68% of developers say they save more than 10 hours a week using GenAI (bands: under 4 hours 1%, 4-10 hours 31%, 11-20 hours 46%, 21-30 hours 19%, 30+ hours 3%); 70% of managers say their team saves 10+ hours a week. 2026: 87% of developers say AI helps them ship work faster, 80% say it helps them deliver more without longer hours; the share saving double-digit hours fell to 26% (executive summary and table, where the row reads '11+ hours') or 25% (section 01 text). Leaders: 88% faster, 31% save 11+ hours.
- **Work redistribution:** 
> 2025: developers say they spend saved time on (1) improving code quality, (2) new features, (3) improving engineering culture, (4) documentation (ranked, no percentages). 2026: 49% of developers (57% of leaders) spend 4+ hours a week managing AI tools; 65% (72% of leaders) spend time correcting AI-generated work that missed the original intent; 29% name reviewing or managing AI output as a friction source; 18% lose time configuring and training AI. The report says review and validation are 'comprising more of a developer's workweek'.

### Team effect

- **Team or org finding:** 
> No throughput data. 2025: 50% of developers report losing 10+ hours a week, and 90% 6+ hours, 'largely due to organizational inefficiencies'. Atlassian sets this beside the 68% saving 10+ hours and concludes the gains are being eaten by friction; it models the loss at about $7.9M a year for a 500-developer company (using a $63,333 average salary from Stack Overflow 2024). Top friction sources 2025: finding information, new technology, context switching between tools, lack of clear direction, collaboration with other teams, tech debt. 2026: only 28% report noticeably less friction than before AI; 50% about the same but of a different type (the blog post summarises this as 72% the same or more). Top 2026 friction sources: finding information 51%, meetings 50%, context switching 45%, technical debt 44%, lack of direction or unclear requirements 40%, silos or lack of collaboration 31%. Only 17% of developers (23% of leaders) report a clear, actively implemented AI strategy; 41% of those with one report noticeably less friction versus 22% where strategy is inconsistent. 66% of developers say leaders do not understand their pain points (63% in 2025, 44% in 2024).
- **Collaboration change:** 
> No direct measure of peer interaction. 2025: 'collaboration with other teams' rose in the friction ranking from 7th (2024) to 5th. 2026: 'silos or lack of collaboration' is a friction source for 31%; meetings for 50%. The 2026 report argues fragmented context leads to 'even more meetings', which is interpretation rather than a measured change.
- **Quality signal:** 
> 2026: 59% say AI-assisted output is higher quality, while 73% say AI-driven speed can come at a cost to quality; 65% correct AI work that missed intent. DX telemetry cited in the report: across 500+ companies from Q1 to Q2 2026, code maintainability rose 3.8% while change confidence fell 6.1%. 2025: no quality measure beyond developers saying they reinvest time in code quality.

### Mechanism

- **Mechanism:** 
> Argued by Atlassian, partly supported by self-report. (1) AI is applied mainly to coding, which the 2025 report puts at 16% of developer time (citing an IDC survey, February 2025), while friction lives in the other 84%: finding information, context switching, unclear direction, cross-team collaboration (shown as rankings; the link is argued). (2) 2026: AI adds its own overhead (managing, reviewing and correcting AI output), and 'local speed gains from AI are not compounding across both teams and the software delivery lifecycle' (inference from falling hours-saved alongside steady friction; the report says the survey 'does not isolate a single cause'). (3) Upstream teams using AI create more work for downstream teams (blog post anecdote). (4) Measuring AI usage as productivity encourages performative use (60% say AI use is treated as a productivity signal). Speculated: the causal chain in each case.
- **Cost bearer:** 
> Developers themselves (time lost to friction, AI management and correction); reviewers and validators (more review volume); downstream teams receiving AI-generated work (blog anecdote); the organisation (modelled $7.9M per 500 developers in 2025).

### Leader levers

- **High performer contrast:** 
> 2026: developers who report a clear, actively implemented AI strategy are about twice as likely to report noticeably less friction than before AI (41% vs 22%); the report says this is an association, not causal proof. 2025: teams able to self-serve information are 4.9x more effective, 4.4x more productive and 4.4x more adaptable (figure from Atlassian's State of Teams 2024, cited in the 2025 report).
- **Leader actions:** 
> Atlassian's recommendations, as worded by the reports: 2025: use data to reveal friction rather than to micromanage; set up regular feedback loops with developers; improve documentation and permissions; build self-serve information; reduce friction outside coding rather than only automate coding. 2026: make AI strategy clear and visible in everyday workflows; formalise an 'AI-native' delivery lifecycle with shared context, reliable workflows, AI-specific guardrails; invest in feedback, mentorship, review practices and progressively consequential work so judgment develops; measure outcomes (DX Core 4: speed, effectiveness, quality, business impact) rather than usage. The blog post adds: be careful about optimising one place while creating work elsewhere.

### Caveats

- **Limitations stated:** 
> 2026 methodology: 'The findings reflect self-reported experience and perception, not system-level telemetry such as deployment frequency, cycle time, or revenue impact.' and associations such as strategy and friction 'should not be interpreted as causal proof.' Section 01: 'the survey does not isolate a single cause for this drop' (in hours saved). 2025: margin of error stated (±1.66 points global; ±3.1 US; ±4.38 for Australia, France, UK, India); the 2024 comparison treats 'finding information' and 'insufficient documentation' as synonymous.
- **Counter evidence:** 
> Large majorities report individual gains (87% ship faster, 80% deliver more without longer hours, 59% higher-quality output), and 28% report noticeably less friction. The 2026 strategy finding suggests the gap is not inherent. Neither edition measures team delivery speed, so neither shows teams got slower. 2025: developers say they reinvest saved time in quality and engineering culture, which cuts against a pure 'time leaks away' reading.
- **Figure provenance:** 
> 2025 figures: 2025 report PDF (primary). 2026 figures: 2026 report PDF page images (primary), pages 4-9, 22-24. 72% 'same or more friction' and 41% 'sometimes use it more than necessary because they feel expected to': Boyagi blog post (vendor text); 72% equals 50% plus the share reporting more friction, not shown in the pages read. 3.8% and -6.1%: 2026 report p.9, citing DX's Q2 2026 AI impact report (not opened). 16% coding time: 2025 report citing IDC (not opened). 4.9x/4.4x: 2025 report citing State of Teams 2024 (not opened). SD Times, CXO Today and ITPro coverage were seen only as search snippets and not relied on.

### Essay use

- **Exact quotes:** 
- "Developers are still losing valuable time to non-coding tasks: 50% report losing 10+ hours per week, and 90% lose 6+ hours or more, largely due to organizational inefficiencies." (2025 report, snapshot, p.2)
- "68% of developers reported a sizeable time saving of more than 10 hours a week from using AI." (2025 report, snapshot, p.2)
- "In 2025, 68% of developers reported saving 10 or more hours a week with AI. In 2026, that figure is 26%." (2026 report, executive summary, p.4)
- "This suggests that local speed gains from AI are not compounding across both teams and the software delivery lifecycle (SDLC)." (2026 report, executive summary, p.4)
- "Only 28% of developers say they have noticeably less friction than before AI" (2026 report, section 01, p.6)
- "The findings reflect self-reported experience and perception, not system-level telemetry such as deployment frequency, cycle time, or revenue impact." (2026 report, methodology, p.24)
- **Usable claim:** 
> In Atlassian's 2025 survey of 3,500 developers and managers (March 2025), 68% said AI saved them more than 10 hours a week, while 50% said they lost 10 or more hours a week to non-coding friction, largely organisational: finding information, new technology, switching between tools, unclear direction, working with other teams. In its 2026 survey (1,155 developers, 405 leaders), 87% said AI helps them ship faster, but only about a quarter still reported saving 10+ hours a week, only 28% reported noticeably less friction than before AI, and Atlassian itself concludes that local speed gains are not compounding across teams. All of it is self-reported, from a vendor that sells the remedies.
- **Do not use:** 
> Do not say developers 'lose as many hours as they save' as a measured balance: the two figures are separate self-reported bands (68% save 10+, 50% lose 10+), not a per-person ledger, and Atlassian's own 'greater percentage' line misreads them. Do not attribute the 2025 report to DX; it was Atlassian with Wakefield Research. Do not quote 25% and 26% as different findings; pick one and note the report's inconsistency (26% appears in the executive summary and the table). Do not treat the 68% to 26% fall as proof that AI got worse or that time is leaking to teams; the report says it does not isolate a cause, and the samples differ. Do not cite the 2025 $7.9M figure as measured; it is arithmetic on a salary assumption. Do not use the strategy correlation as causal.
- **Overlap with existing essays:** 
> The 2026 edition is already cited in 'Would Anyone Notice If We Stopped?' (60% usage as productivity signal, 41%, 42%, sample size) and in 'Which Part of the Job Did AI Take?' (28% less friction, half about the same). The 2025 edition is not cited in any essay found by grep. Reuse of the 2026 figures in a new essay would repeat those pieces; the 2025 save-versus-lose pairing and the 2026 'not compounding across teams' line are the fresh parts.

### Fields with unverified values (those values omitted above)

- agentic_vs_assistant
- verification_status

## Stanford and BetterUp workslop research

### Source

- **Citation:** 
> Niederhoffer, K., Rosen Kellerman, G., Lee, A., Liebscher, A., Rapuano, K. and Hancock, J. T. (2025, 22 September, updated 25 September). AI-Generated 'Workslop' Is Destroying Productivity. Harvard Business Review. https://hbr.org/2025/09/ai-generated-workslop-is-destroying-productivity. Follow-up: Niederhoffer, K., Robichaux, A. and Hancock, J. T. (2026, 16 January). Why People Create AI 'Workslop' and How to Stop It. HBR. https://hbr.org/2026/01/why-people-create-ai-workslop-and-how-to-stop-it. Vendor write-ups: BetterUp, 'Workslop' landing page (https://www.betterup.com/workslop) and Leon, M. (2025, 29 September), 'The hidden costs of workslop', BetterUp blog (https://www.betterup.com/blog/hidden-costs-workslop).
- **Source tier:** 
> Vendor research (BetterUp Labs) co-run with an academic lab (Stanford Social Media Lab), published as practitioner articles in HBR. Not peer-reviewed; no paper or questionnaire released.
- **Access status:** 
> Both HBR articles paywalled: only title, authors, date and summary box read. Figures were read in full on BetterUp's own pages (landing page and 29 September 2025 blog post), which are primary vendor text for the same survey. The January 2026 follow-up body was NOT read; its content is known only from search snippets. A university-hosted PDF copy was not opened.
- **Sponsor and incentive:** 
> BetterUp sells coaching and 'AI transformation' services and promotes a 'Pilot mindset' report; the recommended fixes (guidelines, adaptive mindsets, collaboration) line up with what it sells. Stanford Social Media Lab (Hancock) is the academic partner. Funding split not stated.
- **Date and recency:** 
> Fielded August-September 2025; published 22 September 2025, follow-up 16 January 2026. Covers the chat-assistant era broadly; predates widespread agentic tools.
- **Domain:** 
> General knowledge work (US desk workers). Code 'without context' is named as one example form but software engineering is not analysed separately.
- **Agentic vs assistant:** 
> Generative AI tools in general (chat assistants producing slides, reports, summaries, code). No distinction for agents.
- **Unit of analysis:** 
> Individual respondents reporting on work received from and sent to colleagues (dyadic, peer-to-peer). Cost figures extrapolated to a 10,000-person firm. No team-level outcome measured.
- **Measurement type:** Self-report survey.
- **Time horizon:** Recall window of the past month for receiving workslop; no before/after adoption timing.

### Individual effect

- **Individual speed finding:** 
> Not measured. The source implies senders save effort by offloading it, but gives no figure for sender speed. Recipients estimate 15.4% of the work they receive is workslop (self-report).

### Team effect

- **Team or org finding:** 
> No measured team throughput. Organisation-level cost is an extrapolation: '$186 per month per employee' and 'over $9 million in lost productivity every year' for a 10,000-person organisation. Method for the cost model not published. 40% of respondents say they received workslop in the past month; managers more exposed (54%) than individual contributors (38.5%). BetterUp describes team-level effects qualitatively: teams 'waste cycles, duplicate effort, and lose trust'.
- **Collaboration change:** 
> Relational damage after receiving workslop (self-report): 'about half' saw the sender as less creative, capable and reliable; 42% as less trustworthy; nearly one in three less likely to want to work with that person again. Emotional reactions: annoyed 54%, frustrated 46%, confused 38%, offended 22%.
- **Quality signal:** 
> Workslop is defined by quality: 'AI-generated content that looks good, but lacks substance.' 15.4% of received work estimated to be workslop. 53% admit at least some of what they send may be workslop. Trust in senders falls (42% see them as less trustworthy).

### Mechanism

- **Cost bearer:** 
> Recipients: peers most often, then managers (who report more exposure, 54%). The sender bears reputational cost (lost trust, less willingness to collaborate).

### Caveats

- **Counter evidence:** 
> Nothing measures team speed, so it cannot show teams getting slower. 60% of respondents did not report receiving workslop in the past month, and recipients put workslop at about 15% of received work, so most AI-assisted work passed along is not reported as slop.
- **Figure provenance:** 
> 40%, 2 hrs, $186, $9M, 1,150, September 2025: BetterUp landing page. 1,004, 53%, 54%/38.5%, 15.4%, 1h51m, 40/19/16 flows, 42%, emotions: BetterUp blog 29 Sept 2025. 41% recall and 'stretched too thin': search snippets of the January 2026 HBR article. Pilot 75%/95%: search snippet of Fortune coverage. HBR dates and authors: hbr.org pages.

### Essay use

- **Exact quotes:** 
> BetterUp landing page: 'Workslop is AI-generated content that looks good, but lacks substance.' BetterUp blog (29 Sept 2025): 'More than half (53%) admit that at least some of the work they themselves send may be workslop.' Same: 'Our September 2025 survey of 1,004 full-time U.S. desk workers.' Landing page footnote: 'online survey of 1,150 full-time U.S. desk workers conducted in September 2025 by BetterUp in partnership with the Stanford Social Media Lab.'
- **Usable claim:** 
> In a September 2025 BetterUp and Stanford Social Media Lab survey of US desk workers, 40% said they had received AI 'workslop' in the past month, and recipients reported spending close to two hours dealing with each instance. About four in ten said they then saw the sender as less trustworthy, and just over half admitted sending some themselves.
- **Do not use:** 
> Do not attribute the 53% to a January 2026 follow-up: BetterUp published it in September 2025 from the original survey. Do not present $186/month or $9M/year as measured; they are an undisclosed extrapolation. Do not state sample as exactly 1,150 without noting BetterUp also says 1,004. Do not claim the survey measured team speed.
- **Overlap with existing essays:** 
> No published site essay cites this source (grep of src/ for the term found nothing). It was researched before for the spec-kit-documentation-sprawl topic (research/spec-kit-documentation-sprawl/results/Workslop_...json) but not used in Who Owns the Review Queue?, Would Anyone Notice If We Stopped?, Overseeing Agents Is the Tiring Part or The First Rung.

### Fields with unverified values (those values omitted above)

- high_performer_contrast
- leader_actions
- limitations_stated
- mechanism
- sample_and_method
- verification_status
- work_redistribution

## ActivTrak 2026 State of the Workplace

### Source

- **Citation:** 
> ActivTrak Productivity Lab (2026, 11 March). 2026 State of the Workplace. Blog summary by Sarah Altemus: https://www.activtrak.com/blog/2026-state-of-the-workplace/ ; press release 'ActivTrak Productivity Lab Analyzes 443M Hours of Work Activity, Revealing AI Is Accelerating Work, Not Replacing It', Austin, Texas: https://www.activtrak.com/news/state-of-the-workplace-ai-accelerating-work ; full report: https://www.activtrak.com/resources/state-of-the-workplace/ (gated).
- **Source tier:** Vendor or company research (product telemetry). Not peer-reviewed.
- **Access status:** 
> Blog summary and press release fully read. Full report is gated and was not read, so methods beyond the summaries are unknown.
- **Sponsor and incentive:** 
> ActivTrak sells workforce analytics and employee activity monitoring software. A finding that AI changes work in ways leaders cannot see without measurement supports its pitch; the press release says 'The challenge leaders now face is closing the AI measurement gap'.
- **Sample and method:** 
> Desktop activity telemetry from ActivTrak customers: 443 million work hours across 1,111 organisations and 163,638 employees, 23+ industries, three years (2023-2025). AI comparison uses 'an analytical subset of 376 companies and 10,584 users', comparing activity 180 days before and after each user's AI adoption. No control group described for the email/chat figures; how adoption date was defined, and any adjustment for seasonality or role change, not stated. A separate focus-time comparison uses non-users as a reference, selection undescribed. Location findings use 401 companies and 130,177 employees.
- **Date and recency:** 
> Published 11 March 2026; data through 2025, three-year window from 2023. Covers mostly chat-assistant era; agents not distinguished.
- **Domain:** General knowledge work (desk workers across 23+ industries), not software-specific.
- **Agentic vs assistant:** AI tools in general as detected by app/site usage; no split between assistants, copilots and agents.
- **Unit of analysis:** 
> Individual user (before/after subset); workforce-wide aggregates for focus, workday length and weekend figures.
- **Measurement type:** Telemetry, observational before/after with no control group.
- **Time horizon:** 180 days after each user's AI adoption for the subset; three-year trend for aggregates.

### Individual effect

- **Individual speed finding:** 
> No direct speed measure. Time in AI tools rose eightfold; productive hours rose 5% while the average workday shrank from 8h53m (2023) to 8h44m (2025), about 2%. Press release: AI is 'increasing the speed and density of how work happens' (interpretation). Employees spending 7-10% of hours in AI tools had a 95% productivity rate, but only 3% sit in that band.
- **Work redistribution:** 
> After adoption, time in email rose 104%, chat and messaging 145%, business management tools 94%; time across work applications rose 27% to 346% and no category fell. Weekend work: Saturday productive hours +46%, Sunday +58% over three years ('weekend work increased more than 40%'), not tied to AI users specifically. Note these are time measures, not message counts.

### Team effect

- **Team or org finding:** 
> No team throughput measure. Workforce-wide: focus efficiency fell to 60%, 'a three-year low'; average focus session 13m07s, down 9% since 2023; collaboration time up 34%; multitasking up 12%; tools per organisation from 2 (2023) to 7 (2025). AI users' daily focus time fell 9% (23 minutes) versus 'virtually no change for non-users'.
- **Collaboration change:** 
> Time in collaboration rose 34% (workforce-wide); among AI adopters email time +104% and chat/messaging time +145% in 180 days. No split between task and social messaging, and no measure of conversation quality.
- **Quality signal:** 
> None on output quality. Fragmentation signals only: shorter focus sessions, more multitasking, more tools.

### Mechanism

- **Mechanism:** 
> Speculated by vendor: AI 'isn't reducing work, it's increasing the speed and density of how work happens'. The data show more time in communication tools and less focus after adoption, but the design cannot show AI caused it. No mechanism linking individual speed to team outcomes is tested.
- **Cost bearer:** 
> The adopting workers themselves (less focus, weekend hours) per the vendor reading; recipients of extra email and chat implied but not measured.

### Leader levers

- **High performer contrast:** 
> Users spending 7-10% of hours in AI tools had a 95% productivity rate (ActivTrak's own metric); only 3% of employees are in that band. 'Most organizations have adoption. Very few have optimized it.'

### Caveats

- **Limitations stated:** 
> Only a sample note: 'Work location findings use a location-tagged subset of 401 companies and 130,177 employees.' No stated limits on the before/after design.
- **Counter evidence:** 
> Workday got about 2% shorter and productive hours rose 5%, which does not fit a simple 'more work, slower' story. Usage retention of 92% suggests workers keep finding AI useful. Before/after rises could reflect onboarding, seasonality or role changes rather than AI.
- **Figure provenance:** 
> All figures from ActivTrak blog (11 March 2026) and ActivTrak press release (11 March 2026). 376-company count, 23-minute focus decline and non-user comparison from the press release; Saturday/Sunday split and 13m07s session from the blog. Coverage (Fortune, TechRadar, Inc.) seen only as search titles.

### Essay use

- **Exact quotes:** 
> Press release (Gabriela Mauch, Chief Customer Officer): 'What our data shows is that AI isn't reducing work, it's increasing the speed and density of how work happens.' Press release: 'AI users' daily focus time declined 9%, compared to virtually no change for non-users.' Press release: 'Workday shrank 2% (8h 53m → 8h 44m).' Blog: 'Most organizations have adoption. Very few have optimized it.'
- **Usable claim:** 
> ActivTrak's telemetry on about 10,600 workers found that in the six months after they started using AI, time spent on email roughly doubled and time on chat more than doubled, compared with the six months before. It is a before-and-after comparison by a monitoring-software vendor, without a control group.
- **Do not use:** 
> Do not say AI 'doubled messages' or message counts: the figures measure time in email/chat apps. Do not attribute the weekend increase or the 2% shorter workday to AI users; the vendor reports them workforce-wide. Do not present the before/after rise as causal.
- **Overlap with existing essays:** 
> No site essay cites ActivTrak (grep of src/ and research/ found nothing). It is linked in Friedman's HBR piece, recorded in results/HBR_Friedman_AI_Makes_Individuals_Faster_but_Teams_Slower.json.

### Fields with unverified values (those values omitted above)

- leader_actions
- verification_status

## Miro State of Intelligent Collaboration and Acceleration Drift

### Source

- **Citation:** 
> Miro Research (2026, November; page metadata 2 December 2026). The State of Intelligent Collaboration. https://miro.com/research/state-of-intelligent-collaboration/ ; landing page https://miro.com/resources/the-state-of-intelligent-collaboration/. Related opinion piece: Pavlotsky, G. (2026, 23 June). Acceleration Drift: Why your people are faster and your company isn't. Miro blog. https://miro.com/blog/acceleration-drift-why-your-people-are-faster-and-your-company-isnt/
- **Source tier:** 
> Vendor or company research (self-report survey) plus a vendor executive's opinion essay. Not peer-reviewed.
- **Access status:** 
> Report web page read, but its charts (Figures 2-7 and Appendix B demographics) did not load. Landing page read (73/60/52 figures). Acceleration drift blog fully read. English press release not opened; a Chinese reprint seen as search snippet only.
- **Sponsor and incentive:** 
> Miro sells a collaborative canvas and is positioning an 'AI workhub'. The report recommends consolidating tools 'around a shared AI workspace' and asks about interest in AI workhubs and multiplayer canvases, which is Miro's product.
- **Sample and method:** 
> Online survey of 9,502 ('9,500+') leaders and employees in product development, IT, operations and other functions, North America, Latin America, Europe and Asia-Pacific. Fielded September-October 2026 by Miro Research; 'Respondents were offered a small incentive'. Panel source, weighting and country breakdown not visible.
- **Domain:** General knowledge work, weighted to product development, IT and operations.
- **Agentic vs assistant:** 
> Covers the range: respondents placed on a scale of information assistance 28%, task assistance 36%, delegation 19%, semi-autonomous 14%, fully autonomous 3%.
- **Unit of analysis:** 
> Individual respondents' perceptions of individual output, collaboration and organisational decision-making.
- **Measurement type:** Self-report survey; blog is argument.
- **Time horizon:** Not tied to adoption date; some items ask about the past 12 months (context switching).

### Individual effect

- **Individual speed finding:** 
> Self-reported: 73% say speed of output has increased; 56% say quality has improved; 83% agree AI has made individuals more productive and capable.
- **Work redistribution:** 
> 59% report more AI-generated outputs; 55% note an increase in 'AI slop'; 44% report more context switching in the past 12 months; 45% point to longer review and feedback cycles.

### Team effect

- **Team or org finding:** 
> Self-reported: 60% have not seen AI improve collaboration and 52% have not seen it improve decision-making (landing page); report text says 'most did not see an improvement in decision-making or collaboration'. 47% cite slow decision-making; 44% have seen decisions made without all relevant context; half say their organisation struggles with information silos; over two in five cite technology silos; 40% of leaders rate their visibility into AI adoption as poor or non-existent.
- **Collaboration change:** 
> 69% say most AI-assisted work happens in private sessions rather than shared spaces. Nearly one third say social connection with colleagues is decreasing; one in five find work lonely; 44% worry about a less collaborative culture; 60% name blurring role boundaries as top concern.
- **Quality signal:** 
> Quality gains lag speed (56% vs 73%); 55% report more AI slop; 45% longer review and feedback cycles.

### Mechanism

- **Mechanism:** 
> Argued, not tested: individual gains 'stay trapped in private sessions', so teams decide on incomplete shared context. The 'acceleration drift' blog (Pavlotsky) argues 'The faster individuals move with AI, the further apart they drift before anyone notices', using a pilot's 1-in-60 rule as metaphor; it cites METR, Faros review-time figures and an executive survey, not Miro data. Speculated.
- **Cost bearer:** 
> Reviewers (longer review and feedback cycles), decision-makers (decisions without full context), and colleagues (more AI output and slop to process). Inferred from survey items; no cost measured.

### Leader levers

- **Leader actions:** 
> Report recommendations: 'Prioritize team impact and alignment as the real measure of AI success'; 'Make shared workflows, not personal tool preferences, the unit of AI adoption'; build in visibility and governance by default; invest in the people side; consolidate tools around a shared AI workspace. Blog: 'Workflows, not individuals, are the correct unit of transformation', redesign from the top down, cut handoffs.

### Caveats

- **Limitations stated:** 
> None stated on the pages read. Incentivised online panel; charts with regional and demographic breakdowns did not load.
- **Counter evidence:** 
> 83% say AI made individuals more productive, 56% report better quality; 40% do report better collaboration and 48% better decision-making (the complements of 60% and 52%). Leaders expect team gains (54% expect improved individual and team productivity).
- **Figure provenance:** 
> 73/60/52 and 9,500+: Miro landing page (primary). Other report figures and 9,502, fielding dates: Miro research web page (primary). Acceleration drift definition: Miro blog 23 June 2026 (primary). 3 November press release date: Chinese reprint via search snippet.

### Essay use

- **Exact quotes:** 
> Report: '73% of respondents report that speed of output has increased'. Report: '...but most did not see an improvement in decision-making or collaboration'. Report: '69% of survey respondents said most AI-assisted work happens in private sessions rather than shared spaces.' Report, recommendation 1: 'Individual gains are real, but they stay trapped in private sessions.' Blog (Pavlotsky): 'The faster individuals move with AI, the further apart they drift before anyone notices.' Blog: 'Workflows, not individuals, are the correct unit of transformation.'
- **Usable claim:** 
> In Miro's autumn 2026 survey of more than 9,500 leaders and employees, 73% said AI had made their output faster, but 60% had not seen it improve collaboration and 52% had not seen it improve decision-making. Miro, which sells a shared workspace, reads this as gains staying in private AI sessions; a Miro executive calls the pattern 'acceleration drift'.
- **Do not use:** 
> Do not present 'acceleration drift' as a finding of the survey: it comes from a June 2026 opinion blog that predates the survey and uses no Miro data. Do not call the survey independent research. Do not report 60%/52% as 'saw collaboration get worse'; they did not see improvement.
- **Overlap with existing essays:** 
> No site essay cites Miro's report or 'acceleration drift' (grep of src/ and research/ found nothing).

### Fields with unverified values (those values omitted above)

- date_and_recency
- high_performer_contrast
- verification_status

## Figge Anderson and Lewis AI-Human Learning Systems

### Source

- **Citation:** 
> Figge, P. (University of Passau), Anderson, E. (University of Texas at Austin, McCombs) and Lewis, K. (University of California, Santa Barbara). 'AI-human learning systems: Investigating the strategic role of AI for organizational learning.' Strategic Organization 24(2), 307-342. Published online 9 December 2025; print issue May 2026. DOI 10.1177/14761270251385860 (metadata confirmed via Crossref API). Press coverage: Parker, S. 'AI: Not Always a Team Player.' McCombs News, 31 July 2026, https://news.mccombs.utexas.edu/research/ai-not-always-a-team-player/ . Follow-up: 'Workers Better and Organizations Worse', McCombs News, 2 September 2026, https://news.mccombs.utexas.edu/?p=26539 .
- **Source tier:** 
> Peer-reviewed journal article (Strategic Organization, SAGE). Figures known only via a university press release (McCombs News), which is the university's own promotional outlet.
- **Access status:** 
> Abstract and bibliographic metadata read (Crossref). Full paper paywalled: journals.sagepub.com returned HTTP 403 and no open copy was found. The McCombs release of 31 July 2026 was opened and the quoted sentences checked. The 2 September 2026 McCombs follow-up was read only as a tool summary. All numeric results are therefore press-release only.
- **Domain:** 
> General organisational learning for interdependent knowledge work; the release says the model builds on earlier research with software engineering teams.
- **Unit of analysis:** 
> Simulated team / organisational learning system (individual, collective and AI knowledge stocks). Productivity figures are team-level simulation outputs.
- **Measurement type:** Simulation (system dynamics model). Not field data, not a trial.
- **Time horizon:** 
> Simulated five years. Per the release, AI-driven gains peak and then decline 'after only six months'; three years later productivity is three times the initial level.

### Team effect

- **Collaboration change:** 
> Modelled, not measured: as members specialise deeply, shared understanding ('a stock of collective knowledge') erodes and communication breaks down. No counts of meetings or interactions.

### Mechanism

- **Mechanism:** 
> Eroding shared understanding through specialisation. Shown within the model (a simulation result, not an empirical observation): AI accelerates individual specialisation, collective knowledge falls, and since individual learning depends on that collective stock, system performance declines. Release: 'communication can break down when people hone deep specialties in different areas.' Real-world occurrence is speculated, not shown.
- **Cost bearer:** 
> The team as a whole, through lost collective knowledge; individuals also lose learning speed per Anderson's quote. Not otherwise specified.

### Leader levers

- **High performer contrast:** Not addressed; the study does not compare real teams.

### Caveats

- **Counter evidence:** 
> In the simulation AI still leaves the team about three times more productive than without it after three years; the net effect is positive, only well below the peak. The initial 12.5x gain is itself a large team-level benefit.
- **Figure provenance:** 
> 12.5x, 'after only six months', 'three times what it had been initially', '75% from its peak', five-year horizon, 'three or four people each managing three or four AI agents': all seen only in the McCombs press release of 31 July 2026. Bibliographic data: Crossref. No figure was seen in the paper itself.

### Essay use

- **Exact quotes:** 
> Abstract (Crossref): 'Much attention has been devoted to the effects of artificial intelligence on individual performance for isolated tasks.' / 'we need to better understand how artificial intelligence-enabled technology affects work that is interdependent and completed by multiple persons in collaboration.' / 'Using the methodology of system dynamics, we model individual, collective, and artificial intelligence learning processes and their effects on performance over time.' McCombs release (31 July 2026): 'Under a typical set of parameters, the simulations found:' / 'Teams increased their productivity by a factor of 12.5' / 'But performance declined after only six months.' / 'Three years later, team productivity was only three times what it had been initially' followed by 'a fall of 75% from its peak.' / 'But communication can break down when people hone deep specialties in different areas.' / Anderson: 'Without a stock of collective knowledge, individual learning slows, which reduces the overall performance of the system.' / Anderson: 'Individual team members become so specialized that after a while, they have trouble poking their heads above the weeds' / 'Teams might spend more time in meetings.' / 'Or duties might be shuffled periodically to get people out of specialty rabbit holes.'
- **Usable claim:** 
> A system dynamics simulation published in Strategic Organization (Figge, Anderson and Lewis) modelled AI in team learning. Under the authors' typical parameters, as reported by UT Austin's business school, AI first lifted simulated team productivity sharply, then gains fell back as people specialised and shared understanding eroded, ending about 75% below the peak though still above the starting point. It is a model, not a measurement of real teams. The authors suggest more time together and rotating duties as possible counterweights.
- **Do not use:** 
> Do not present the 12.5x or 75% as observed in real companies, or as figures read in the paper (press release only). Do not say productivity fell below pre-AI levels; the release says it ended three times higher. Do not date the paper July 2026 (online December 2025, issue May 2026). Do not call it agent-based modelling; the abstract says system dynamics. Do not present the meetings or rotation ideas as tested fixes.
- **Overlap with existing essays:** 
> Not cited in any essay under src/content/essays (grep for Figge and McCombs found nothing), including Who Owns the Review Queue?, Would Anyone Notice If We Stopped?, Overseeing Agents Is the Tiring Part and The First Rung.

### Fields with unverified values (those values omitted above)

- agentic_vs_assistant
- date_and_recency
- individual_speed_finding
- leader_actions
- limitations_stated
- quality_signal
- sample_and_method
- sponsor_and_incentive
- team_or_org_finding
- verification_status
- work_redistribution

## Background Theory of Constraints Little's law Amdahl's law Brooks's law

### Source

- **Source tier:** 
> Background theory. Little (1961, 2011): peer-reviewed operations research. Amdahl (1967): conference paper. Brooks (1975): practitioner book by an IBM System/360 and OS/360 manager. TOC: management book plus a TOC Institute practitioner summary. Atlassian: vendor blog post.
- **Access status:** 
> Little 2011: fully read (PDF text extracted). Little 1961: metadata only. Amdahl 1967: fully read (2007 reprint). Brooks chapter 2: fully read (1975 edition scan). TOC Institute Five Focusing Steps page: read via summarising tool with exact quotes extracted. The Goal: not opened. Atlassian post: read via summarising tool, short quotes extracted.
- **Sponsor and incentive:** 
> Little, Amdahl, Brooks: no commercial interest in the AI argument (Amdahl was at IBM arguing for single fast processors over multiprocessor arrays, a position in an industry debate of the time). TOC Institute sells TOC training and consulting. Atlassian sells Jira, Rovo Dev and other AI-enabled developer tools, so a 'fix the workflow, not just the coding step' message fits its products.
- **Sample and method:** 
> Mostly argument and theorem, not samples. Little: mathematical proof (1961) and review of applications (2011). Amdahl: argument from 'about ten years' of observed production runs where housekeeping was 40% of executed instructions. Brooks: argument from managing large software projects, with a worked example of adding two people to a late three-person project. TOC: management theory. Atlassian: argument with illustrative arithmetic; work-split percentages have no stated source.
- **Date and recency:** 
> 1961 / 2011 (Little), 1967 (Amdahl), 1975 (Brooks), 1984 (The Goal, not opened), TOC Institute page (c) 2021, Atlassian 3 April 2026. All predate agentic tools except the Atlassian post.
- **Domain:** 
> Little and TOC: operations and manufacturing, applied generally. Amdahl: computer architecture. Brooks: software engineering. Atlassian: software engineering and knowledge work with AI.
- **Unit of analysis:** System or workflow (TOC, Little, Amdahl); project team (Brooks).
- **Measurement type:** 
> Argument and mathematical theorem. Amdahl cites an empirical observation (40% housekeeping); Brooks gives a worked example.
- **Time horizon:** 
> Not applicable. Little's law is about long-run averages, though the 2011 paper also states a finite-interval version that holds under nonstationary conditions.

### Individual effect

- **Individual speed finding:** 
> Not applicable as data. Atlassian's illustration: if individual work is about 20% of the lifecycle, making it 'effectively instant' lifts throughput 'only about 1.25x'; its table gives 1.11x (20% share, 2x faster), 1.22x (20%, 10x) and 1.82x (50%, 10x). These match Amdahl's formula 1/((1-p)+p/s).
- **Work redistribution:** 
> Atlassian argues that AI's faster pace spills into the steps that still run at human speed, such as reviews and approvals, creating queues, context switching and rework. Argument, not measured.

### Team effect

- **Team or org finding:** 
> TOC: 'The output of the constraint governs or restricts the output of the organization as a whole'; improving any other step does not raise system output. Amdahl: a sequential fraction caps total speed-up regardless of how fast the rest runs; with 40% sequential housekeeping, an 'upper limit on throughput of five to seven times the sequential processing rate'. Little (Hopp and Spearman notation, as given in Little 2011): TH = WIP/CT, so any increase in output needs more work in process or shorter cycle time 'unless some change is made in the manufacturing process itself'; read the other way, more work in process at the same throughput means longer lead time. Brooks: adding people raises training and communication effort (n(n-1)/2 pairwise channels), which 'may fully counteract' the gain from dividing the work.
- **Collaboration change:** 
> Brooks: pairwise intercommunication effort grows as n(n-1)/2; 'Three workers require three times as much pairwise intercommunication as two; four require six times as much as two.' Group conferences make it worse.
- **Quality signal:** 
> Brooks: the 'regenerative disaster will yield a poorer product, later'. Atlassian: rework and cognitive overload downstream (argument). Others not applicable.

### Mechanism

- **Mechanism:** 
> Speeding up a non-constraint does not speed up the system (TOC, Amdahl): shown as a theorem/identity for Amdahl, a management principle for TOC. Extra work released into a system without more capacity raises work in process and so lead time (Little's law identity, applied). More people or more parallel workers add coordination cost (Brooks, argued from experience). AI-specific application (Atlassian): AI speeds work 'in areas that were never the real bottleneck', and the extra volume queues at human-paced review and approval; speculated, not measured.
- **Cost bearer:** 
> Whoever runs the constraint step: per Atlassian, reviewers, approvers and decision-makers. Per Brooks, experienced team members who must train newcomers.

### Leader levers

- **High performer contrast:** Not applicable; these are theories, not comparisons of teams.
- **Leader actions:** 
> TOC five focusing steps: identify the constraint; exploit it ('Maximize the utilization and productivity of the constraint (NOT utilization and productivity of non-constraints)'); subordinate everything else ('avoid producing more than the constraint can handle'); elevate it; prevent inertia. Atlassian (vendor advice): measure how time splits between individual and collaborative work, track queues, turnaround, context switches and rework, have 'Fewer, clearer decision makers for common work types', build risk-tiered automated validation, and use AI to support reviewers. Brooks: rescheduling or trimming the task rather than adding people to a late project.

### Caveats

- **Limitations stated:** 
> Brooks calls his law 'Oversimplifying outrageously'. Little 2011: queuing theory concerns long-run averages; he also notes that in practice 'we are in the measurement business, not the forecasting business'. Amdahl 1967 has no equation (per the 2007 reprint's editors); the formula is a later formalisation. Atlassian's work-split percentages are illustrative with no source.
- **Counter evidence:** 
> Amdahl's 1967 argument against parallelism was later qualified by Gustafson (1988) for scaled problems; the 2007 reprint's commentary notes 'Scaled problems reduce the sequential component and the coordination overhead to a negligible level'. Brooks's law applies to tasks needing communication; Brooks says perfectly partitionable tasks (reaping wheat) scale with people. Little's law is an identity, so it says nothing about which variable changes; output can rise if cycle time falls.
- **Figure provenance:** 
> 40% housekeeping, five-to-seven-times limit: Amdahl 1967 text (reprint). n(n-1)/2, 'three times / six times': Brooks 1975 ch. 2. 1.25x, 1.11x, 1.22x, 1.82x: Atlassian post via summarising fetch; arithmetic re-checked against Amdahl's formula. 25% sequential and 10% coordination overhead: Rattner's 2007 commentary in the reprint, not Amdahl's text.

### Essay use

- **Exact quotes:** 
> Amdahl 1967, p. 483 (reprint): 'The nature of this overhead appears to be sequential so that it is unlikely to be amenable to parallel processing techniques. Overhead alone would then place an upper limit on throughput of five to seven times the sequential processing rate, even if the housekeeping were done in a separate processor.' Reprint editors' note: 'Interestingly, it has no equations and only a single figure.' Little 2011, section 4.2: 'any increase in output requires either an increase in work-in-process inventory or a reduction in cycle time or both, unless some change is made in the manufacturing process itself.' Little 2011: 'LL.1 holds under nonstationary conditions.' Brooks 1975, ch. 2, p. 25: 'Oversimplifying outrageously, we state Brooks's Law: Adding manpower to a late software project makes it later.' Brooks, ch. 2: 'If each part of the task must be separately coordinated with each other part, the effort increases as n(n-1)/2.' Brooks, ch. 2: 'Men and months are interchangeable commodities only when a task can be partitioned among many workers with no communication among them.' Brooks, ch. 2: 'The bearing of a child takes nine months, no matter how many women are assigned.' TOC Institute: 'The output of the constraint governs or restricts the output of the organization as a whole.' TOC Institute: 'Strengthening any link of a chain (apart from the weakest) is a waste of time and energy.' Atlassian (Bordallo, 2026): 'AI often speeds up work in areas that were never the real bottleneck.' Atlassian: 'Even if individual work went from slow to effectively instant, overall throughput would still rise by only about 1.25x.'
- **Usable claim:** 
> Making one step faster only speeds the whole if that step was the constraint (Goldratt; Amdahl showed in 1967 that a sequential share caps total speed-up). If AI lets people start more work than review and release can absorb, Little's law means work in process grows and lead time stretches unless throughput rises. Brooks's 1975 point that coordination effort grows with every extra pair of people working together applies when more parallel streams need joining up. Atlassian has applied Amdahl's law to AI directly: if hands-on work is a fifth of the lifecycle, making it instant gives about a 1.25x gain.
- **Do not use:** 
> Do not quote Amdahl's formula as appearing in the 1967 paper (it has no equations). Do not attribute the 25% sequential / 10% overhead figures to Amdahl (they are Rattner's 2007 commentary). Do not present Atlassian's 20/50/70-90% work splits as measured. Do not claim Little's law shows causation. Do not quote The Goal, which was not opened.
- **Overlap with existing essays:** 
> Who Owns the Review Queue? already uses Goldratt's five focusing steps (TOC Institute page) and frames review as the constraint. No site essay found citing Little's law, Amdahl's law or Brooks's law (grep of src/content).

### Fields with unverified values (those values omitted above)

- agentic_vs_assistant
- citation
- verification_status
