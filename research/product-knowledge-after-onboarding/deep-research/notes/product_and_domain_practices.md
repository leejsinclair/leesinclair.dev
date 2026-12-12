# Product- and domain-centred practices for transferring product knowledge to developers after onboarding (when AI agents write most of the code)

Verification key used throughout:

- **[Verified]** = I opened the primary source (or the author's own page/PDF) and the claim matches it.
- **[Search-summary only]** = seen only in search-engine snippets or summaries; not opened. Treat as unverified.
- **[Not opened]** = background knowledge or a well-known classic I did not open in this session. Unverified; check before citing.

Researched 2026-12-12. About 20 tool calls; several practices are covered thinly (see Gaps under each question).

## Framing: why this matters in the AI-agent era (context for all six questions)

### Takeaway

The best 2026 evidence (a small Anthropic RCT) says that delegating code writing to AI cuts what developers learn about the code they produce, and that asking the AI for explanations largely closes the gap. So the "learning by writing code" route is weakening, and deliberate comprehension practices have to take its place.

### Cited Findings

- Anthropic RCT, published 29 Jan 2026: 52 mostly junior engineers unfamiliar with the Python library Trio did a coding task with or without an AI chat sidebar, then took a quiz. AI group averaged 50%, hand-coding group 67% (reported as "17% lower"); Cohen's d = 0.738, p = 0.01. The AI group was about two minutes faster, not statistically significant (p = 0.391). Biggest gap was on debugging questions. [Verified]: [Anthropic, "AI assistance and coding skills"](https://www.anthropic.com/research/AI-assistance-coding-skills)
- Same study, interaction patterns (very small subgroups, associations not causes): "AI delegation" (n=4) scored 39%, "iterative AI debugging" (n=4) 24%; "generation-then-comprehension" (n=2) 86%, "conceptual inquiry" (n=7) 65%. [Verified]: [Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills)
- Stated limitations: small sample, immediate testing only, one library, chat sidebar rather than agentic tools such as Claude Code (the authors expect agentic tools would have a larger effect). Authors' line: cognitive effort, "and even getting painfully stuck", is "likely important for fostering mastery" Recommendation to managers: build in practices that keep engineers learning so they can still oversee AI-written code. [Verified]: [Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills) (quoted in fragments because the original sentence uses dashes)
- "Comprehension debt": the term is credited by one academic paper to Jason Gorman (2025), for a growing gap between how fast code is produced and how well the team understands it. A 2026 arXiv paper studies it in GenAI-assisted student projects; Addy Osmani and O'Reilly Radar have written practitioner pieces. [Search-summary only]: [arXiv 2604.13277](https://arxiv.org/abs/2604.13277); [Addy Osmani](https://addyosmani.com/blog/comprehension-debt/); [O'Reilly Radar](https://www.oreilly.com/radar/comprehension-debt-the-hidden-cost-of-ai-generated-code/)
- A 2026 mixed-methods study of practitioners building SE agents reportedly found teams postponed comprehension because generated code kept working without being understood. [Search-summary only]: [arXiv 2607.10856](https://arxiv.org/pdf/2607.10856)

### Inferences

- The Anthropic data measure code comprehension of a library, not product or domain knowledge. The extrapolation to product knowledge is plausible but untested: if developers stop reading and writing the code that encodes business rules, one of their main incidental routes to domain knowledge goes too.
- The high-scoring pattern (generate, then interrogate) maps directly onto the "articulation" and "reflection" methods of cognitive apprenticeship and onto learning-by-teaching research (below).

### Gaps

- No study found that measures product/domain knowledge (as opposed to code comprehension) in teams where agents write most code.

## 1. Domain modelling: ubiquitous language, EventStorming, Example Mapping, domain storytelling

### Takeaway

These are well-described collaborative modelling techniques with strong practitioner endorsement, but I found no controlled study showing they spread domain knowledge across a team. The one systematic review of DDD finds benefits but a thin empirical base.

### Cited Findings

- Systematic literature review of DDD (Özkan, Babur, van den Brand; arXiv 2310.01905, v4 June 2025; DOI 10.1016/j.jss.2025.112537, i.e. Journal of Systems and Software 2025): 36 peer-reviewed studies. Finds "DDD has effectively improved software systems", but "Some studies lacked empirical evaluations, highlighting challenges in onboarding and the need for expertise", and calls for "More empirical evaluations". Benefits depend on involving engineers, architects, managers and domain experts. [Verified, abstract only]: [arXiv](https://arxiv.org/abs/2310.01905)
- Example Mapping (Matt Wynne, Cucumber, 8 Dec 2015): story on a yellow card, rules on blue, examples on green, questions on red; a "three amigos" group (developer, tester, product person) maps a well-understood story in "about 25 minutes". The aim is to "reach a shared understanding of what it will take for the story to be done". Evidence is the author's experience ("what I've seen work for several teams in practice") and reports from others; no study. [Verified]: [Cucumber blog](https://cucumber.io/blog/bdd/example-mapping-introduction/)
- Domain storytelling (Stefan Hofer and Henning Schwentner, _Domain Storytelling_, Addison-Wesley 2021): a pictographic language (actors, work objects, activities, sequence numbers, annotations) plus a workshop format, aimed at non-technical as well as technical participants. [Search-summary only]: [Pearson](https://pearson.com/us/higher-education/program/Hofer-Domain-Storytelling-A-Collaborative-Visual-and-Agile-Way-to-Build-Domain-Driven-Software/PGM100003102619.html); [O'Reilly ToC](https://oreilly.com/library/view/domain-storytelling-a/9780137458974/ch02.xhtml)
- EventStorming (Alberto Brandolini): workshop bringing developers and domain experts together around a timeline of domain events on sticky notes. Searches for empirical studies of EventStorming and knowledge sharing returned only practitioner write-ups (e.g. a SoftwareMill account that sessions exposed undocumented "tribal knowledge"). [Search-summary only]: [SoftwareMill](https://softwaremill.com/event-storming-from-a-non-technical-domain-expert-perspective/); [Open Group O-AA standard chapter](https://pubs.opengroup.org/architecture/o-aa-standard/event-storming-workshop.html)
- AI-era note: a 2026 arXiv paper evaluated an LLM prompting framework for producing DDD artefacts; experts reportedly agreed it captured core business events but missed edge cases and technical events. [Search-summary only]: [arXiv 2603.26244](https://arxiv.org/pdf/2603.26244)
- Evans, _Domain-Driven Design_ (2003), introduced "ubiquitous language": one shared vocabulary used by domain experts and developers in conversation, documents and code. [Not opened]

### Inferences

- These techniques suit the AI era well: they produce artefacts (event timelines, rule/example maps, domain stories, glossaries) that humans own even when agents write the code, and the examples double as acceptance tests and agent prompts.
- Sitting on Diátaxis: a ubiquitous-language glossary belongs in **reference**; domain stories and event maps belong in **explanation**; an Example Mapping session per significant story is a recurring **learning activity** rather than a document. The output (rules and examples) can be checked into the repo beside the feature.
- Failure modes (practitioner-reported, unverified): sessions without real domain experts become developers guessing; artefacts go stale; workshops are costly in calendar time.

### Gaps

- No controlled or longitudinal study found showing that any of these techniques increases individual developers' domain knowledge or its spread. Evans and Brandolini's own texts were not opened.

## 2. Customer and product exposure: support rotations, customer calls, dogfooding

### Takeaway

Many software companies run developer support rotations and publish their reasons, but the evidence is entirely company self-report; I found no measured learning outcomes.

### Cited Findings

- PostHog (Ian Vanagas, 29 Aug 2024): engineers "rotate through being 'support hero' for a week"; originally one company-wide hero, now one rotation per product team. Heroes handle tickets, talk with users, ship fixes and feature requests. The stated benefit of the rotation itself is protecting everyone else's focus; product/customer understanding is credited to engineers doing support generally (faster feedback, full-cycle ownership). No rotation-specific metrics. [Verified]: [PostHog newsletter](https://posthog.com/newsletter/engineers-do-support)
- Aha! (Zach Schneider, 2019): weekly engineering escalations rotation that everyone takes, including the CTO. [Search-summary only]: [Aha! engineering](https://www.aha.io/engineering/articles/engineers-support)
- Inngest: triage owner plus two engineers on deep investigation. [Search-summary only]: [Inngest blog](https://inngest.com/blog/should-engineers-do-customer-support)
- Castos moved from "all hands on deck" (every developer in Helpscout a little each day) to one dedicated support developer per week. [Search-summary only]: [Castos](https://castos.com/central/how-engineering-works-in-support-at-castos/)
- Drift developers reportedly do support once or twice a quarter, down from up to twice a week early on. [Search-summary only]: [Built In](https://builtin.com/software-engineering-perspectives/customer-support)
- Sourcegraph documents an escalation-engineer rotation and a handbook page on how engineering and support learn from each other; Nutshell and Sentry also publish accounts. [Search-summary only]: [Sourcegraph handbook](https://handbook.sourcegraph.com/support/eng-support-learn-from-eachother); [Nutshell](https://www.nutshell.com/blog/inside-nutshells-support-engineer-rotation); [Sentry](https://blog.sentry.io/reciprocal-value)

### Inferences

- The pattern of frequency drifting down as companies grow (Drift, Castos) suggests cost pressure is the main failure mode: support pulls engineers off roadmap work, so rotations shrink to a dedicated person and the exposure stops reaching most developers.
- In an agent-heavy team the trade-off shifts: if agents absorb more implementation time, a week on support costs less roadmap output than it used to, and the customer contact becomes one of the few remaining routes to product knowledge. (Inference, not evidenced.)
- Sitting on Diátaxis: each rotation should end with the developer updating a **how-to** (recurring customer problem) or **explanation** (why the product behaves this way), which also turns the rotation into a learning-by-teaching exercise (Q4).

### Gaps

- No primary sources opened on customer interviews by developers, sitting in on sales/success calls, or dogfooding (searches not run for lack of budget). No study measures product knowledge gained from support duty.

## 3. Operational exposure as learning: on-call shadowing, incident reviews, game days, Wheel of Misfortune

### Takeaway

Google's SRE book and Etsy's debriefing guide are the strongest primary sources and both explicitly frame these practices as learning, but their evidence is practitioner experience, not measurement.

### Cited Findings

- Google SRE book, chapter "Accelerating SREs to On-Call and Beyond" [Verified]: [sre.google](https://sre.google/sre-book/accelerating-sre-on-call/)
  - Shadow on-call shifts are "a great way for a mentor to gain visibility into a student's progress", and give the student "a front-row seat to the outage while it unfolds". Reverse shadowing: "the experienced on-caller will lurk in the shadows, independently diagnosing the situation without modifying any state."
  - Disaster role playing, "commonly referred to as 'Wheel of Misfortune' or 'Walk the Plank'"; "At its best, these exercises become a weekly ritual in which every member of the group learns something."
  - Postmortems as teaching material: "teachable postmortems" "do wonders for building a new SRE's mental map"; some teams run "postmortem reading clubs" where postmortems are pre-read and discussed.
  - "Any type of training is better than random tickets and interrupts"; "Documentation as Apprenticeship" where mastering a checklist doc is the route to joining on-call ("powerups" in Search SRE).
  - Claims of effect are assertions: training "will accelerate them to a state of proficiency faster". No data.
- Etsy, _Debriefing Facilitation Guide: Leading Groups at Etsy to Learn From Accidents_ (John Allspaw, Morgan Evans, Daniel Schauenberg, 2016) [Verified, PDF text]: [Etsy PDF](https://extfiles.etsy.com/DebriefingFacilitationGuide.pdf)
  - Section heading: "The Goal Is to Learn, Not to Produce Remediation Items"; preventing the future is not the goal, learning is (paraphrase of the guide).
  - "Vicarious experiences" (citing Klein and Hoffman, 1993): debriefings produce "thick" descriptions that "provide a rich source of learning for others in the company, and can help fill a gap in their training that can't otherwise be filled."
  - "A great deal of what comprises expertise is tacit knowledge"; facilitators target assumptions, expectations and judgements to draw it out. The "dumb question" tactic gives the group insight into "the tacit knowledge wrapped up in something that we might talk about or interact with all the time but have very different ideas of what it actually means."
  - Success metrics are deliberately modest: "Did at least one person learn one thing that will affect how they work in the future?" and "Did at least half of the attendees say they would attend another debrief in the future?"
  - Spread beyond engineering: "more non-engineers than engineers have taken the course at Etsy, and some of the most insightful debriefings have been facilitated by non-engineers." Failure mode named: fear of retribution "will silence participants".
- Learning from Incidents community (learningfromincidents.io) and chaos/game-day practice: [Not opened].

### Inferences

- Incident debriefs are unusually rich in product knowledge, not just operational knowledge: they expose how customers actually use the system and which business rules matter under stress. The "dumb question" tactic is a direct way to surface ubiquitous-language mismatches.
- Wheel of Misfortune scenarios can be built from real postmortems, which gives a reuse path: postmortem (explanation) feeds scenario (tutorial-like practice) feeds runbook update (how-to).
- Sitting on Diátaxis: postmortems slot into **explanation**; runbooks are **how-to**; Wheel of Misfortune and shadow shifts are practice that the existing **tutorials with quizzes** could point to as the next step after onboarding.
- AI-era note: when agents write the code, debugging an incident may be the first time a human reads that code path closely, which makes incident review more valuable as a learning moment (inference).

### Gaps

- No quantitative study of on-call shadowing, Wheel of Misfortune or debriefs on learning was found or opened. Learning from Incidents site, Allspaw's other writing and the SRE Workbook were not opened.

## 4. Writing and teaching as learning: explanations, ADRs, runbooks, teach-back sessions

### Takeaway

This is the best-evidenced area. Educational psychology shows that preparing to teach and especially actually explaining (including to a camera) improve learning, with medium average effects; ADRs give a lightweight format for recording the "why" that agents do not supply.

### Cited Findings

- Logan Fiorella, "Learning by Teaching", chapter in _In Their Own Words_ (APA Division 2, 2023) [Verified, PDF text]: [UNH-hosted PDF](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-learning-by-teaching-fiorella.pdf)
  - Three elements of teaching that may each help: preparing to teach, generating an explanation, and interacting with others.
  - Kobayashi (2019a) meta-analysis, 28 studies: preparing to teach versus preparing for a test gives a small-to-medium average effect (d = .30 to .40); preparing and actually teaching gives a medium effect (d = .5 to .6).
  - Fiorella and Mayer (2013, 2014): students who prepared to teach a Doppler-effect lesson did better on an immediate test, not a delayed one; students who actually taught by recording a video lecture for a fictitious student did best on the delayed test.
  - Koh et al. (2018): teaching from memory beat teaching with notes on a delayed test, so "learning by teaching is most effective when used as a retrieval activity".
  - Oral explanations were more elaborative (better transfer), written ones more organised (better conceptual understanding) (Lachner et al., 2018).
  - Boundary conditions: some studies find no benefit of teaching expectancy; effects depend on anxiety, self-belief and explanation strategy; learners show a "knowledge-telling bias" (restating rather than building knowledge); tutees rarely ask deep questions, and in one study imagined teaching beat interactive teaching. Learners need guidance (prompts, provided visuals, training in explaining).
- Fiorella and Mayer (2013), Contemporary Educational Psychology: the abstract reportedly gives d = .55 for preparing-to-teach over test preparation on an immediate test. [Search-summary only]; the journal page was not opened. The UCSB dissertation version: [UCSB](https://alexandria.ucsb.edu/lib/ark:/48907/f3ms3qvb)
- Michael Nygard, "Documenting Architecture Decisions" (Cognitect, 15 Nov 2011): motivation is that new team members lack the reasoning behind decisions and can only accept them blindly or reverse them blindly: "It's better to avoid either blind acceptance or blind reversal." Format: Title, Context, Decision, Status, Consequences; stored in the repo as `doc/arch/adr-NNN.md`, numbered sequentially and never reused. [Verified]: [Cognitect](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions)

### Inferences

- The research supports a concrete design: ask developers to _explain_ a part of the product from memory (a short recorded walkthrough or a brown-bag), with a known audience, then fix the gaps exposed. That is the "generation-then-comprehension" pattern from the Anthropic study applied to product knowledge.
- Existing Diátaxis materials become the target: developers update an **explanation** page or record a replacement **tutorial video** for a feature they have been working near. The existing **quizzes** can be reused as retrieval checks before and after.
- ADRs are well placed in an agent era: the agent can draft the code, but the decision context and consequences need a human author, which forces articulation. Agent-drafted ADRs would remove the learning benefit (inference).
- Failure modes: knowledge-telling (copying rather than explaining), anxiety about presenting, documents nobody reads; mitigate with low-stakes prompts and from-memory explanation.

### Gaps

- Learning-by-teaching evidence is mostly from students on short academic texts, not professionals on large systems. No study found of ADR writing or runbook writing as a learning intervention.

## 5. Knowledge distribution measures: truck factor, knowledge maps, expertise location, rotations

### Takeaway

Truck-factor research shows knowledge is highly concentrated in most projects, but these measures are computed from code authorship, which becomes misleading when agents author the commits.

### Cited Findings

- Avelino, Passos, Hora and Valente, "A Novel Approach for Estimating Truck Factors", ICPC 2016: on 133 popular GitHub projects, "the majority of our target systems (65%) have TF <= 2." Developers from 67 systems were surveyed; in 84% of valid answers they agreed or partially agreed that the identified TF authors were the main authors; only 53% gave a positive or partially positive response to the TF estimates themselves. [Verified, abstract]: [arXiv 1604.06766](https://arxiv.org/abs/1604.06766)
- Expertise location tools (e.g. Mockus and Herbsleb's Expertise Browser, ICSE 2002) and file-ownership "knowledge maps": [Not opened].

### Inferences

- Commit-based truck-factor and ownership algorithms treat the committer as the person who knows the code. With agents writing most code, the committer or prompter may know far less than the commit history implies. Knowledge measures would need other signals: who reviewed, who debugged incidents, who wrote the explanation or ADR, who answers questions in chat. (Inference; no source tested this.)
- The 53% agreement figure is a useful caution: even before AI, algorithmic knowledge maps only roughly matched developers' own view.
- Rotations between components or teams are the obvious response to a low truck factor; pairing them with the teach-back practice in Q4 gives a check that the knowledge actually moved.

### Gaps

- No primary source opened on component/team rotation programmes or their outcomes, or on AI-era truck-factor measurement.

## 6. Communities of practice and cognitive apprenticeship as frames

### Takeaway

Cognitive apprenticeship gives a direct vocabulary for post-onboarding learning when the work itself no longer teaches: make expert thinking visible, then fade support. Communities of practice frame where that happens, but I did not open Lave and Wenger.

### Cited Findings

- Collins, Brown and Holum, "Cognitive Apprenticeship: Making Thinking Visible", _American Educator_, Winter 1991 [Verified]: [AFT](https://www.aft.org/node/18441)
  - "Cognitive apprenticeship is a model of instruction that works to make thinking visible." In traditional apprenticeship the work is easily observed; in cognitive work the thinking is invisible and must be surfaced.
  - Six methods: modelling (expert performs while making internal heuristics visible), coaching (observe and give hints and feedback), scaffolding with fading, articulation (learners verbalise knowledge and reasoning), reflection (compare own process with an expert's, often via a replay of key decisions), exploration (learners pose and pursue their own problems).
  - Tasks are varied so learners learn when a skill applies and when it does not.
- The original framework is usually dated to Collins, Brown and Newman (1989) in a volume edited by Resnick, with an earlier 1987 technical report. [Search-summary only]: [NAP](https://www.nap.edu/read/1580/chapter/7)
- Lave and Wenger, _Situated Learning: Legitimate Peripheral Participation_ (1991), and Wenger's communities of practice: [Not opened].

### Inferences

- AI agents make developer work look more like the invisible cognitive work Collins describes: the interesting decisions (what to ask the agent, whether its output is right for the business) happen in someone's head. Senior developers narrating their review of agent output, or their reasoning in an Example Mapping session, is "modelling"; juniors explaining agent output back is "articulation"; incident debriefs with a timeline are "reflection".
- On-call shadowing then reverse shadowing (Google SRE) is a textbook case of scaffolding and fading; the SRE chapter and Collins et al. describe the same mechanism from different fields.
- Mapping onto Diátaxis: tutorials and quizzes cover early scaffolding; post-onboarding, the community-of-practice layer (reading clubs, debriefs, teach-backs, three amigos sessions) supplies modelling, articulation and reflection, while reference and how-to stay the shared repertoire.

### Gaps

- Lave and Wenger and the 1989 Collins, Brown and Newman chapter were not opened; no empirical study of either frame in professional software teams was opened.
