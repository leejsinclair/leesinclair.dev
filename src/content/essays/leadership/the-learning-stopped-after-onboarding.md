---
title: "The Learning Stopped After Onboarding"
date: 2026-12-12
dek: "Good onboarding material does not replace the learning developers used to get from writing the code. When agents do the writing, make people explain their changes, write the explanations, retrieve what they know, and practise without the agent on a schedule, without penalty."
tldr:
  summary: "Developers used to learn a product by building it. Once agents write most of the code, that learning has to be arranged on purpose. Small studies suggest people understand AI-assisted code less well than code they write themselves, and the remedies with the best evidence (explaining, teaching and testing yourself) are measured mostly in students. Make authors explain agent-written changes, have people write the decision records and explanation pages, bring quizzes back on a schedule, use incidents and customers as classrooms, and plan unassisted practice the way aviation does."
  points:
    - "In a randomised trial of 52 developers learning a new library, those with AI help scored 15.4 percentage points lower on a quiz afterwards (4.15 of 27 points), with the biggest gap on debugging. In small groups, those who asked the AI for explanations scored far higher than those who delegated."
    - "Explaining and teaching have the strongest evidence: a meta-analysis of 28 studies found that preparing to teach helped learning, and actually teaching helped more. The studies are mostly of students, not engineers."
    - "A novice experiment found that making people explain AI code before using it cut failure on a later unassisted task from 77% to 39%. It added a median of 14 minutes to a 90-minute build, and hand coders did at least as well."
    - "Aviation guidance from EASA and IATA tells airlines to plan manual flying when workload allows, and IATA says to monitor it without punishment. Software teams can schedule unassisted practice the same way."
references:
  - "Naur, P. (1985). Programming as Theory Building. Microprocessing and Microprogramming, 15(5), 253-261. Sections 1, 2, 4 and 6 read."
  - "Storey, M.-A. (2026). From Technical Debt to Cognitive and Intent Debt: Rethinking Software Health in the Age of AI. arXiv:2603.22106 (v4, 6 April 2026). Position paper, read in full."
  - "Shen, J. H., & Tamkin, A. (2026). How AI Impacts Skill Formation. arXiv:2601.20245 (v3, 23 November 2026). Read in full. Version 3 corrected the headline gap from 17% to 15.4%. Anthropic's blog post of 29 January 2026 still gives the earlier figures."
  - "Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakci, Ö., & Mariman, R. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. PNAS, 122(26). Full text read on PMC."
  - "Oertel, J., Klünder, J., & Hebig, R. (2026). The Comprehension Gap in LLM-Assisted Software Development: An Experiment. arXiv:2611.24216. Preprint, read in full."
  - "Sankaranarayanan, S. (2026). Mitigating 'Epistemic Debt' in Generative AI-Scaffolded Novice Programming using Metacognitive Scripts. arXiv:2602.20206 (v2). Preprint, read in full. The header names ACM Learning at Scale 2026 but the DOI is a placeholder, so acceptance is not confirmed."
  - "Bacchelli, A., & Bird, C. (2013). Expectations, Outcomes, and Challenges of Modern Code Review. ICSE 2013, 712-721. Read in full."
  - "Sadowski, C., Söderberg, E., Church, L., Sipko, M., & Bacchelli, A. (2018). Modern Code Review: A Case Study at Google. ICSE-SEIP 2018. Read in full."
  - "Willison, S. (2025, March 19). Not all AI-assisted programming is vibe coding (but vibe coding rocks). simonwillison.net."
  - "Willison, S. (2026, May 6). Vibe coding and agentic engineering are getting closer than I'd like. simonwillison.net."
  - "Kobayashi, K. (2019). Learning by Preparing-to-Teach and Teaching: A Meta-Analysis. Japanese Psychological Research, 61(3), 192-203. Abstract read."
  - "Fiorella, L. (2023). Learning by Teaching. In Overson, C. E., Hakala, C. M., Kordonowy, L. L., & Benassi, V. A. (Eds.), In Their Own Words. Division 2, American Psychological Association. Read in full."
  - "Nygard, M. (2011, November 15). Documenting Architecture Decisions. Cognitect blog. Read in full."
  - "Kara, Z. B., İsmail, A., Ateş, E., Tamcı, İ. N., İyigün, Z., Aslangül, S. Ş., Devran, Ö., Uçar, B. M., & Tüzün, E. (2026). LACY: Simulating Expert Mentoring for Software Onboarding with Code Tours. arXiv:2603.25391. Accepted at ACM FSE 2026 Industry Track. Read in full."
  - "Roediger, H. L., & Karpicke, J. D. (2006). Test-Enhanced Learning: Taking Memory Tests Improves Long-Term Retention. Psychological Science, 17(3), 249-255. Read in full."
  - "Bjork, E. L., & Bjork, R. A. (2011). Making things hard on yourself, but in a good way: Creating desirable difficulties to enhance learning. In Psychology and the Real World. Read in full."
  - "Beyer, B., Jones, C., Petoff, J., & Murphy, N. R. (Eds.) (2016). Site Reliability Engineering, chapter 28: Accelerating SREs to On-Call and Beyond (A. Widdowson). O'Reilly. Read at sre.google."
  - "Allspaw, J., Evans, M., & Schauenberg, D. (2016). Debriefing Facilitation Guide. Etsy. Quoted sections read."
  - "Vanagas, I. (2024, August 29). Doing support makes you a better engineer. PostHog."
  - "European Union Aviation Safety Agency. (2025, June 23). Safety Information Bulletin 2013-05R1: Manual Flight Training and Operations. Read in full."
  - "International Air Transport Association. (2020). Aircraft Handling and Manual Flying Skills. Summary, recommendations, conclusion and survey responses read. Survey of 5,650 respondents."
  - "Budzyń, K., Romańczyk, M., Kitala, D., et al. (2025). Endoscopist deskilling after exposure to artificial intelligence in colonoscopy: a multicenter observational study. The Lancet Gastroenterology & Hepatology, 10(10), 896-903. Accepted manuscript read in full."
  - "Avelino, G., Passos, L., Hora, A., & Valente, M. T. (2016). A Novel Approach for Estimating Truck Factors. ICPC 2016. Abstract read."
  - "Jabrayilzade, E., Evtikhiev, M., Tüzün, E., & Kovalenko, V. (2022). Bus Factor in Practice. ICSE SEIP 2022. arXiv:2202.01523. Abstract read."
  - "Cury, O., & Avelino, G. (2025). The Impact of Generative AI on Code Expertise Models: An Exploratory Study. arXiv:2507.08160. Read in full."
---

Developers used to learn a product by building it. Once agents write most of the code, that learning stops happening by itself, and good onboarding material does not bring it back. Make the authors of agent-written changes explain them in their own words. Have people, not agents, write the decision records and explanation pages. Bring the onboarding quizzes back on a schedule. Treat incidents and customer contact as classrooms. Plan unassisted practice the way aviation plans manual flying, and keep the results out of performance reviews.

I am writing this because it is my problem. Our onboarding is good: reference pages, tutorials with videos and quizzes, how-to guides and explanations. New developers get through it well. The trouble starts afterwards. They no longer learn the product by writing code, because an agent writes most of it, and nothing has taken the place of the learning that used to come with the work.

The [First Rung](/leadership/the-first-rung) dealt with juniors who are hired and learn less. This piece is about everyone, after onboarding ends.

## The code used to do the teaching

Peter Naur made the argument in 1985. Programming, he wrote, "properly should be regarded as an activity by which the programmers form or achieve a certain kind of insight, a theory, of the matters at hand", with "any documentation being an auxiliary, secondary product." In his compiler example, a second team had full documentation, annotated source and personal advice from the first team, and still proposed changes that ignored the design. The first team spotted them "instantly".

Naur's test of whether someone holds the theory is useful for a leader. Can they explain how the software relates to the world it serves, justify each part of it, and "respond constructively to any demand for a modification"? He thought rebuilding that theory "merely from the documentation" was "strictly impossible". A newcomer needs "to work in close contact with the programmers who already possess the theory."

That is an awkward thing to read with a good onboarding library open in another tab. Naur's point is that reading gets you part of the way, and the doing that used to finish the job is now the agent's.

Margaret-Anne Storey's 2026 position paper gives the problem names. Technical debt lives in the code. Cognitive debt is the "erosion of shared understanding across a team over time". Intent debt is the missing record of goals, constraints and rationale "that both humans and AI systems need".

Storey argues that generative AI "may reduce technical debt while simultaneously accelerating the accumulation of cognitive and intent debt." One of her warning signs fits my situation closely: onboarding that stays slow "despite documentation, because the documentation describes what the code does, not why".

## What the studies measure

The direct evidence is small and mostly points the same way.

In a randomised trial published by Anthropic researchers, 52 developers learned an unfamiliar Python library with or without an AI assistant. On a quiz afterwards the AI group scored 4.15 points lower out of 27, which the paper's corrected version puts at 15.4 percentage points. The biggest gap was on debugging, and the AI group was not significantly faster.

How people used the AI mattered. Small groups who generated code and then asked about it, or who asked conceptual questions, scored far higher than those who delegated or let the AI debug for them. Each pattern held between two and seven people, so this describes the participants and proves nothing about cause. The authors say their chat setup "should be a lower bound for cognitive offloading", since agentic tools need even less human involvement.

A field trial with nearly 1,000 secondary school students in Turkey found the same shape at scale. Unrestricted GPT-4 raised practice scores by 48% and cut later unassisted exam scores by 17%. A tutor version that gave hints instead of answers avoided the harm but produced no gain on the exam. Students with the unrestricted version "did not perceive that they performed worse or learned less".

A November 2026 preprint by Oertel, Klünder and Hebig compared code people wrote with code they generated. Thirty-five participants, professional developers among them, wrote some code themselves and some with an LLM chat. In their own code they found 11% more of the bugs the researchers had planted, and found them 20% faster. The authors say the effect was less pronounced for small tasks.

What these studies support is a reasonable worry: people who let an AI do the work understand less of the result, and some, like the students in Turkey, do not notice.

## Make people explain the change

Simon Willison wrote in 2025 that he "won't commit any code to my repository if I couldn't explain exactly what it does to somebody else." By May 2026 he wrote: "I'm not reviewing every line of code that they write anymore, even for my production level stuff." If line-by-line review is loosening even for someone who set that rule a year earlier, the author's explanation is what keeps a person connected to the change.

Knowledge transfer is a real but secondary reason for code review. In Bacchelli and Bird's Microsoft study, almost every interviewee mentioned learning, yet only 8% of 873 surveyed programmers ranked knowledge transfer as their first motivation. Google's engineers put education at the centre of review, and first-year developers get more than twice as many comments per change, and the authors read their data as support for the idea that review's educational effect "may pay off over time". My reading is that review teaches most when someone asks the author to explain the change.

The cheapest fix is a merge rule, lighter than a gate and meant for everyone. The author of an agent-written change explains, in their own words, what changed, why, what they rejected and what could break. For a risky change they walk a reviewer through the diff with the agent closed.

There is one controlled test of something close. Sankaranarayanan randomised 78 novice programmers into three groups: no AI, unrestricted AI, and AI behind an "Explanation Gate" that would not apply generated code until an LLM judge accepted the person's explanation of it. Afterwards each person had 30 minutes, with AI switched off, to fix a regression in their own code. Hand coders succeeded 69.2% of the time, the gated group 61.5%, and the unrestricted group 23.1%.

Across the 90-minute build the gate added a median of 14.2 minutes, and 62% of rejected explanations simply restated the code. The participants were novices in a single two-hour session, and the author suggests that for experienced developers the gate could be "purely extraneous load". I read this preprint as support for written explanations from everyone and, for newer people, a closer check before agent code merges. It is not a case for a hard gate on everyone.

## Let people write the explanations

This is the change I most want to make. Our explanation pages were written once, by a few people, and new starters read them. I want developers to keep writing them.

The research is clearest here, though it comes from classrooms. Kobayashi's 2019 meta-analysis of 28 studies found a small to medium benefit from preparing to teach and a larger one from preparing and then actually teaching. Logan Fiorella's review adds that teaching from memory works better than teaching from notes. Unless they are pushed to explain, people slip into what he calls "knowledge-telling", reciting instead of explaining.

In practice that means a rotating teach-back. Each month a developer explains one part of the product from memory, then records a new explanation video or rewrites the explanation page, with the existing quiz run before and after. The library stays current, and the person who rewrote it learns from doing so.

Decision records belong in the same place. Michael Nygard proposed them in 2011 because newcomers were left with "either blind acceptance or blind reversal" of decisions nobody had explained. Storey lists them among the remedies for intent debt, and warns that AI-generated documentation can substitute "the appearance of understanding for the real thing". The agent can flag a page that no longer matches the code. A person should write the why.

One small industry study points the same way. At Beko, a team compared code tours curated by experts, with AI help, against tours learners generated with AI alone, on a 30,000-line finance system. Learners scored 83% on a quiz after the expert-guided tours and 57% after the AI-only tours. That is two experts and five learners, with no statistical tests, so it is one case. It is also the only comparison I found of expert-curated and AI-only explanation on a real codebase, and the expert's curation won.

## Bring the quizzes back

Most onboarding quizzes are taken once and forgotten. The retrieval research says they work best when they come back. In Roediger and Karpicke's 2006 experiments, rereading beat testing at five minutes, but after a week the people who had been tested recalled 56% against 42%. In their second experiment, the group that only reread expected to remember the most and "actually performed the worst".

Elizabeth and Robert Bjork put the general point bluntly: "current performance can be a highly unreliable index of whether learning has occurred." Reading an agent's tidy diff is closer to rereading than to retrieval. Spacing the quizzes we already have costs little. So does refreshing questions when features change and linking wrong answers to the relevant explanation page.

## Use incidents and customers

Incidents and customer contact still force people to understand the product.

Google's SRE book describes shadow on-call shifts that give a newcomer "a front-row seat to the outage while it unfolds", reverse shadowing, where the experienced engineer watches while the newcomer leads, and "Wheel of Misfortune" role-plays of past outages. Etsy's debriefing guide sets two tests for success: did at least one person learn one thing that will affect how they work, and would at least half come to another debrief? Neither source measures learning. Both centre on diagnosis, and debugging is where Anthropic's trial found the widest gap. An incident in agent-written code may also be the first time a person reads that path closely.

Customer contact is the other route. PostHog runs a weekly "support hero" rotation in each product team. The company publishes no figures on what engineers learned, and as ticket volume grew it hired dedicated support engineers. I would end each rotation with an update to a how-to guide or explanation page, which turns the week into a teach-back.

## Plan unassisted practice the way pilots do

Aviation got here first. Its regulator and its industry body kept the automation and told airlines to plan the practice.

The European Union Aviation Safety Agency's bulletin on manual flying, revised in June 2025, says continuous use of automation "does not contribute to maintaining pilot manual flying skills". It encourages operators to build manual flying into training and, "when feasible, line operations", taking phase of flight and workload into account.

IATA's 2020 report, from a survey of 5,650 respondents, tells operators to give all pilots, "even the highly experienced ones", chances to hand-fly, and to "Monitor, in a non-punitive way", using flight data. One respondent explained why that clause matters: "FDM is used to punish pilots. No one takes risks flying manually."

Medicine offers a warning that the skill can fade. In a study at four Polish centres, 19 experienced endoscopists detected adenomas in 28.4% of colonoscopies done without AI before AI assistance was introduced, and in 22.4% afterwards. It is observational, so it is a warning and not proof.

I would copy aviation directly. Schedule unassisted work at quiet moments, such as replaying a past incident on a branch every fortnight, or spending the first half hour on a bug without the agent. Write it into how the team works so nobody has to ask permission. Keep the results out of performance reviews, or people will stop doing it.

## Stop reading git blame as a map

The usual way to find knowledge held by one person is to look at who wrote the code. Truck factor research on 133 popular GitHub projects found that many depend on very few developers by that measure.

Agents break the assumption behind it. In a 2025 simulation across 24 projects, Cury and Avelino modelled developers copying ChatGPT code and found "measurable impacts" on the estimates in most scenarios. It is a simulation, and whether people learn less from copied code was assumed, not tested. A commit may now show who asked for the code rather than who understands it.

Better signals are who reviewed a change, who diagnosed the last incident in that area, who wrote its explanation page and who people go to with questions. One JetBrains study found that adding code review and meeting data predicted bus factor slightly better than version control alone. The other signals are untested, but they are closer to understanding than authorship is.

## What I don't know

No study I found measures product or domain knowledge in a team where agents write most of the code, or follows a working team over months. The strongest learning results, for teaching and for retrieval, come from students and short texts, not large systems that keep changing. Nobody knows how much unassisted work keeps debugging skill alive.

So I am treating this as an experiment. The measures I will watch ask people to produce something: an explanation of their own change, a correct prediction, a diagnosis during an incident, a page someone else can learn from. Our first year of trying this will tell us more than the published studies can yet.
