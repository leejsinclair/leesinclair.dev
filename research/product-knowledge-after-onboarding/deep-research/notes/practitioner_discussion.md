# Practitioner discussion: keeping product and codebase knowledge alive when AI agents write most of the code (2025-2026)

Research date: 2026-12-12. "Verified" means I opened the primary page and the figure or quote was there. Items marked UNVERIFIED came from search summaries or secondary citations only.

## 1. Who uses "comprehension debt", "cognitive debt", "skill atrophy", "theory loss", and what do they recommend?

### Takeaway

The vocabulary settled in 2026 around two terms: "comprehension debt" (individual and code-level, popularised by Addy Osmani) and "cognitive debt" plus "intent debt" (team-level, formalised by Margaret-Anne Storey). Recommendations converge on making intent explicit, using AI actively rather than delegating, and treating understanding as a deliverable that someone has to produce on purpose. The Naur "theory building" framing is the main conceptual backdrop.

### Cited Findings

- Addy Osmani (14 March 2026) defines comprehension debt as "the growing gap between how much code exists in your system and how much of it any human being genuinely understands", and uses "cognitive debt" as a near-synonym. He does not say who coined the term. [Osmani, Comprehension debt](https://addyosmani.com/blog/comprehension-debt/)
- Osmani's recommendations (verified): use AI actively and question-driven rather than "just make it work" delegation; be "ruthlessly explicit about what a change is supposed to do before it's written"; treat verification as structural; "Tests are necessary. They are not sufficient."; do not treat specs as a full fix because reviewing the spec does not replace reviewing what was produced; maintain a system-level mental model; protect deep-context engineers, whose value he argues rises; and "Making code cheap to generate doesn't make understanding cheap to skip." He notes velocity, DORA and coverage metrics miss comprehension but does not propose a replacement metric. [Osmani](https://addyosmani.com/blog/comprehension-debt/)
- Caveat on Osmani: one figure in the essay ("research suggests" delegation-style use scores below 40%, conceptual inquiry above 65%) is given without a link, though it matches the Anthropic paper's pattern analysis (see section 5). [Osmani](https://addyosmani.com/blog/comprehension-debt/); [Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills)
- UNVERIFIED: search summaries attribute the coinage of "comprehension debt" to Jason Gorman in 2025, and an arXiv preprint (2604.13277) reportedly distinguishes it as living in team cognition rather than code. I did not open Gorman's post or the preprint. [arXiv 2604.13277](https://arxiv.org/html/2604.13277)
- Margaret-Anne Storey (sole author, arXiv 2603.22106, v1 23 March 2026, v4 6 April 2026) proposes a "Triple Debt Model": "technical debt in code, cognitive debt in people, and intent debt in externalized knowledge." Cognitive debt is "the erosion of shared understanding across a team"; intent debt is "the absence of externalized rationale that developers and AI agents need to work safely with code." Abstract: "As AI generates code faster than teams can understand it, two under appreciated forms of debt accumulate." [Storey, arXiv 2603.22106](https://arxiv.org/abs/2603.22106)
- Storey's story of a student team that shipped quickly with AI and then hit a wall where simple changes broke things is widely retold. Osmani places the wall at week seven; a search summary of the paper said around week eight. I did not confirm which. [Osmani](https://addyosmani.com/blog/comprehension-debt/)
- Storey's follow-up, "Cognitive Tours: Making Understanding a Deliverable in AI-Assisted Development" (arXiv 2611.08456, v1 5 November 2026), describes "a web-based prototype for creating and following curated paths" linking user needs, design decisions, code, tests and open questions. Humans decide what matters and write the narrative; AI skills audit tours for staleness and suggest new waypoints but do not replace judgement. The paper deliberately preserves the friction of selecting and explaining, because that work is what builds shared understanding. [Storey, arXiv 2611.08456](https://arxiv.org/abs/2611.08456)
- Sean Goedecke (3 April 2026), on Naur's 1985 "Programming as Theory Building": "the core output of software engineers is not the program itself, but the theory of how the program works." He says agents let engineers hold less detailed theories but a less detailed theory is still a theory. He rejects about 80% of agent output because it does not fit his model, and "only 10% of agent output is actually making its way into my output". He thinks agents can build local theories ("I refuse to believe that you can debug a million-line codebase without theory-building") but "can't retain theories of the codebase" between sessions; documentation helps but cannot capture a theory fully. [Goedecke](https://www.seangoedecke.com/programming-with-ai-agents-as-theory-building)
- UNVERIFIED (search summary only): Carsten-J (17 December 2025) answers "Can code agents build this kind of theory? Not really." [Carsten-J](https://carsten-j.github.io/2025/12/17/programming-as-theory-building.html)
- "Skill atrophy" and "deskilling": I found these used mainly in vendor and practitioner essays (Pluralsight, DEV Community "The Atrophy Problem", BCG 2026 "When everyone uses AI, companies risk critical skills"), none of which I opened. [Pluralsight](https://www.pluralsight.com/resources/blog/business-and-leadership/stopping-ai-skills-decay); [BCG](https://www.bcg.com/publications/2026/when-everyone-uses-ai-companies-risk-critical-skills)

### Inferences

- Storey's split is the most useful one for a leader whose onboarding is already good: onboarding pays down cognitive debt once, at entry; the ongoing gap is intent debt (rationale nobody wrote down because an agent wrote the code) and the cognitive debt that builds afterwards.
- Cognitive Tours is in effect a team-maintained, Diátaxis-style "explanation" layer tied to code, with AI as maintainer rather than author. That maps closely onto a team that already writes tutorials and explanations.
- Goedecke's "agents can't retain theories" point suggests the written rationale serves both audiences: it is what humans learn from and what agents reload each session.

### Gaps

- I could not confirm the origin of "comprehension debt" (Gorman) from a primary source.
- I found no 2025-2026 practitioner source using the phrase "theory loss" specifically; the discussion uses "theory building" (Naur).
- I did not read the full Storey PDF, so her specific mitigation practices beyond Cognitive Tours are not captured.

## 2. What have companies published about onboarding and ongoing learning in AI-first teams? AI-assisted onboarding versus its risks

### Takeaway

Published first-hand accounts are thin and mostly individual. The best verified one (a Netflix engineer writing in LeadDev) finds AI very useful for navigating a codebase and runbooks but says it slowed deep learning. Measured claims of faster ramp-up come from vendors and I could not verify them. I found no verified Shopify, Stripe, GitHub, Google or Spotify engineering blog posts on ongoing product knowledge transfer.

### Cited Findings

- Laurie Barth (Senior Software Engineer, Netflix, LeadDev, 27 January 2026) used AI to synthesise outdated docs (then validated and updated them for the next hire), match on-call questions to the right runbook domain, narrow a large back-end to the relevant queries and mutations, find the code behind a UI element, and check new code against existing conventions. [LeadDev, Barth](https://leaddev.com/hiring/does-ai-improve-developer-onboarding)
- Barth on the risk: "I wasn't closing the knowledge gap between me and AI as quickly as I would have without using it." She says skipping the mistakes of deep learning slowed her long-term onboarding and her impact plateaued sooner. She notes AI's "accuracy can be subjective", which newcomers are least able to catch, and recommends testing your own knowledge later on similar problems rather than letting AI run unattended. AI diagrams were weak compared with her own whiteboard sketches. [LeadDev, Barth](https://leaddev.com/hiring/does-ai-improve-developer-onboarding)
- UNVERIFIED: GetDX reports, from six multinational enterprises, that AI shortens time to a new hire's 10th pull request ("AI cuts developer onboarding time in half"). Not opened; vendor source. [GetDX](https://getdx.com/blog/ai-cuts-developer-onboarding-time-in-half/)
- UNVERIFIED: an FSE 2025 paper describes a multi-agent LLM onboarding assistant (arXiv 2503.23421). [arXiv 2503.23421](https://arxiv.org/html/2503.23421v1)
- Anthropic's own skills study (January 2026) is the most relevant company publication: it is about learning an unfamiliar library with AI and its management advice is "Managers should think intentionally about how to deploy AI tools at scale". It also notes learning-focused modes in AI tools may help. Details in section 5. [Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills)
- Stack Overflow 2025: for "Learning about a codebase", 20.8% of respondents currently use mostly AI and 32.7% partially AI; 27.3% strongly and 35.9% somewhat agree "AI agents have accelerated my learning about new technologies or codebases." [Stack Overflow 2025 AI](https://survey.stackoverflow.co/2025/ai)

### Inferences

- The pattern in Barth's account matches the Anthropic finding: AI as a codebase guide speeds orientation, but understanding sticks when the person does something with the answer (validates it, updates the doc, tests themselves later). Her "fix the docs as you learn" habit is a ready-made ongoing knowledge-transfer practice.
- The accounts treat AI codebase Q&A as orientation, not knowledge transfer. Using it as a substitute for building a theory of the product is the risk the sources flag.

### Gaps

- No verified engineering blog posts from Shopify, Stripe, GitHub, Google, Spotify or Thoughtworks on onboarding or continuing learning in AI-first teams. Searches returned mostly vendor marketing (Augment, Cosine, Sourcegraph, Unblocked). This is a real gap, not just a search failure: the topic is under-published by large companies.
- No verified evidence on AI-generated codebase tours (beyond Storey's research prototype) being used in production teams.

## 3. Diátaxis: what Procida says about tutorials and learning; docs for agents versus humans; docs as a learning activity

### Takeaway

Procida's Diátaxis site does not address AI. Its tutorial principles, though, are a strong argument for keeping tutorials as hands-on lessons in the AI era: learning comes from what the learner does. Discussion of Diátaxis for agents is community commentary (retrieval, llms.txt, agent skills), not from Procida.

### Cited Findings

- Diátaxis on tutorials (verified): "Its purpose is not to help the user get something done, but to help them learn." "A tutorial in other words is a lesson." "Learning takes place as the pupil applies themself to tasks under the instructor's guidance." "What matters is what the learner does and what happens." "A tutorial is not the place for explanation." The teacher "has responsibility for what the pupil is to learn". Principles include "Deliver visible results early and often", "Encourage and permit repetition", "Ruthlessly minimise explanation", "Aspire to perfect reliability". The page does not mention AI. [Diátaxis, Tutorials](https://diataxis.fr/tutorials/)
- I found no 2025-2026 writing by Daniele Procida on AI and documentation. Search returned only third-party articles about Diátaxis. [Search result: pasqualepillitteri.it tag page](https://pasqualepillitteri.it/en/news/tag/daniele+procida)
- UNVERIFIED commentary: ByteIota argues coding agents retrieve fragments, so mixed-type pages produce wrong answers, and recommends Diátaxis plus llms.txt; Pillitteri argues a clean reference quadrant reduces RAG hallucinations and lets an agent load only what it needs. Community agent "skills" now package Diátaxis rules (Tessl/skills.sh, a Copilot custom agent in layer5io/docs). [ByteIota](https://byteiota.com/diataxis-the-documentation-framework-ai-agents-need/); [Pillitteri](https://pasqualepillitteri.it/en/news/5528/diataxis-framework-documentation-ai); [layer5io/docs PR](https://github.com/layer5io/docs/pull/866/files)
- Thoughtworks Technology Podcast "Caring about documentation in the LLM era" (24 July 2025, Lilly Ryan with Heidi Waterhouse): Ryan, "An LLM is a type of audience, but it's not a human audience necessarily" and "I firmly believe that prompting is a form of documentation." Waterhouse recommends keeping dead ends because they record why a direction was rejected, and says documentation is needed when "you want any other human to be able to figure out what you were thinking." Diátaxis is not mentioned. [Thoughtworks podcast](https://www.thoughtworks.com/en-us/insights/podcasts/technology-podcasts/caring-documentation-llm-era)
- Storey's intent debt explicitly names rationale "that developers and AI agents need", i.e. one artefact for both audiences. [Storey](https://arxiv.org/abs/2603.22106)

### Inferences

- In Diátaxis terms the AI era shifts value between quadrants. Agents can generate and read reference well; how-to guides are increasingly what agents follow (agent skills, CLAUDE.md-style files). Explanation (the why, intent, rejected options) is the quadrant AI cannot recover from code and is closest to Storey's intent debt. Tutorials stay human: their value is the learner's doing, which AI shortcuts.
- Writing documentation can be framed as a learning activity in itself (Barth's validate-and-update loop; Storey's preserved friction; Waterhouse's dead-ends file). This is an inference across sources; none uses Diátaxis language for it.
- Quizzes in tutorials line up with the Anthropic study's method (comprehension quiz after a task) and Barth's self-testing advice, but I found no source that explicitly discusses quizzes in engineering docs for this purpose.

### Gaps

- No primary statement from Procida on AI, agents, or llms.txt.
- No verified source on videos or quizzes as part of ongoing engineering knowledge transfer.

## 4. Leadership and team levers

### Takeaway

The verified levers are norms rather than programmes: make explaining the "why" part of PRs and reviews, put critical thinking and judgement into career frameworks, keep it safe to say "I don't understand this AI code", coach AI use as a thinking partner, and run retros and postmortems that surface false beliefs. Rotating ownership and comprehension metrics (such as time to handle an incident) are discussed far less, and I found no verified source for them.

### Cited Findings

- LeadDev, Mia de Búrca, "AI makes critical thinking harder to build" (29 September 2026): "Your whole team needs to know that critical thinking is as much a part of the job as shipping PRs." "Don't let the use of AI change the stakes for learning in public." Ask PRs to explain the why, including alternatives and trade-offs; break work up so assumptions surface; postmortems asking "what did we believe that turned out not to be true?"; coach juniors to have the assistant challenge them ("A good mentor doesn't hand you the right answer, they draw it out of you."); add critical thinking to career frameworks, 1:1s and reviews as stage-specific behaviours, e.g. "independently validates assumptions before implementation"; measure growth by judgement, not output volume. [LeadDev, de Búrca](https://leaddev.com/?p=35905)
- BCG X, Vincent Paca (28 November 2025), "Rebuilding the engineering growth ladder": structure daily work so growth happens on real problems rather than adding training; "design before syntax"; "debugging before building" (juniors analyse and refine AI-generated code for real features); decision ownership (compare AI outputs, justify choices, review prompts and reasoning like code); short "AI retros"; seniors reasoning aloud; measure growth by how well engineers explain decisions and challenge AI output. [BCG X](https://www.bcg.com/x/the-multiplier/rebuilding-the-engineering-growth-ladder-with-ai)
- Simon Willison's "golden rule" (March 2025): "I won't commit any code to my repository if I couldn't explain exactly what it does to somebody else." This is the closest verified statement of a "you build it, you explain it" norm. [Willison, March 2025](https://simonwillison.net/2025/Mar/19/vibe-coding/)
- Anthropic: "Cognitive effort—and even getting painfully stuck—is likely important for fostering mastery." (quoted as published; the em dash is Anthropic's). [Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills)
- Osmani: protect deep-context engineers; be honest about the gap between "the tests passed" and "I understand what this does and why". [Osmani](https://addyosmani.com/blog/comprehension-debt/)

### Inferences

- Explanation in PRs, decision records and Cognitive Tours share one mechanism: someone has to write down the why, and writing it is where they learn it. A leader could make that the ongoing counterpart to their onboarding tutorials.
- Incident handling is a natural test of understanding (Anthropic found the biggest gap on debugging), but I found no source proposing time-to-resolve as a comprehension metric.

### Gaps

- No verified sources on rotating ownership, protected learning time, or comprehension metrics such as time to handle an incident in AI-heavy teams.
- Charity Majors and Kent Beck writing on this topic not verified in this pass.

## 5. Surveys and studies

### Takeaway

One controlled study (Anthropic, January 2026) gives the clearest evidence: AI help while learning an unfamiliar library cut comprehension by 17 points without a significant speed gain, and how people used AI mattered more than whether. Large surveys (DORA 2025, Stack Overflow 2025) show near-universal adoption, low trust and heavy use of AI for learning, but say little directly about skill erosion.

### Cited Findings

- Anthropic, Shen and Tamkin, published 29 January 2026 (arXiv 2601.20245): randomised trial, 52 mostly junior engineers learning Trio (Python async). AI group averaged 50% on the quiz versus 67% for hand-coding, a 17-point gap ("nearly two letter grades", Cohen's d = 0.738, p = 0.01). Biggest gap on debugging. AI group about 2 minutes faster, not significant (p = 0.391). [Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills)
- Usage patterns (association, not causation; small n): low scorers, below 40%: AI delegation (n=4, 39%), progressive AI reliance (n=4, 35%), iterative AI debugging (n=4, 24%, slowest at about 31 min). High scorers, 65% or more: generation-then-comprehension (n=2, 86%), hybrid code-explanation (n=3, 68%), conceptual inquiry (n=7, 65%). [Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills)
- Anthropic limitations: small sample, immediate rather than long-term measurement, and a chat assistant rather than agentic tools like Claude Code, which the authors expect could have larger effects. [Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills)
- Note: the "17%" in press and in Osmani is percentage points (50 vs 67), not a relative 17% drop.
- DORA 2025 (Google blog, 23 September 2025): nearly 5,000 respondents; AI adoption 90%, up 14%; median two hours a day with AI; over 80% say it enhanced productivity; 59% report positive influence on code quality; 24% trust AI "a great deal" or "a lot", 30% "a little" or "not at all"; AI now linked to higher throughput. Report introduces seven team profiles and a seven-part DORA AI Capabilities Model (not listed on the blog page). The blog page does not address learning, onboarding or documentation. [Google blog, DORA 2025](https://blog.google/technology/developers/dora-report-2025/)
- UNVERIFIED (secondary summaries): DORA's "AI as amplifier" thesis and finding that AI raises instability as well as throughput. [Full report PDF](https://services.google.com/fh/files/misc/2025_state_of_ai_assisted_software_development.pdf)
- Stack Overflow Developer Survey 2025 (AI section, verified): 84% use or plan to use AI tools; 47.1% daily. Trust in accuracy: 3.1% highly trust, 29.6% somewhat trust, 26.1% somewhat distrust, 19.6% highly distrust. Frustrations: 66% "AI solutions that are almost right, but not quite"; 45.2% "Debugging AI-generated code is more time-consuming"; 20% "I've become less confident in my own problem-solving". Vibe coding: 72.2% "No", 5.3% "No, emphatically". 58.1% would still ask a person "When I want to learn best practices". AI agents: 14.1% use daily at work, 37.9% do not plan to; about 17% agree agents improved team collaboration. [Stack Overflow 2025 AI](https://survey.stackoverflow.co/2025/ai)
- UNVERIFIED (cited via BCG, not opened): LeadDev AI Impact Report 2025, nearly 900 engineers: 38% of engineering leaders agree "AI tools have reduced the amount of direct mentoring juniors receive from senior engineers"; 38% believe juniors will struggle to learn new skills due to lack of real-world experience. [LeadDev AI Impact Report 2025](https://leaddev.com/the-ai-impact-report-2025) via [BCG X](https://www.bcg.com/x/the-multiplier/rebuilding-the-engineering-growth-ladder-with-ai)
- UNVERIFIED: TechRadar reports engagement with programming fundamentals content on a UK platform fell 73% between Q1 2025 and Q1 2026. [TechRadar](https://www.techradar.com/pro/ai-can-write-code-but-it-cant-build-these-developer-skills)

### Inferences

- The "20% less confident in my own problem-solving" Stack Overflow figure is the only large-survey self-report of erosion I verified.
- The Anthropic usage patterns are directly actionable for ongoing learning: asking follow-up questions after generation and asking for explanation alongside code were associated with retained understanding.

### Gaps

- Stack Overflow 2026 survey and DORA 2026 not checked; I cannot say whether they added learning or skills questions.
- Pragmatic Engineer surveys not checked in this pass.
- No longitudinal study of skill erosion in working teams found.

## 6. Disagreements: does understanding the code matter less now, or more?

### Takeaway

Karpathy's original "vibe coding" framing explicitly drops understanding but he limited it to throwaway projects. Willison and Osmani argue accountability requires understanding, yet by May 2026 Willison admits he no longer reviews all agent output and that the line is blurring. Goedecke offers a middle position: engineers can hold less detailed theories, but the theory is what makes review possible.

### Cited Findings

- Karpathy (February 2025, as quoted by Willison): "There's a new kind of coding I call "vibe coding", where you fully give in to the vibes, embrace exponentials, and forget that the code even exists." He called it fine for "throwaway weekend projects". [Willison, March 2025](https://simonwillison.net/2025/Mar/19/vibe-coding/)
- Willison defines vibe coding as "building software with an LLM without reviewing the code it writes", and says reviewed, tested, explainable LLM code is just software development. [Willison, March 2025](https://simonwillison.net/2025/Mar/19/vibe-coding/)
- Willison proposed "vibe engineering" on 7 October 2025 for the disciplined version, later preferring "agentic engineering". [Willison, Vibe engineering](https://simonwillison.net/2025/Oct/7/vibe-engineering/)
- Willison (6 May 2026): he no longer reviews all agent output even for production work and feels guilty about it ("if I haven't reviewed the code, is it really responsible for me to use this in production?"); compares agents to another team's service used as a semi-black box ("I'm starting to treat the agents in the same way") but notes "Claude Code does not have a professional reputation!"; the two modes "have started to blur for me already, which is quite upsetting"; warns of "normalization of deviance"; "Even for my own projects, I can't tell" whether a repo was carefully built; values evidence of real use: "I want somebody to have _used_ the thing." [Willison, May 2026](https://simonwillison.net/2026/May/6/vibe-coding-and-agentic-engineering)
- Martin Fowler notes "vibe coding" caught on so widely that many use it to mean agentic engineering. (search summary; not opened) [Fowler, VibeCoding bliki](https://martinfowler.com/bliki/VibeCoding.html)
- Goedecke: less detailed theories are still theories; his theory is why he can reject 80% of agent output. [Goedecke](https://www.seangoedecke.com/programming-with-ai-agents-as-theory-building)
- Osmani: deep-context engineers become more valuable as AI output grows. [Osmani](https://addyosmani.com/blog/comprehension-debt/)
- Storey: cognitive debt is not new, but AI changes how fast it builds and how hard it is to detect. (from search summary of the paper; abstract confirms the speed framing) [Storey](https://arxiv.org/abs/2603.22106)

### Inferences

- The debate is narrower than it looks. Almost nobody argues understanding is irrelevant for production systems; the live question is what level of understanding is enough (Goedecke's "less detailed theory") and how to keep it when review itself is being relaxed (Willison 2026).
- Willison's shift toward trusting agents like a black-box service implies the knowledge that must survive is product and system level (intent, contracts, behaviour in use) rather than line level. That supports focusing ongoing knowledge transfer on explanation and product behaviour rather than code walkthroughs.

### Gaps

- No verified primary statement from Karpathy in 2026 on whether engineers need to understand code.
- No verified advocate arguing explicitly that product or codebase knowledge matters less for professional teams.
