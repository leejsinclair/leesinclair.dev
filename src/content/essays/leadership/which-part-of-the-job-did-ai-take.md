---
title: "Which Part of the Job Did AI Take?"
date: 2026-12-05
dek: "Asking developers whether AI makes them faster tells you little about whether they still like the job. Ask which part of their week it took, what came back in its place, what they are keeping for themselves, and whether the pressure to use AI is coming from you. Ask each person, not the team."
tldr:
  summary: "Developers hand AI the work they enjoy least. A peer-reviewed survey of 481 developers found the less someone enjoys an activity, the more willing they are to delegate it, and 132 Anthropic engineers and researchers said that, on average, 44% of their Claude-assisted work was tasks they would not have enjoyed. That fits with how many say AI has made coding more enjoyable. Two things complicate it. Review and supervision grow to fill the space, and the line between chore and craft sits in a different place for each person. A leader who only asks about speed will miss both, so I would ask which part of the week AI took, what came back, and what each person wants to keep."
  points:
    - "The less developers enjoy a task, the more willing they are to hand it to AI. Tests, documentation and boilerplate go first. Application logic, design and final decisions stay."
    - "What comes back is checking. In one survey of 272 mostly senior engineers and tech leaders, 84% said time on boilerplate fell and 57% said time in code review rose. Job satisfaction split, 44% down and 35% up."
    - "The line differs by person more than by task. In a survey of 203 agent users, differences between developers explained 27.6% of the variation in how much autonomy they gave agents, against 2.1% for differences between tasks."
    - "Ask which part of the week AI took, what came back in its place, what each person is keeping and why, and whether the pressure to use AI is coming from you. Protect what they keep."
references:
  - "Sergeyuk, A., Golubev, Y., Bryksin, T., & Ahmed, I. (2025). Using AI-based coding assistants in practice: State of affairs, perceptions, and ways forward. Information and Software Technology. https://doi.org/10.1016/j.infsof.2024.107610. Read in the arXiv version (2406.07765v2). A survey of 481 developers. Three of the four authors are JetBrains researchers."
  - "Huang, S., Seethor, B., Durmus, E., Handa, K., McCain, M., Stern, M., & Ganguli, D. (2025, December 2). How AI is transforming work at Anthropic. Anthropic. https://www.anthropic.com/research/how-ai-is-transforming-work-at-anthropic. Read in full. A survey of 132 engineers and researchers in August 2025 and 53 interviews. Anthropic studying its own staff; responses were not anonymous."
  - "Kumar, S., Goel, D., Zimmermann, T., Houck, B., Ashok, B., & Bansal, C. (2025). Time Warp: The gap between developers' ideal vs actual workweeks in an AI-driven era. ICSE 2025 SEIP. arXiv:2502.15287. Read in full. 484 Microsoft developers surveyed in mid-2024."
  - "JetBrains. (2025). The State of Developer Ecosystem 2025. JetBrains' own charts read. 24,534 developers, April to June 2025. JetBrains sells AI coding tools. The 2026 edition could not be opened, so its figures are not used."
  - "Choudhuri, R., Bird, C., Badea, C., & Sarma, A. (2026). To Copilot and beyond: 22 AI systems developers want built. arXiv:2604.07830. Preprint, read in full. 860 Microsoft developers surveyed in July 2025 (14.86% response). Open answers were coded with three language models and reviewed by two researchers."
  - "Choudhuri, R., Bird, C., Badea, C., Gerosa, M., & Sarma, A. (2026). You shall not pass! Where and why developers draw the line on AI autonomy. arXiv:2607.00533. Preprint, read in full. 448 developers."
  - "Wu, Y., Wermke, D., Li, Z. S., Stolee, K. T., & Xu, B. (2026). From delegation to action approval: An exploratory study of developers' practices in collaborating with AI coding agents. arXiv:2611.10058. Preprint, read in full. 203 current users of AI coding agents, self-selected and self-reported."
  - "Amplify Partners, Notion, & Vercel. (2026). AI Engineering Survey 2026. Notion's results page and Amplify Partners' blog post read, including chart images. No full questionnaire is published. About 1,050 people building with AI, opt-in."
  - "Lookahead. (2026, September). The State of AI & Engineering in 2026. https://www.lookahead.com.au/reports/ai-engineering-2026/lookahead-state-of-ai-engineering-2026.pdf. Read in full. A convenience sample of 272 mostly senior engineers and technology leaders, weighted to Sydney. Lookahead is a recruitment firm."
  - "Vella, A., & Blincoe, K. (2026). The impact of AI coding assistants on software engineering: A longitudinal study. Accepted at ACM TOSEM. arXiv:2605.23135. Read in full. Two waves, October 2024 and April 2025; 95 engineers answered both. Partly funded by Westpac NZ."
  - "Wilmers, N., Catipon, R., Massenkoff, M., & McCrory, P. (2026, October 16). How employment is changing at Anthropic. https://www.anthropic.com/research/employment-at-anthropic. Read through a summarising fetch tool: the figures used here were returned verbatim, some surrounding paragraphs only in paraphrase. Anthropic studying its own staff; the authors note adoption was not random."
  - "Atlassian. (2026). The State of Developer Experience in 2026. https://www.atlassian.com/teams/software-development/state-of-developer-experience-2026. Full PDF read. Atlassian sells developer tooling and owns DX."
  - "Stack Overflow. (2026, October 6). 2026 Stack Overflow Developer Survey. https://survey.stackoverflow.co/2026/. Work and AI data pages read. 30,903 respondents."
  - "Tavantzis, T., Lambiase, S., & Russo, D. (2026). Out of place in my own work: How generative AI displaces software engineers. ESEM 2026, LIPIcs vol. 394, 9:1-9:20. https://doi.org/10.4230/LIPIcs.ESEM.2026.9. Read in full. 21 interviews across 16 organisations."
  - "Alami, A., Paja, E., & Tiwari, A. (2026). The psychological costs of artificial intelligence adoption in software engineering. arXiv:2609.03456. Preprint, read in full. Case study at one Danish company."
  - "DORA. (2024). Accelerate State of DevOps Report 2024. Google Cloud. Read in full for the AI and wellbeing chapters and methodology. Nearly 3,000 respondents."
  - "DORA. (2025). State of AI-assisted Software Development 2025. Google Cloud. Read in part: wellbeing, friction and methodology chapters. 4,867 respondents, surveyed June to July 2025."
---

The question leaders usually ask their teams about AI is whether it is making them faster. It's a fair question, and the answer is usually yes. It tells you almost nothing about whether people still like the job.

I would ask which part of the job AI took. Satisfaction seems to depend less on how much work the tools do than on which work. If AI takes the chores, people tend to be happier. If it takes the part they came into the profession for, they can ship faster than ever and feel worse about it. And either way, something comes back to fill the space.

A note on sources before I start. Almost everything below is self-reported. Several surveys were run by companies that sell AI tools or recruit engineers, two are companies studying their own staff, and several papers are preprints. Where a source is weak I say so.

## What developers hand over first

The clearest finding is also the least surprising. Developers delegate what they enjoy least.

Agnia Sergeyuk and colleagues at JetBrains surveyed 481 developers about which activities they enjoyed and which they would hand to an AI assistant. They found that "if a person enjoys the given activity less, they are more likely to delegate it." Writing tests and writing documentation were the least enjoyed and the most likely to be delegated. Implementing new features was the most enjoyed and the least likely. The correlations are modest (the strongest is -0.32) but they all point the same way.

Other sources agree. When Anthropic surveyed 132 of its own engineers and researchers in August 2025, they said on average that 44% of their Claude-assisted work was tasks they would not have enjoyed doing themselves. One of them described the rule they work by: "The more excited I am to do the task, the more likely I am to not use Claude." JetBrains' 2025 survey of 24,534 developers found 70% would hand boilerplate to AI, while 56% would still write application logic themselves and only 18% would delegate it.

A Microsoft study from mid-2024 adds a useful frame. Kumar and colleagues asked 484 Microsoft developers how they spend their week and how they would like to spend it. Ideally they wanted about a fifth of their time on coding and about 15% on designing systems. The further someone's actual week drifted from their own ideal, the lower their reported productivity and satisfaction. Asked what they would like automated, they mostly named documentation, environment setup and tests, not coding.

Rudrajit Choudhuri and colleagues surveyed 860 Microsoft developers in July 2025 about the AI tools they wanted built, and named the pattern "bounded delegation": "developers wanted AI to absorb the assembly work surrounding their craft, never the craft itself." Tests, refactoring tech debt, keeping docs current and gathering evidence for incidents were in. Final decisions, approvals and accountability were out. One respondent put the line simply: "AI should not settle the final decision ever. Because this is the part that people should be accountable for."

The authors read that boundary as following professional identity rather than what AI can do. That is their interpretation, not something the survey tested. A second paper from the same survey, analysing 448 developers' answers, gets closer. Of the ways developers appraised a task, only how strongly they identified with it, and enjoyed it for its own sake, predicted how much autonomy they would give AI. The stronger that was, the less autonomy they gave.

So when AI takes the chores, satisfaction should rise, and in some surveys it has. In an opt-in survey of about 1,050 people building with AI, run by Amplify Partners with Notion and Vercel, 76% agreed AI had created more job satisfaction. In a survey of 203 developers using coding agents, published by Yinan Wu and colleagues in November 2026, 72% said agents made coding more enjoyable. Both are self-selected groups of people already using the tools, so the true share across all developers is probably lower. Even so, for a lot of developers AI has taken work they were glad to lose.

## What came back

The trouble is that the time does not stay empty.

Lookahead, an Australian recruitment firm, surveyed 272 mostly senior engineers and technology leaders this year. Time spent on boilerplate fell for 84% of them. Time spent in code review rose for 57%. Most (80%) rated AI's effect on their role as positive, yet 68% said workload and pressure had risen and job satisfaction split: 44% said it fell and 35% said it rose. The report sums up the year in one line: "It was a good year that wore people out." It is a convenience sample weighted towards one city, so I would not lean on the exact figures. The shape is what matters. Typing went down, checking went up, and more people said their satisfaction fell than said it rose.

The pattern shows up elsewhere. Annie Vella and Kelly Blincoe followed engineers using AI assistants over six months, from October 2024 to April 2025. By the second wave, 82% said they spent less time writing code, and the work had shifted towards checking and directing AI output, which the authors call supervisory engineering work. Among the 95 people who answered both times, the share rating some part of their developer experience as worse rose from 14% to 27%, with flow the most common complaint. They did not measure satisfaction, and they list whether supervisory work is satisfying as an open question.

At Anthropic, the share of employees' interactive Claude sessions spent on what the company calls meta-work (writing skills, reviewing other agents' work, monitoring pipelines) rose from 10% to 22% between autumn 2025 and spring 2026. Wu's survey shows both sides across its sample: alongside the 72% who said agents made coding more enjoyable, 63% of all 203 respondents rated at least half of the supervision tasks very or extremely demanding.

Atlassian's 2026 survey shows why speed and experience can come apart. Most developers say AI helps them ship faster, yet only 28% report noticeably less friction than before AI and half report about the same. Atlassian's own explanation is that AI effort has gone mostly into coding, while the friction developers name (finding information, meetings, context switching) sits outside it and is largely unchanged.

I wrote about the cost of supervision in [Overseeing Agents Is the Tiring Part](/leadership/overseeing-agents-is-the-tiring-part). The point here is different. A developer can be glad AI took the boilerplate and still be unhappy with the job, because what replaced the boilerplate is not the work they wanted more of. The Microsoft study suggests why that matters: satisfaction tracks the gap between the week people want and the week they have. Taking away the chores only closes that gap if the freed time goes on the work they want to do.

## The line is personal

The second complication is that the chore and the craft are not in the same place for everyone.

Wu's survey measured how much autonomy developers gave agents across different activities. Differences between developers explained 27.6% of the variation. Differences between activities explained 2.1%. Who was asking mattered far more than what they were asking for.

Anthropic's interviews show what that looks like. One engineer said: "I thought that I really enjoyed writing code, and instead I actually just enjoy what I get out of writing code." Another: "Spending your day prompting Claude is not very fun or fulfilling. It's much more fun and fulfilling to put on some music and get in the zone and implement something yourself." The authors concluded that "whether people embrace AI assistance or mourn the loss of hands-on coding seems to depend on what aspects of software engineering they find most meaningful."

Role matters too. Adam Alami and colleagues studied one Danish company and found the loss of meaning "concentrated where the displaced activity had been the role's craft". Software engineers who used to write code felt it. Testers and architects, whose work AI supported rather than replaced, did not. One engineer told them: "being a software engineer who writes code is sort of who I was, and now I'm a software engineer who prompts an AI and then reads the code."

Theocharis Tavantzis, Stefano Lambiase and Daniel Russo interviewed 21 practitioners across 16 organisations. Eighteen described their role moving from writing code to reviewing it, and twelve reported lower intrinsic motivation, which they linked to AI taking over coding. A senior test engineer with 24 years' experience opens the paper: "I am shipping faster than ever, but I no longer feel like I am really engineering... The code works, yet it does not feel like mine."

The biggest survey shows the same split on a single task. Stack Overflow's 2026 survey asked how AI had changed developers' satisfaction with finishing particular kinds of work. Implementation was the most divisive: 60% said AI made it more satisfying and 20% said less. Asked what drove their complacency at work, about one in ten of those asked picked "AI automating the challenging parts of my job."

Enjoyment and satisfaction can even split inside one person. In Wu's survey, 49 of 198 respondents agreed both that agents made coding more enjoyable and that agents had reduced their satisfaction with the work. A team average blurs all of this. If 60% of your engineers find implementation more satisfying and 20% are quietly losing the part of the job they cared about, the average looks fine.

## What the evidence does not settle

The large surveys do not tell one story. In 2024, DORA found higher AI adoption went with slightly higher job satisfaction and more flow, but slightly less time on work people considered valuable. DORA offered a hypothesis, not a finding: AI was speeding up the valuable work and leaving the toil where it was. In 2025 the valuable-work result reversed, with higher adoption going with more time on work that felt worthwhile and somewhat more pride. Both are between-person comparisons from one survey each year.

The line also moves. Anthropic's interviewees described their delegation boundaries as a "moving target", renegotiated as models improve. Choudhuri's group argues that the part of the line set by identity is unlikely to move just because models get better. I suspect both are partly right. The line moves, but not at the same speed for everyone.

## What I would ask instead

You don't need a survey tool for this. Ask these in one-to-ones, of each person rather than the team.

**Which part of your week did AI take?** Then ask whether they wanted rid of it. If the answer is tests, boilerplate and docs, that is the result most people hoped for. If it is the design work or the problem-solving they enjoyed, you have a retention risk that no productivity dashboard will show.

**What came back in its place?** Review, supervision, more parallel streams, more meetings. The Microsoft study's ideal week is a good prompt: ask people to sketch the week they want and the week they have, and look at the gap. If the freed hours went into checking agent output, the job has changed shape, and it needs staffing and support to match.

**What are you keeping, and why?** In Wu's survey, about half of developers who sometimes chose to work without an agent did so to understand the problem deeply or to practise a skill. That is a healthy instinct and it is easy to crush with pressure to use AI for everything. Protect it. A developer who keeps the hard debugging for themselves is keeping the skill the team will need when the agent gets it wrong.

**Is the pressure coming from me?** Tavantzis's interviewees said AI raised the baseline they were judged against: "if management expects to produce 30% more with AI, then the expectations on you are to produce 30% more." I covered measurement in [Would Anyone Notice If We Stopped?](/leadership/would-anyone-notice-if-we-stopped). The point here is narrower: if usage is treated as a performance signal, people may hand over work they wanted to keep, and you may never hear about it.

Then ask again in six months, because the line will have moved. Speed is still worth knowing. Whether people will still want the job next year depends more on which part of it AI took, and whether they wanted to give it up.
