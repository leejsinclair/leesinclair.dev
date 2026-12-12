# Keeping product and domain knowledge flowing to developers after onboarding when AI agents write most of the code

Items: 16. Values marked [uncertain] are omitted.

## Contents

1. [Naur theory building and Storey's triple debt](#naur-theory-building-and-storeys-triple-debt) - Evidence type: Proposal and argument. Naur is a conceptual essay built o... | Evidence domain: software | Knowledge layer: Design rationale first (why parts are as they are, Storey...
2. [Measured comprehension loss with AI help](#measured-comprehension-loss-with-ai-help) - Evidence type: measured | Evidence domain: software (Shen and Tamkin; METR) and education (Bastani e... | Knowledge layer: Code mechanics (library concepts, code reading, debugging...
3. [Comprehension studies of AI-assisted coding 2025-2026](#comprehension-studies-of-ai-assisted-coding-2025-2026) - Evidence type: measured (Oertel, Qiao, Balepur: experiments; Ahmad: qual... | Evidence domain: software (with education settings: Qiao, Balepur and Ahma... | Knowledge layer: Code mechanics and codebase structure (where to change, h...
4. [Explanation gates and explain-before-merge](#explanation-gates-and-explain-before-merge) - Evidence type: measured (one preprint experiment on novices; two peer-re... | Evidence domain: software (novice programming education for the gate exper... | Knowledge layer: code mechanics and design rationale (the gate rubric asks...
5. [Generated comprehension questions on own code](#generated-comprehension-questions-on-own-code) - Evidence type: measured (correlational studies and a deployment study in... | Evidence domain: education (university introductory and second programming... | Knowledge layer: code mechanics (variables, control flow, exception paths,...
6. [Learning by teaching and teach-backs](#learning-by-teaching-and-teach-backs) - Evidence type: measured (a meta-analysis of 28 experimental studies plus... | Evidence domain: education (mostly college students learning maths and sci... | Knowledge layer: design rationale and product or domain knowledge (best fo...
7. [Human-written decision records and explanation pages](#human-written-decision-records-and-explanation-pages) - Evidence type: practitioner advice and proposal (Nygard, Storey, Thought... | Evidence domain: software | Knowledge layer: design rationale primarily; also domain rules and product...
8. [Expert-curated code and product tours](#expert-curated-code-and-product-tours) - Evidence type: measured (LACY: small within-subjects industrial case stu... | Evidence domain: software | Knowledge layer: code mechanics and design rationale (LACY); design ration...
9. [Incidents as the classroom](#incidents-as-the-classroom) - Evidence type: practitioner advice | Evidence domain: software | Knowledge layer: Mainly operational and code mechanics, with real product...
10. [Customer contact: support rotations and discovery](#customer-contact-support-rotations-and-discovery) - Evidence type: practitioner advice | Evidence domain: software | Knowledge layer: Product and customer knowledge: who the users are, what t...
11. [Collaborative domain modelling](#collaborative-domain-modelling) - Evidence type: practitioner advice (Example Mapping, EventStorming, Doma... | Evidence domain: software | Knowledge layer: Domain rules and ubiquitous language first; product and c...
12. [Scheduled unassisted practice: aviation and medicine](#scheduled-unassisted-practice-aviation-and-medicine) - Evidence type: Mixed: practitioner advice (EASA SIB, information only an... | Evidence domain: aviation, medicine | Knowledge layer: Code mechanics and domain rules: the hands-on skill of do...
13. [Agent tutor modes and guarded AI](#agent-tutor-modes-and-guarded-ai) - Evidence type: Mixed: product features described by vendors (no outcome... | Evidence domain: software, education | Knowledge layer: Code mechanics and design rationale: Insights explain why...
14. [Pairing, mentoring and cognitive apprenticeship](#pairing-mentoring-and-cognitive-apprenticeship) - Evidence type: Mixed: qualitative measured studies (Ververs et al.; Feng... | Evidence domain: Software (Ververs et al.; Feng et al.) and education (Col... | Knowledge layer: Mainly code mechanics and working practice in the studies...
15. [Measuring who understands what](#measuring-who-understands-what) - Evidence type: Measured (Avelino et al.; Cury and Avelino, partly simula... | Evidence domain: Software | Knowledge layer: Code mechanics (file-level authorship). Product and domai...
16. [Retrieval and spaced practice (testing effect, desirable difficulties, generation effect)](#retrieval-and-spaced-practice-testing-effect-desirable-difficulties-generation-effect) - Evidence type: measured (controlled laboratory experiments and a meta-an... | Evidence domain: education (laboratory memory research with students); no... | Knowledge layer: product or customer knowledge and domain rules mainly (re...

## Naur theory building and Storey's triple debt

### Basic

**Description**

Peter Naur (1985) argues that the real product of programming is a theory held by the programmers: how the program maps to the world, why each part is the way it is, and how to change it. Documentation is secondary and cannot carry that theory on its own; it passes to newcomers by working closely with people who already hold it. Margaret-Anne Storey (2026) builds on Naur to propose a Triple Debt Model: technical debt lives in code, cognitive debt lives in people (erosion of shared understanding across a team), and intent debt lives in artefacts (missing goals, constraints and rationale). She argues generative AI may reduce technical debt while speeding up the other two, and proposes diagnostics and practices for each.

### Evidence

**Evidence type**

Proposal and argument. Naur is a conceptual essay built on two first-hand cases. Storey is a position paper with one anecdotal student-team case and no new measured data.

**Sample and design**

Naur 1985: essay (keynote at Euromicro 84, per the PDF footnote and search result), published in Microprocessing and Microprogramming 15 (1985) 253-261, North-Holland. Evidence is two practitioner cases (Case 1: a compiler handed from group A to group B; Case 2: installation and fault diagnosis of a large real-time industrial monitoring system). No sample or measurement. Storey arXiv 2603.22106: sole-author position paper, 10 pages, 1 figure; v1 23 March 2026, v4 6 April 2026; arXiv comments field lists no venue, so it is a preprint and not peer-reviewed as far as the abstract page shows. Its single case is one student team in an entrepreneurship course. Storey blog (9 February 2026): personal blog post, same student-team story, plus notes from a breakout session.

**Key findings**

- Naur, core thesis (PDF p.253): programming "properly should be regarded as an activity by which the programmers form or achieve a certain kind of insight, a theory, of the matters at hand."
- Naur (PDF p.253): programming is primarily the programmers' building of knowledge, "any documentation being an auxiliary, secondary product."
- Naur, Case 1 (PDF p.254): group B had full documentation, annotated program texts, written design discussion and personal advice, yet proposed patches that ignored the existing structure; group A spotted these "instantly". This shows "the full program text and additional documentation is insufficient in conveying to even the highly motivated group B the deeper insight into the design". About 10 years later the structure was "made entirely ineffective by amorphous additions".
- Naur (PDF p.256): the programmer's knowledge transcends documentation in at least three areas: explaining how the solution relates to the affairs of the world, justifying each part of the program, and being able to "respond constructively to any demand for a modification of the program".
- Naur, section 6 (PDF): "The death of a program happens when the programmer team possessing its theory is dissolved." "Revival of a program is the rebuilding of its theory by a new programmer team." Reestablishing the theory "merely from the documentation, is strictly impossible."
- Naur, on transferring the theory (PDF section 6): for a newcomer it is "insufficient" to become familiar with the program text and documentation; the new programmer needs the opportunity "to work in close contact with the programmers who already possess the theory". "The most important educational activity is the student's doing the relevant things under suitable supervision and guidance."
- Storey arXiv 2603.22106 v4 (PDF p.1): three debts. Technical debt is problems in the code layer; cognitive debt is "erosion of shared understanding across a team over time"; intent debt is "a lack of externalized goals, constraints, and rationale that both humans and AI systems need". "Technical debt makes systems harder to change. Cognitive debt makes systems harder to understand. Intent debt makes it difficult to know what the system is actually for."
- Storey paper (p.1): student team hit a wall "By week eight"; no one could explain why design decisions were made; the team's shared understanding, "the theory of the system [Naur 1985], had quietly fragmented". "They had accumulated cognitive and intent debt faster than technical debt."
- Storey paper (p.1-2): "generative AI may reduce technical debt while simultaneously accelerating the accumulation of cognitive and intent debt." "Cognitive debt is not new"; what is new "is the rate at which this gap can accumulate, and the difficulty of detecting it".
- Storey paper, cognitive debt diagnostics (p.3-4): resistance to change, unexpected results after a change, slow or unpredictable onboarding "despite documentation, because the documentation describes what the code does, not why", loss of transactive memory (who knows what), and a low bus factor.
- Storey paper, cognitive debt practices (p.4): human code review and pair programming, plus system walkthroughs where developers "explain code they did not write" for theory building, retrospectives and post mortems, deliberate communication during implementation, onboarding and offboarding, and reimplementation by an agent to rebuild understanding.
- Storey paper, intent debt (p.4-6): "intent debt lives in incomplete or missing non-code artifacts". "Intent is best captured at the moment key decisions are made, as recovering it later can be difficult and sometimes impossible." Diagnostics: behaviour drift, AI agents struggling to make changes, loss of articulated constraints. Practices: executable intent (BDD specs and tests), ADRs and DDD, context artefacts for agents.
- Storey paper, implications (p.7): "Treat understanding as a deliverable", with time for walkthroughs, retrospectives and knowledge transfer during onboarding and offboarding. "Resist the automation of understanding": AI-generated documentation can substitute "the appearance of understanding for the real thing". Monitor the layers "perhaps through onboarding time tracking, knowledge concentration metrics, requirements coverage analysis".
- Storey blog, 9 February 2026: the same team, placed at "weeks 7 or 8", "could no longer make even simple changes without breaking something unexpected"; "They had accumulated cognitive debt faster than technical debt, and it paralyzed them." Image caption: "Technical debt lives in the code; cognitive debt lives in developers' minds". Suggestions: "require that at least one human on the team fully understands each AI-generated change before it ships", "document not just what changed but why", and "create regular checkpoints where the team rebuilds shared understanding". The blog predates the intent debt term, which appears in the March paper.

**Sources opened**

- Naur, P. (1985). Programming as Theory Building. Microprocessing and Microprogramming 15(5), 253-261. North-Holland. Full-text PDF with OCR text layer, first page header intact: https://ingenieria-de-software-i.github.io/assets/bibliografia/programming-as-theory-building.pdf (read in full via text extraction: abstract, sections 1, 2, 4, 6). Issue number 5 taken from Storey's reference list, not the PDF header.
- Naur text transcription on GitHub Gist: https://gist.github.com/onlurking/fc5c81d18cfce9ff81bc968a7f342fb1 (read; used only to cross-check quotes against the PDF).
- Storey, M.-A. (2026). From Technical Debt to Cognitive and Intent Debt: Rethinking Software Health in the Age of AI. arXiv:2603.22106 v4 (6 April 2026). Abstract page https://arxiv.org/abs/2603.22106 (read) and full PDF https://arxiv.org/pdf/2603.22106v4 (read in full, 10 pages including references). The arXiv HTML version returned 404.
- Storey, M.-A. (9 February 2026). How Generative and Agentic AI Shift Concern from Technical Debt to Cognitive Debt. Blog post: https://margaretstorey.com/blog/2026/02/09/cognitive-debt/ (read in full via fetch).

**Evidence domain**

software

**Counter evidence**

Neither source measures anything: Naur rests on two cases, Storey on one student team, so neither shows how common or costly theory loss is. Storey's own 'Points for Debate' (paper p.8) records dissent: some practitioners argue capturing intent is not worth the effort because what is needed "can be (re)constructed"; others argue the value of documentation is the human understanding gained, so AI-generated docs may not help; and some argue deep understanding "is often not needed at all, similarly to how managers have always had to trust team members." She also says "no single individual needs to understand all aspects" of a system, which softens the strongest reading of Naur. Naur himself concedes that full revival from documentation alone "probably will rarely arise" because some knowledge usually survives. The transcription page's closing commentary (from Cockburn, not Naur) is more hopeful that documentation can help the next programmer build the theory. Week number differs between Storey's blog ("weeks 7 or 8") and paper ("week eight").

### Practice

**Knowledge layer**

Design rationale first (why parts are as they are, Storey's intent), then product and customer knowledge (Naur's mapping of the program to 'the affairs of the world'). Code mechanics are explicitly treated as the layer AI handles best.

**Failure modes**

Program 'death' when the team holding the theory leaves, even though the code still runs (Naur). Newcomers with full documentation still propose patches that break the design (Naur Case 1), and structure decays into 'amorphous additions' over years. Under AI, developers accept generated code without forming a mental model; cognitive surrender inflates confidence so the debt stays invisible until simple changes break things (Storey). Rationale never written down cannot be recovered later. AI-generated documentation produces the appearance of understanding and hides the debt (Storey).

**Leader action**

From Storey (verified): treat shared understanding as a deliverable with allocated time; run system walkthroughs where engineers explain code they did not write; use retrospectives and post mortems to rebuild mental models; require that at least one human fully understands each AI-generated change before it ships; record why, not only what, via ADRs, specs and BDD tests captured at decision time; track signals such as onboarding time and knowledge concentration (bus factor). From Naur (verified): pair newcomers in close contact with people who hold the theory rather than relying on documentation, and keep theory holders in charge of modifications.

### Essay

**Essay relevance**

High. Naur is the conceptual spine for why good onboarding docs do not transfer product understanding, and Storey supplies current, citable vocabulary (cognitive and intent debt), concrete diagnostics, and leader-level practices that tie directly to AI-assisted teams. Present both as argument, not measured evidence.

### Uncertain fields (omitted)

- costs
- diataxis_fit

## Measured comprehension loss with AI help

### Basic

**Description**

Three randomised trials show that doing work with AI help can leave people understanding less than they think. Anthropic's Shen and Tamkin found engineers learning a new Python library with an AI assistant scored lower on a later quiz, with the largest gap on debugging, and gained no significant speed. Bastani et al. found high-school maths students with unrestricted GPT-4 did better in practice but worse on a later exam without it, and did not notice. METR's Becker et al. found experienced open-source developers were slower with early-2025 AI tools while believing they were faster: a measured gap between perception and reality.

### Evidence

**Evidence type**

measured

**Sample and design**

Shen and Tamkin (arXiv 2601.20245, v1 28 January 2026, v3 23 November 2026 'Corrected numerical issues'; preprint, not peer-reviewed): pre-registered randomised experiment, 52 analysed (26 AI, 26 control) after 1 of 53 disqualified; mostly professional or freelance Python developers new to the Trio async library; 35-minute task, then a 27-point quiz without AI; chat-based assistant, not agentic. Bastani et al. (PNAS 122(26) e2422633122, 2025; peer-reviewed): randomised controlled trial, nearly 1,000 students in about 50 classes, grades 9 to 11, one high school in Turkey, autumn 2023; arms were control, GPT Base (GPT-4 chat) and GPT Tutor (GPT-4 with teacher-designed hint-not-answer prompts); intention-to-treat. Becker, Rush, Barnes, Rein (METR, arXiv 2507.09089, July 2025; preprint): randomised controlled trial at task level, 16 experienced open-source developers, 246 real issues on mature repositories (averaging 22k+ stars, 1M+ lines), developers with about 5 years on their repositories, tools mainly Cursor Pro with Claude 3.5/3.7 Sonnet.

**Sources opened**

- Shen, J. H. and Tamkin, A. How AI Impacts Skill Formation. arXiv:2601.20245. Abstract page https://arxiv.org/abs/2601.20245 (read); full PDF v3 https://arxiv.org/pdf/2601.20245v3 and v1 https://arxiv.org/pdf/2601.20245v1 (both read via text extraction and diffed).
- Anthropic (29 January 2026). How AI assistance impacts the formation of coding skills. https://www.anthropic.com/research/AI-assistance-coding-skills (read in full via fetch).
- Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakci, O. and Mariman, R. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. PNAS 122(26), e2422633122. https://doi.org/10.1073/pnas.2422633122 ; full text read at https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/
- Becker, J., Rush, N., Barnes, E. and Rein, D. (2025). Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity. arXiv:2507.09089, abstract page https://arxiv.org/abs/2507.09089 (read). METR blog summary https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ (read).
- METR (24 February 2026). We are Changing our Developer Productivity Experiment Design. https://metr.org/blog/2026-02-24-uplift-update/ (read).

**Evidence domain**

software (Shen and Tamkin; METR) and education (Bastani et al.)

**Counter evidence**

All three are short-horizon. Shen and Tamkin measured one hour on one library with a chat tool, and its own correction lowered the headline gap from 17% to 15.4%. Its pattern subgroups have 2 to 7 people. Bastani's GPT Tutor arm shows the harm is a design choice: with hint-not-answer prompts, exam scores matched control (no harm, but no gain). Shen and Tamkin's high-scoring patterns show engaged AI use can preserve learning. METR's slowdown is speed, not comprehension, and is from early-2025 tools; METR's own 2026 update suggests developers are probably faster now, though it calls its new numbers unreliable. METR says its result does not show AI slows most developers and may differ for less experienced developers or unfamiliar codebases. No study here measures product or domain knowledge loss inside a real company over months.

### Practice

**Knowledge layer**

Code mechanics (library concepts, code reading, debugging) in Shen and Tamkin; domain rules (mathematics) in Bastani; METR measures delivery speed and self-perception, not a knowledge layer.

**Failure modes**

Delegating generation or debugging to the AI skips the error-resolving work that builds understanding (Shen and Tamkin). Learners copy answers and do not notice they learned less, so confidence rises while competence falls (Bastani). Developers misjudge AI's effect on their own speed by around 40 percentage points (METR: expected -24%, felt -20%, measured +19%), so self-report is not a safe signal for leaders. Teams then lack the debugging skill needed to supervise AI output.

**Leader action**

Do not trust self-reported AI speed-ups or self-assessed understanding (METR, Bastani); measure with tasks or checks done without AI. Configure AI help to give hints and explanations rather than finished answers when people are learning a new area (Bastani GPT Tutor). Coach engineers towards generate-then-comprehend and conceptual questions, and away from delegating debugging, during onboarding to new code (Shen and Tamkin). Anthropic's post says managers should "think intentionally about how to deploy AI tools at scale".

### Essay

**Essay relevance**

High. These are the strongest controlled numbers showing AI help can cut understanding without people noticing, which grounds the essay's argument. Use the corrected 15.4% figure for Shen and Tamkin, and present METR as a perception gap, not a comprehension result.

### Uncertain fields (omitted)

- costs
- diataxis_fit

## Comprehension studies of AI-assisted coding 2025-2026

### Basic

**Description**

Four recent studies test whether people understand code they produced with AI help. Oertel et al. found developers spotted bugs faster and more reliably in code they wrote themselves than in code they generated with an LLM chat, though generated code was still far better understood than unseen code. Qiao et al. found Copilot halved task time for graduate students in an unfamiliar codebase without improving their comprehension. Balepur et al. found students using a coding agent finished the first task better but understood their code much less than students who wrote it themselves. Ahmad's diary study names four ways comprehension debt builds in student projects, and one way AI use can reduce it. Across all four, how people engage with the AI matters more than whether they use it.

### Evidence

**Evidence type**

measured (Oertel, Qiao, Balepur: experiments; Ahmad: qualitative)

**Sample and design**

Oertel, Kluender, Hebig, arXiv 2611.24216 v1 (18 November 2026), preprint: crossover experiment plus interviews, 35 participants (students, academic staff, professional developers); two programming tasks with or without LLM chat, then a mutation-finding comprehension task on self-written, LLM-produced and unseen code. Qiao, Shihab, Haque, Hundhausen (Oregon State), arXiv 2511.02922 v1 4 November 2025, v3 27 September 2026, PDF marked 'Manuscript submitted to ACM': within-subjects study, 15 CS graduate students (14 Master's, 1 PhD) from an online course of 44, feature tasks in a 3,818-line legacy sports analytics codebase, with and without GitHub Copilot; the behaviour analysis uses a median split (8 vs 7). Balepur, Baumler, Chen, Choi, Rudinger, Boyd-Graber (Maryland, NYU, CMU), arXiv 2607.26375 (29 July 2026), arXiv comment 'In-progress Preprint': randomised between-groups user study, 59 CS students recruited from two US colleges, 54 analysed (27 agent, 27 chatbot), website task, then comprehension questions tailored to each user's code and a 20-minute extension task without the agent. Ahmad (Karlstad University), arXiv 2604.13277 v1 (14 April 2026), PDF formatted for EASE 2026 (Glasgow, 9 to 12 June 2026; acceptance not checked separately): qualitative thematic analysis of 621 reflective diaries from 207 undergraduates over an eight-week agile project.

**Key findings**

- Oertel et al. abstract: "36% of participants report a better understanding of self-written code compared to their generated code. On average, participants solved the comprehension task 20% faster for self-written code than for generated code and found 11% more mutations." Participants "needed significantly less time" on programming tasks with the LLM, but "participants with high reliance on the LLM chat and low task engagement showed significantly decreased comprehension."
- Oertel et al. results: estimated marginal means of 87.2 s per mutation for unseen code, 41.6 s for LLM-produced code and 32.5 s for self-written code; SELF was a 21.7% reduction against LLM (p = 0.043), LLM a 52.3% reduction against UNSEEN (p < 0.001). Self-ratings (n=33): 18 rated SELF and LLM the same, 12 rated SELF higher, 3 rated LLM higher. Ten participants checked generated code only superficially ("I just said: tests pass, zap, done. That's a problem for my future self.").
- Oertel et al. discussion: "Cognitive debt is real, but less pronounced for small tasks." Conclusion: "developers are generally aware of their weaker understanding of generated code." Threats: mutation finding may measure recall rather than comprehension; chat only, no agentic tools; at most n = 35.
- Qiao et al. abstract (v3): "Despite significant performance improvements with Copilot, participants showed no corresponding improvement in overall comprehension (p = 0.59)". Higher-comprehension participants "performed write-then-view transitions 4.7 times more often than participants with lower comprehension (p = 0.001)." "Successful task completion does not reliably indicate code comprehension." Category estimates (positive for what and where to modify, negative for explaining how code works and predicting effects) did not survive multiple-comparison correction.
- Qiao et al. results: Copilot cut Task 1 time by 50.7% (632 s vs 1,282 s, p < 0.0001) and raised tests passed from 4.2 to 7.2 (71.4%, p = 0.004). Participants said Copilot "did not help them understand the application codebase"; one said "codebase understanding comes after working with it for a bit."
- Balepur et al. abstract: agents "aid initial task completion" but "harm users' code comprehension and thus do not prepare users to extend their code without agents"; Figure 1 caption reports comprehension harm at p < 0.002, Cohen's d > 0.80. Agent users extend their code better overall, "but this reverses when controlling for initial task accuracy". "Low-effort agent interaction types, like copy+paste prompts and auto-accepted edits, are linked with lower comprehension". "Despite self-reported weaker understanding, users still prefer coding agents because they are quick and easy to use."
- Balepur et al. Table 2: mean comprehension for agent users who auto-accepted edits was 0.615 (background score 0.603, n=6) versus 0.777 for those who accepted each file after review (background 0.714, n=7). The higher-comprehension reviewers also had higher background ability, and section 4.2 reports background "strongly predicts comprehension across groups", so the review effect is confounded. Table 1: users who turned criteria into code syntax in prompts had the best comprehension (0.743, n=9).
- Balepur et al. limitations: CS students and two website tasks only; restricted interface; LLM-generated questions and LLM scoring; short-term productivity may be enough in cases "such as personal projects just for fun".
- Ahmad abstract: comprehension debt is "the growing gap between what a development team knows about its codebase and what it actually needs to understand in order to maintain and modify it effectively." Four accumulation patterns: "(1) AI-as-black-box code acceptance, (2) context-mismatch debt, (3) dependency-induced atrophy, and (4) verification-bypass"; one mitigating pattern, "using GenAI as a comprehension scaffold". CD "resides in the collective cognition of development teams rather than in the codebase itself."
- Ahmad on attribution: "The CD term was introduced by Jason Gorman", citing Gorman (2025), 'Comprehension Debt: The Ticking Time Bomb of LLM-...'. Gorman's post itself was not opened, so the coinage claim rests on Ahmad's citation.
- Ahmad recommendations: "Verification is a competence, not merely a behavior"; sprint retrospectives "should include a structured comprehension surfacing component" asking teams to identify insufficiently understood parts of the codebase, followed by pair programming, code walkthroughs or documentation; assessment should reward the process, for example oral code walkthroughs and re-implementation exercises.

**Sources opened**

- Oertel, J., Kluender, J. and Hebig, R. (2026). The Comprehension Gap in LLM-Assisted Software Development: An Experiment. arXiv:2611.24216v1. https://arxiv.org/pdf/2611.24216 (full PDF read via text extraction: abstract, results, discussion, threats, conclusion).
- Qiao, Y., Shihab, M. I. H., Haque, S. and Hundhausen, C. Faster but Not Wiser: GitHub Copilot Decouples Programming Performance from Code Comprehension in Brownfield Tasks. arXiv:2511.02922 (v3, 27 September 2026). Abstract page https://arxiv.org/abs/2511.02922 (version history read) and full PDF https://arxiv.org/pdf/2511.02922 (read via text extraction: abstract, participants, results, discussion).
- Balepur, N., Baumler, C., Chen, V., Choi, E., Rudinger, R. and Boyd-Graber, J. (2026). (Im)Paired Programming: Coding Agents Improve Productivity but Harm Understanding. arXiv:2607.26375. Abstract page https://arxiv.org/abs/2607.26375 (date and comment read) and full PDF https://arxiv.org/pdf/2607.26375 (read via text extraction: abstract, sections 3 to 5, tables 1 and 2, limitations).
- Ahmad, M. O. (2026). Comprehension Debt in GenAI-Assisted Software Engineering Projects. arXiv:2604.13277v1; formatted for EASE 2026. https://arxiv.org/pdf/2604.13277 (full PDF read via text extraction).

**Evidence domain**

software (with education settings: Qiao, Balepur and Ahmad study students)

**Counter evidence**

Samples are small (15, 35, 54) and mostly students; three of four are preprints, and none runs longer than a single session except Ahmad's self-reported diaries. Oertel finds generated code is understood far better than unseen code and the gap is "less pronounced for small tasks"; most participants rated their understanding of both the same. Oertel's measure may capture recall rather than comprehension. Qiao finds no significant comprehension loss either (p = 0.59 is no improvement, not a decline), and its behavioural split is post hoc and correlational. In Balepur, agent users did extend their code better on raw scores; the disadvantage appears only after controlling for initial accuracy, and the file-by-file review advantage is confounded with background skill. All three experiments test chat or a restricted agent, not the workflows of professional teams on their own products. Ahmad's patterns come from student self-reports in one course.

### Practice

**Knowledge layer**

Code mechanics and codebase structure (where to change, how parts interact). None of the four measures product, customer or domain knowledge.

**Failure modes**

Accepting AI edits without review, pasting task criteria straight into prompts, and iterative AI debugging loops go with lower comprehension (Balepur; Oertel's 'spiral'). Passing tests is taken as understanding ("tests pass, zap, done", Oertel; task success does not indicate comprehension, Qiao). Students least able to verify AI output are the most reliant on it, so errors surface late at integration or runtime (Ahmad). People notice weaker understanding but keep choosing the agent because it is quick (Balepur).

**Leader action**

Measure comprehension separately from delivery, since task success and speed do not signal understanding (Qiao). Expect engineers to review each AI change rather than auto-accept, and to prompt with specifics rather than pasted criteria (Balepur, with the confound noted). Add a comprehension-surfacing step to retrospectives that names poorly understood code, then fix it with pairing, walkthroughs or docs (Ahmad). Use walkthroughs or explain-back checks on AI-written code for people new to an area (Ahmad; Oertel's engagement finding).

### Essay

**Essay relevance**

Medium to high. Use them as a cluster showing the same pattern across settings: AI raises output, comprehension does not follow, engagement style decides the gap. Each alone is small and student-heavy, so do not lean on any single figure. Ahmad gives a usable definition and the Gorman attribution (via citation).

### Uncertain fields (omitted)

- costs
- diataxis_fit

## Explanation gates and explain-before-merge

### Basic

**Description**

Requiring the person who brings AI-generated code into a codebase to explain what it does, and why, before it is merged. The tested form is Sankaranarayanan's 'Explanation Gate' (arXiv 2602.20206), an IDE plugin that blocks applying AI-generated code until an LLM judge rates the learner's written explanation at SOLO level 3 (relational: cause and effect, why it works). The practitioner form is Simon Willison's golden rule: do not commit code you could not explain to someone else. The organisational backdrop is code review research showing review already works as a knowledge-transfer channel (Bacchelli and Bird 2013 at Microsoft; Sadowski et al. 2018 at Google), a channel that weakens when the author did not write the code.

### Evidence

**Evidence type**

measured (one preprint experiment on novices; two peer-reviewed industrial code review studies, mostly qualitative and survey based) plus practitioner advice (Willison)

**Sample and design**

Sankaranarayanan (arXiv 2602.20206, v1 22 Feb 2026, v2 31 Mar 2026): single-author preprint; the HTML header names the 13th ACM Conference on Learning at Scale (June 2026, Seoul) but carries a placeholder DOI (XXXXXXX.XXXXXXX) and ISBN, so peer-reviewed acceptance is not confirmed. Between-subjects experiment, N = 78 US participants (53 CS or STEM undergraduates via Prolific, 25 recent bootcamp graduates via UserInterviews.com), stratified random assignment, n = 26 per group: manual control, unrestricted AI (Cursor with Claude 3.5 Sonnet), and scaffolded AI (Explanation Gate with a GPT-4o judge). One two-hour remote session: 90-minute React build, then a 30-minute AI-free repair of an injected regression in the participant's own code. Willison (blog, 19 March 2025): personal practitioner rule, no data. Bacchelli and Bird (ICSE 2013, peer reviewed): qualitative and survey study at Microsoft; observations and semi-structured interviews, card sort of 570 review comments, surveys of 165 managers (28% response) and 873 programmers (44% response). Sadowski, Söderberg, Church, Sipko and Bacchelli (ICSE-SEIP 2018, peer reviewed): case study at Google; 12 semi-structured interviews, a survey with 44 valid responses (45% response rate), and review-tool logs for 9 million reviewed changes over two years.

**Key findings**

- Sankaranarayanan, abstract (arXiv 2602.20206v2): both AI groups 'significantly outperformed the manual control on functional utility (p < .001) and did not differ from each other (p = .64), yet unrestricted AI users suffered a 77% failure rate on a subsequent 30-minute AI-blackout maintenance task, vs. only 39% in the scaffolded group.'
- Sankaranarayanan, section 4.2: repair success was manual 18/26 (69.2%), unrestricted AI 6/26 (23.1%), scaffolded AI 16/26 (61.5%); chi-square(2) = 13.8, p = .001, V = 0.42. Note that the manual group repaired at least as well as the gated group.
- Sankaranarayanan, section 4.1: mean functional utility was 65.2% manual, 92.4% unrestricted, 89.1% scaffolded. The gate cost time: total time on task 48.2 minutes unrestricted versus 64.6 minutes scaffolded (p < .001, d = 1.52), with gate friction at a median of 14.2 minutes.
- Sankaranarayanan, section 3.4.2: the repair task was 'a structural regression of the participant's own existing code' (stripped await keywords and deleted rollback logic), so it tested whether people understood code they had already shipped, not general debugging skill.
- Sankaranarayanan, section 4.6: 412 explanation attempts over 172 gate encounters; on average 2.4 attempts (SD 1.1) to reach SOLO level 3; 62% of rejected attempts were 'tautological', repeating the AI's prompt or variable names without causal explanation.
- Sankaranarayanan, section 4.3: the 6 unrestricted-AI participants who fixed the bug used a mean of 4.2 explanatory prompts per session against 0.4 for those who failed; the author calls these users consultants rather than contractors ('a consultant rather than a contractor', abstract).
- Sankaranarayanan, section 4.5: 72% of gated participants initially called the gate 'annoying' or 'an obstacle'; 64% of those who fixed the bug said the gate was the only reason they knew where to look.
- Sankaranarayanan, section 6.2: 'for expert developers, who already possess robust internal mental models, the Explanation Gate would represent purely extraneous load with no germane benefit' is raised as a possibility; section 6.4 says the study measures 'an acute form of debt incurred within one session'.
- Willison, 'Not all AI-assisted programming is vibe coding (but vibe coding rocks)', 19 March 2025: 'My golden rule for production-quality AI-assisted programming is that I won't commit any code to my repository if I couldn't explain exactly what it does to somebody else.' He defines vibe coding as 'building software with an LLM without reviewing the code it writes'.
- Willison, 'Vibe coding and agentic engineering are getting closer than I'd like', 6 May 2026: 'I'm not reviewing every line of code that they write anymore, even for my production level stuff', and 'if I haven't reviewed the code, is it really responsible for me to use this in production?'
- Bacchelli and Bird (ICSE 2013), abstract: 'while finding defects remains the main motivation for review, reviews are less about defects than expected and instead provide additional benefits such as knowledge transfer, increased team awareness, and creation of alternative solutions'; 'code and change understanding is the key aspect of code reviewing'.
- Bacchelli and Bird, section D: 'All the interviewees but one motivated their code reviews also from a learning, or "knowledge transfer," perspective'; review is 'a learning opportunity for both the author of the change and the reviewers'. In the survey, programmers ranked knowledge transfer as their first motivation in 73 cases (8%), second in 119 (14%), third in 141 (16%). Only 12 of 570 comments were specifically about knowledge transfer, and the authors say learning outcomes are 'difficult to observe from traces in reviews'.
- Sadowski et al. (ICSE-SEIP 2018), section 4: four expectation themes, 'education, maintaining norms, gatekeeping, and accident prevention'; 'the main focus at Google, as explained by our participants, is on education as well as code readability and understandability'.
- Sadowski et al., section 7.3 'Knowledge spreading': 'Developers at Google who have started within the past year typically have more than twice as many comments per change'; the authors postulate this reflects 'reviewers needing to ask fewer questions as they build familiarity with the codebase' and 'corroborates the hypothesis that the educational aspect of code review may pay off over time'. Files seen (edited or reviewed) grow with tenure and exceed files edited. Developers spend an average of 3.2 hours a week (median 2.6) reviewing; median change size is 24 lines.

**Sources opened**

- Sankaranarayanan, S. (2026). 'Mitigating "Epistemic Debt" in Generative AI-Scaffolded Novice Programming using Metacognitive Scripts'. arXiv:2602.20206v2 [cs.SE]. https://arxiv.org/abs/2602.20206 (abstract page) and https://arxiv.org/html/2602.20206v2 (full HTML text read: methods, results, discussion, threats to validity).
- Willison, S. (19 March 2025). 'Not all AI-assisted programming is vibe coding (but vibe coding rocks)'. https://simonwillison.net/2025/Mar/19/vibe-coding/ (full post read).
- Willison, S. (6 May 2026). 'Vibe coding and agentic engineering are getting closer than I'd like'. https://simonwillison.net/2026/May/6/vibe-coding-and-agentic-engineering/ (full post read).
- Bacchelli, A. and Bird, C. (2013). 'Expectations, Outcomes, and Challenges of Modern Code Review'. Proc. ICSE 2013, pp. 712-721, DOI 10.1109/ICSE.2013.6606617. Microsoft Research abstract page https://www.microsoft.com/en-us/research/publication/expectations-outcomes-and-challenges-of-modern-code-review/ and full-text PDF (course copy) https://web.eecs.umich.edu/~weimerw/2018-481/readings/codereview.pdf (full PDF text read).
- Sadowski, C., Söderberg, E., Church, L., Sipko, M. and Bacchelli, A. (2018). 'Modern Code Review: A Case Study at Google'. Proc. ICSE-SEIP 2018, DOI 10.1145/3183519.3183525. https://sback.it/publications/icse2018seip.pdf (full PDF text read).

**Evidence domain**

software (novice programming education for the gate experiment; industrial software teams for the code review studies)

**Counter evidence**

The gate evidence is one single-author preprint, one session, one React task, novices only, and not yet confirmed as peer reviewed (placeholder DOI). The author concedes the gate might be 'purely extraneous load' for experts and cannot rule out that friction itself, rather than explaining, drove the effect. Manual coders repaired the bug at least as often as gated users (69.2% vs 61.5%). The effect sizes are very large for n = 26 per group, and the paper has not been independently replicated. Willison, the source of the explain-before-commit rule, wrote in May 2026 that he no longer reviews every line agents write, even for production work, which shows how hard the rule is to hold under time pressure. On the review side, Bacchelli and Bird found knowledge transfer was rarely visible in comments (12 of 570) and did not measure whether learning actually happened; Sadowski et al.'s tenure trend is correlational and the educational reading is the authors' postulate.

### Practice

**Knowledge layer**

code mechanics and design rationale (the gate rubric asks why code works and how components interact); reviews add team conventions, system design and awareness of other parts of the codebase

**Costs**

Time: about 14 minutes median friction per 90-minute build in the experiment, roughly a third more total time than unrestricted AI use. Goodwill: 72% of gated users first found it annoying. Money: small (an LLM judge call per gate). Reviewer time if the explanation goes to a human: Google developers already spend around 3 hours a week reviewing.

**Failure modes**

Tautological explanations that restate the code or prompt (62% of rejected attempts in the experiment); gaming the judge or bypassing the gate (the plugin needed save interception and file watchers to stop bypasses); the explanation becomes a box-ticking ritual or is itself written by an AI; the gate is felt as pure overhead by experienced engineers; the rule erodes as agents prove reliable (Willison's 'normalization of deviance'); review stops transferring knowledge when reviewers skim agent diffs.

**Diataxis fit**

An explanation written at merge time is a small Diátaxis explanation (the why, the causal logic) attached to a change. It is not a tutorial or how-to. The best explanations can be promoted into the team's explanation pages; recurring weak explanations show where explanation docs are missing.

**Leader action**

Make 'can you explain it' an explicit merge criterion for AI-assisted changes: a PR description written by the author, in their own words, covering what changed, why it works, and what would break. Ask reviewers to probe the explanation rather than only the diff, and treat review as a teaching channel, especially for people in their first year. Fade the requirement for engineers who show they own an area, rather than applying it uniformly.

### Essay

**Essay relevance**

High. It is the closest thing to a controlled test of explain-before-merge with AI code, it pairs with a well-known practitioner rule, and the Google and Microsoft studies show review already carries knowledge transfer. Caveat it clearly: novice-only preprint.

## Generated comprehension questions on own code

### Basic

**Description**

Automatically asking people questions about code they have just submitted (Questions about Learners' Code, QLCs) to check whether working code is matched by understanding. Aalto University's work generated simple QLCs from each student's own program using templates and static analysis; Strathclyde's AutoMCQ uses GPT-4o mini to write multiple-choice comprehension questions from the student's submission, the exercise text and target topics. Passing tests is treated as necessary but not sufficient: the questions probe whether the author can say what their own code does.

### Evidence

**Evidence type**

measured (correlational studies and a deployment study in university programming courses); no experiment on professionals or pull requests

**Sample and design**

Lehtinen, Lukkarinen and Haaranen (ITiCSE 2021, peer reviewed): open online introductory course at Aalto, fall 2020; 146 students answered the enrolment survey and 125 (86%) gave research consent; open-ended QLCs at three exercises, inductive content analysis plus Mann-Whitney comparisons with course points and retention; observational. Lehtinen, Seppälä and Korhonen (ITiCSE 2023, peer reviewed): 12-week 5 ECTS engineering programming course, spring 2021; 324 volunteers, 291 analysed after excluding 33 who did not complete the task; rainfall problem; 2 to 3 template-generated multiple-choice QLCs per passing submission (qlcpy library); Mann-Whitney U tests with Bonferroni correction; observational. Goodfellow, Booth, Fagan and Lambert (ITiCSE 2025 V. 2, two-page tool paper): describes AutoMCQ, no sample size or accuracy data. Goodfellow, Lambert, Booth and Fagan (Human-Centric Intelligent Systems, 2026, peer reviewed, received 28 Nov 2025, accepted 13 Apr 2026): pilot in which authors checked 72 generated questions, then a full-scale deployment in an introductory Java class of 239 students (134 of whom generated 4,704 questions), with usage logs, comparison of class test means with the previous year, and an end-of-class survey (16 completions). No control group.

**Key findings**

- Lehtinen et al. 2021, abstract: 'One third of the students struggled to explain their own program code', and 'answering properly aligned QLCs correctly has stronger correlation with student success and retention than merely submitting a correct program.'
- Lehtinen et al. 2021, section 4: for exercise E1 (functions), among students whose programs passed the tests, those who answered QLCs correctly had higher median success (0.98 vs 0.50; Mann-Whitney U = 299, n1 = 27, n2 = 45, p < .001) and retention (0.75 vs 0.33; p = .008). For E2 (loops) the differences were not significant (p = .483 and p = .514). The paper says it aims to report 'potential and correlations of QLCs and not to validate instruments or causalities.'
- Lehtinen et al. 2023, abstract: the rainfall problem 'was solved by 90% of the students. The QLCs generated from each passing submission were kept intentionally simple, yet 27% of the students failed in at least one of them' (79 of 291).
- Lehtinen et al. 2023, Table 2: students who got the try-except question (which lines can enter an except block) wrong had lower median course points (4227.5 vs 5366, n wrong = 36, p = .011); those who got the purpose-of-a-line question wrong also scored lower (3941 vs 5348, n wrong = 10, p = .006); the variable-name question showed no difference (p = .556). Bonferroni threshold was .017.
- Lehtinen et al. 2023, threats to validity: 'we did not interview the students to discover why they answered as they did'; possible selection bias; 'the population who answered incorrectly to Q3 is small'. Conclusion: QLCs are 'a promising new question type to give early warnings', and AI code generation tools are 'likely to exacerbate the problem further.'
- Goodfellow et al. ITiCSE 2025: AutoMCQ sends GPT-4o mini the exercise text, topics, provided skeleton code and the student's submitted code, and shows the questions inside CodeRunner on Moodle. Each set carries the note 'These questions were generated by AI. Therefore, questions generated may be incorrect' and a 'This question doesn't seem right' option that can trigger a lecturer check. The conclusion says 'a larger study would be needed to formally prove this.'
- Goodfellow et al. 2026, pilot: 'only 1 question out of the generated 72 questions was incorrect'; four questions cost around $0.0002 with GPT-4o mini.
- Goodfellow et al. 2026, full-scale study: '4704 GenAI multiple choice questions were generated by 134 students at a total cost of $0.5'; students flagged 57 (1.2%), of which 'only 1 was completely incorrect'; LLM cross-checking suggested most questions were correct, 'although incorrect questions were not always identified by students'.
- Goodfellow et al. 2026, outcomes: engagement with GenAI quizzes fell from 51 to 63% of the class in the first three quizzes to 36 to 41% in the last three; class test averages rose 3% and 4% on the previous year, which the authors call 'negligible'.
- Goodfellow et al. 2026, survey (n = 16): 13/16 (81%) said the questions helped them understand their code; 11/16 said (recorded here as 63%, but 11/16 is 69%; check the paper before using either figure) they helped identify misunderstandings; 15/16 (94%) said they adequately tested understanding. The paper reports the denominator two ways ('22 students participated, with 16 completing the survey' and 'Despite 134 participants beginning the survey, only 16 completed it') and warns results are 'possibly overly positive due to selection bias'.
- Goodfellow et al. 2026: 'As we cannot currently guarantee the quality or relevance of these questions, we would only use them for formative assessment, or for the identification of opportunities for early intervention.'
- Lehtinen, Koutcheme and Hellas (arXiv 2404.11734, 2024), abstract: GPT-3.5 and GPT-4, asked QLCs about code they had written, 'easily succumb to similar errors that have previously been recorded for novice programmers.'

**Sources opened**

- Lehtinen, T., Lukkarinen, A. and Haaranen, L. (2021). 'Students Struggle to Explain Their Own Program Code'. ITiCSE 2021, DOI 10.1145/3430665.3456322. arXiv:2104.06710, https://arxiv.org/pdf/2104.06710 (full PDF text read).
- Lehtinen, T., Seppälä, O. and Korhonen, A. (2023). 'Automated Questions About Learners' Own Code Help to Detect Fragile Knowledge'. ITiCSE 2023, DOI 10.1145/3587102.3588787. arXiv:2306.16267, https://arxiv.org/pdf/2306.16267 (full PDF text read).
- Goodfellow, M., Booth, R., Fagan, A. and Lambert, A. (2025). 'AutoMCQ: Automatically Generate Code Comprehension Questions using GenAI'. ITiCSE 2025 V. 2 (2 pages). arXiv:2505.16430, https://arxiv.org/pdf/2505.16430 (full PDF text read).
- Goodfellow, M., Lambert, A., Booth, R. and Fagan, A. (2026). 'From Code to Questions: Leveraging Generative AI to Support Code Comprehension in Introductory Programming'. Human-Centric Intelligent Systems, DOI 10.1007/s44230-026-00150-9. Strathprints PDF: https://strathprints.strath.ac.uk/96355/1/Goodfellow-etal-HCIS-2026-leveraging-generative-AI-to-support-code-comprehension-in-introductory-programming.pdf (full PDF text read).
- Lehtinen, T., Koutcheme, C. and Hellas, A. (2024). 'Let's Ask AI About Their Programs: Exploring ChatGPT's Answers To Program Comprehension Questions'. arXiv:2404.11734, https://arxiv.org/abs/2404.11734 (abstract only).

**Evidence domain**

education (university introductory and second programming courses)

**Counter evidence**

All evidence is from students on small exercises, not professionals, pull requests or AI-generated production code. The Aalto findings are correlational: they show QLCs detect weak understanding, not that answering them builds it, and the 2021 effect held for one of two exercises. Strathclyde's test score gain was 'negligible', there was no control group, engagement fell over the term, and the survey had 16 completions with acknowledged selection bias. Generated questions can be wrong, and students rarely spot which ones (of 57 flags only 1 question was actually incorrect, while incorrect questions also went unflagged). LLMs themselves make novice-like errors when answering QLCs about their own code (Lehtinen, Koutcheme and Hellas 2024), which is a reason to check generated question keys.

### Practice

**Knowledge layer**

code mechanics (variables, control flow, exception paths, the purpose of a line); little product or domain knowledge as studied

**Costs**

Money is trivial: about $0.50 for 4,704 questions with GPT-4o mini. Time: a few minutes per submission for the answerer. Goodwill: falling engagement when optional, risk of annoyance or distrust if questions are wrong; staff time to check flagged questions.

**Failure modes**

Wrong or off-topic generated questions that learners cannot recognise, which can make them doubt correct understanding; shallow questions that test terminology (the variable-name QLC did not predict anything); engagement decays when voluntary; answers looked up or answered by an AI; turning a formative check into a graded gate invites box-ticking; questions about code mechanics miss the product and domain reasons behind the change.

**Diataxis fit**

A diagnostic rather than a documentation type. It sits closest to tutorials (practice with feedback) and can link wrong answers to explanation or reference pages; recurring wrong answers show which explanation pages are missing or weak.

**Leader action**

Pilot a lightweight, formative check on AI-assisted pull requests: generate three to five questions from the diff and surrounding code (what happens on this error path, what does this line do here), have the author answer without the agent, and show answers to the reviewer. Keep it ungraded, add a 'this question is wrong' button, and use patterns of wrong answers to direct pairing or explanation docs rather than to judge individuals. Treat it as an extrapolation from education research and measure whether it helps.

### Essay

**Essay relevance**

Medium to high. The 'passing tests but cannot explain the code' finding maps neatly onto agent-written pull requests and the cost figures remove the money objection, but the evidence is student-only and correlational, so it supports a pilot rather than a mandate.

## Learning by teaching and teach-backs

### Basic

**Description**

Learning material by preparing to teach it and then actually explaining it to someone else, live or on video. Educational psychology splits this into three parts that may each help: preparing to teach, generating an explanation for others, and interacting with the audience (Fiorella 2023). In a team the equivalent is a teach-back: an engineer who built or changed something explains it to colleagues, ideally from memory and with questions afterwards.

### Evidence

**Evidence type**

measured (a meta-analysis of 28 experimental studies plus laboratory experiments, summarised in a peer-edited review chapter)

**Sample and design**

Fiorella, 'Learning by Teaching' (2023): narrative review chapter in 'In Their Own Words' (APA Division 2, eds Overson, Hakala, Kordonowy and Benassi); not a systematic review. Kobayashi (2019), Japanese Psychological Research 61(3), 192-203 (online August 2018): meta-analysis of 28 studies comparing preparing to teach, and teaching after preparing, against studying without teaching expectancy; effect sizes as Hedges' g. Fiorella and Mayer (2013, Contemporary Educational Psychology; 2014, Contemporary Educational Psychology 39(2), 75-85): series of laboratory experiments with college students learning a Doppler effect lesson, comparing expecting a test, expecting to teach, and actually teaching by recording a video lecture for a fictitious student, with immediate and delayed comprehension tests; sample sizes not confirmed because the journal pages could not be opened. Koh et al. (2018): follow-up experiment using the same materials, teaching from memory versus with notes (described in Fiorella 2023 only). Populations are almost entirely students on short conceptual lessons.

**Sources opened**

- Fiorella, L. (2023). 'Learning by Teaching'. In C. E. Overson, C. M. Hakala, L. L. Kordonowy and V. A. Benassi (eds), In Their Own Words: What Scholars and Teachers Want You to Know About Why and How to Apply the Science of Learning in Your Academic Setting. Division 2, American Psychological Association. UNH-hosted PDF: https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-learning-by-teaching-fiorella.pdf (full PDF text read).
- Kobayashi, K. (2019). 'Learning by Preparing-to-Teach and Teaching: A Meta-Analysis'. Japanese Psychological Research, 61(3), 192-203. DOI 10.1111/jpr.12221. Publisher-deposited abstract read via Crossref metadata (https://api.crossref.org/works/10.1111/jpr.12221); the Wiley page returned 403, so the full text was not read.
- Fiorella, L. and Mayer, R. E. (2013). 'The relative benefits of learning by teaching and teaching expectancy'. Contemporary Educational Psychology. DOI 10.1016/j.cedpsych.2013.06.001. Not opened (ScienceDirect blocked automated access); findings taken from Fiorella (2023).
- Fiorella, L. and Mayer, R. E. (2014). 'Role of expectations and explanations in learning by teaching'. Contemporary Educational Psychology, 39(2), 75-85. DOI 10.1016/j.cedpsych.2014.01.001. Not opened (ScienceDirect presented a CAPTCHA); findings taken from Fiorella (2023).

**Evidence domain**

education (mostly college students learning maths and science concepts)

### Practice

**Knowledge layer**

design rationale and product or domain knowledge (best for understanding how a system works); less useful for isolated facts such as API names

**Costs**

Time to prepare and present (a short recorded walkthrough or a 15 to 30 minute session) plus audience time. Goodwill: anxiety about teaching can cancel the benefit, so it needs to feel low stakes. Little money.

**Failure modes**

Knowledge-telling: the presenter reads the code or slides back rather than explaining why; teaching from notes or AI-written material removes the retrieval benefit; audiences ask shallow questions; high-stakes framing creates anxiety; one-off talks that are never revisited; written-only explanations with no audience may add little.

**Diataxis fit**

A teach-back produces Diátaxis explanation content (how and why the system works). A recorded session or its write-up can become an explanation page; it should not be confused with a tutorial or a how-to guide.

**Leader action**

Build regular, low-stakes teach-backs into the delivery cycle: whoever shipped a significant AI-assisted change explains it to the team from memory, with a short question period, and the explanation is recorded or written up as an explanation page. Model good questions (why this design, what breaks if) so sessions build knowledge rather than recite it, and rotate presenters so knowledge spreads.

### Essay

**Essay relevance**

High. It has the strongest learning-science base of the practices considered (medium effects, with actual teaching beating mere preparation), and it gives leaders a cheap ritual that restores the learning an agent took away. Note the student-only evidence and the boundary conditions.

### Uncertain fields (omitted)

- counter_evidence
- key_findings

## Human-written decision records and explanation pages

### Basic

**Description**

Short, human-written records of why the system and product are the way they are: architecture decision records (ADRs) in Nygard's format, explanation pages and other rationale artefacts. Storey calls the lack of these 'intent debt'. With agents writing most code, the code no longer carries the author's intent through naming and design, so the why has to be written down on purpose by a person at the moment a decision is made. The same artefacts now serve two readers: developers rebuilding understanding and agents that load repository context files (AGENTS.md, CLAUDE.md). The evidence says agents benefit mainly from short, non-obvious requirements, and that AI-generated documentation risks giving the appearance of understanding without the work.

### Evidence

**Evidence type**

practitioner advice and proposal (Nygard, Storey, Thoughtworks podcast), with measured evidence only on agent context files and on ADR adoption in open source

**Key findings**

- Nygard 2011: a newcomer 'may be perplexed, baffled, delighted, or infuriated by some past decision' and without the reasoning can only accept or reverse it blindly: 'It's better to avoid either blind acceptance or blind reversal.' Format: Title, Context, Decision, Status, Consequences, kept 'in the project repository under doc/arch/adr-NNN.md'. 'The whole document should be one or two pages long.' He argues 'Large documents are never kept up to date' and 'Nobody ever reads large documents, either.' Experience: 'early feedback from both clients and developers has been quite positive.'
- Storey 2026: 'intent debt refers to the absence or erosion of explicit rationale, goals, and constraints that guide how a system evolves.' 'Before reliance on generative AI, source code often captured human intent through naming and design. But when code is generated by AI, intent may need to be deliberately articulated.' 'Intent is best captured at the moment key decisions are made, as recovering it later can be difficult and sometimes impossible.'
- Storey 2026 names ADRs directly: 'Architectural Decision Records (ADRs) capture what was decided, why, and what was not done', and lists context engineering artefacts (skills, agent instructions, playbooks) as 'artifacts to be used by both humans and agents.' She adds these 'cannot replace the hard human work of making decisions'.
- Storey 2026, implications: 'Treat understanding as a deliverable' and 'Resist the automation of understanding': using AI to write documentation 'substitutes the appearance of understanding for the real thing and makes cognitive debt harder to detect.' Her diagnostic signs of intent debt include agents that 'produce solutions that are technically correct but miss the point'.
- Thoughtworks podcast (Ryan and Waterhouse, 2025): 'An LLM is a type of audience' and 'prompting is a form of documentation'. Waterhouse: 'I also want to retain all of the false starts and dead ends' because 'That dead end is still valuable information'; documentation lets others 'figure out what you were thinking'. She warns LLM output about intent is only what is 'statistically probable'.
- Gloaguen et al. 2026: 'providing context files does not generally improve task success rates, while increasing inference cost by over 20% on average', for both LLM-generated and developer-committed files. 'Repository overviews, although popular and recommended by model providers, are not helpful'; context files are 'useful for specifying non-standard coding practices'.
- Chatlatanagulchai et al.: agent context files are 'not static documentation' and grow through frequent small additions; most specify testing (75.9%), implementation details (70.8%) and architecture (68.1%); few cover security (14.8%) or performance (14.5%). Rationale and product intent are not reported as a category.
- de Santana Junior et al. (ICSA 2026): of about 5,800 ADRs in 921 repositories, 'approximately 3,674 (about 63%) were opened directly with a status of "accepted"', so the record often follows the decision rather than capturing deliberation.

**Sources opened**

- Nygard, M. (15 November 2011). Documenting Architecture Decisions. Cognitect blog. Full post read: https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions
- Storey, M.-A. (2026). From Technical Debt to Cognitive and Intent Debt: Rethinking Software Health in the Age of AI. arXiv 2603.22106 (v4, 6 April 2026). Abstract page and full PDF read: https://arxiv.org/abs/2603.22106
- Thoughtworks Technology Podcast (24 July 2025). Caring about documentation in the LLM era. Lilly Ryan with Heidi Waterhouse. Episode page and transcript read: https://www.thoughtworks.com/en-us/insights/podcasts/technology-podcasts/caring-documentation-llm-era
- Gloaguen, T., Mündler-Sasahara, N., Müller, M. N., Raychev, V., and Vechev, M. (2026). Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents? arXiv 2602.11988 (v3, 29 September 2026). Abstract read: https://arxiv.org/abs/2602.11988
- Chatlatanagulchai, W., Li, H., Kashiwa, Y., et al. (2025, v2 2026). Agent READMEs: An Empirical Study of Context Files for Agentic Coding. arXiv 2511.12884. Abstract read: https://arxiv.org/abs/2511.12884
- de Santana Junior, E. G., Figueiredo, G. B., Peixoto, M., Araujo, F., et al. (2026). Architecture Decision Records: Adoption, Impact, and Developer Engagement in Open-Source Software. ICSA 2026 research papers. Conference abstract page read: https://conf.researchr.org/details/icsa-2026/icsa-2026-papers/34/Architecture-Decision-Records-Adoption-Impact-and-Developer-Engagement-in-Open-Sou

**Evidence domain**

software

### Practice

**Knowledge layer**

design rationale primarily; also domain rules and product intent (goals, constraints, non-functional requirements)

**Costs**

Time: an ADR is one or two pages written when the decision is made, perhaps 30 to 60 minutes. Ongoing cost of superseding stale records. Context files add over 20% agent inference cost per task when bloated (Gloaguen et al.). Goodwill risk if records become a bureaucratic gate.

**Failure modes**

Records written after the fact as a formality (most open-source ADRs start as 'accepted'). Agent-drafted ADRs and explanation pages that look complete but no human did the thinking (Storey's 'appearance of understanding'). Large documents nobody reads or updates (Nygard). Context files stuffed with repository overviews that agents do not need and humans never read. Dead ends and rejected options deleted, losing the most useful part (Waterhouse). Practice abandoned after a handful of records.

**Diataxis fit**

ADRs and rationale pages are Diátaxis explanation: the why, alternatives and consequences. This is the quadrant an agent cannot recover from code and the one Storey's intent debt describes. Agent context files are closer to how-to and reference for the agent; the evidence suggests keeping them to minimal, non-standard requirements and linking out to explanation pages rather than restating them. For a team with strong onboarding, the ongoing gap is explanation written as decisions happen, not more tutorials.

**Leader action**

Require a short human-written decision record (context, decision, rejected options, consequences) for any product or architecture decision an agent will build on, written when the decision is made, by the person who made it, and kept in the repository. Do not let agents draft the rationale section. Keep agent context files short and point them at the decision records. Review the records in demos or retros so others rebuild the reasoning, and keep rejected options visible.

### Essay

**Essay relevance**

High. Storey's intent debt gives the essay its vocabulary, and Nygard's 2011 'blind acceptance or blind reversal' line is a vivid hook. The AGENTS.md evaluation adds a useful twist: writing for agents is not the same as writing for understanding. Note that the learning benefit of writing records is argued, not measured.

### Uncertain fields (omitted)

- counter_evidence
- sample_and_design

## Expert-curated code and product tours

### Basic

**Description**

Step-by-step guided paths through a codebase (and, in Storey's version, through user needs, design decisions, code, tests and open questions) that an expert chooses and narrates, with AI used to draft, check for staleness or suggest stops. LACY, built with the appliance maker Beko, compared expert-curated AI-assisted tours with tours a learner generates with AI alone and found much better quiz scores for the expert-curated ones, even though learners did not feel the difference. Storey's Cognitive Tours keeps humans as authors on purpose, arguing that choosing and explaining the stops is where understanding is built. For a team where agents write the code, a tour is a reusable, asynchronous version of the senior walkthrough that also records intent.

### Evidence

**Evidence type**

measured (LACY: small within-subjects industrial case study) and proposal (Cognitive Tours: tool demonstration, no evaluation)

**Sample and design**

LACY (Kara et al., arXiv 2603.25391, accepted at ACM FSE 2026 Industry Track): year-long industry partnership with Beko, then a controlled within-subjects study on Bankhet, a 30K+ line VB.NET finance system from 2007. N = 7: two domain experts (16 and 22 years' experience) and five learners (three new hires, two cross-project developers, mean 4.6 years' programming experience). Each learner did both conditions (expert-guided AI-assisted tour with podcast versus learner-generated AI-only exploratory tour) in sessions of about 60 minutes, order and feature counterbalanced. Outcomes: 10-question quiz, blind expert rubric rating of a verbal explanation, pre and post surveys, interviews. No documentation baseline because none existed; no statistical tests reported. Cognitive Tours (Storey, arXiv 2611.08456, v1 5 November 2026, short version under review at ICSE 2027 Demo Track): 6-page tool demonstration by a single author; the only use reported is the author's own over six months; a proposed evaluation agenda, no user study.

**Key findings**

- LACY abstract: 'Learners using expert-guided tours achieved 83% quiz scores versus 57% for AI-only tours', and 'Experts found tour creation less burdensome than live walkthroughs.'
- LACY results: 'Guided tours yielded +26 percentage points on quizzes (83% vs 57%) and higher expert ratings (79% vs 76.8%), despite being 3–5 steps longer'; guided tours were completed about 10 minutes faster (about 25 versus 35 minutes).
- LACY perception gap: learners 'only moderately agreed that expert curation combined with AI was more valuable than AI alone (M=3.4/5) however, their performance told a different story.' The authors suggest AI-only tours 'produce smooth explanations that feel immediately intuitive, creating a sense of understanding', and that 'organizations that rely on satisfaction ratings alone will systematically undervalue it'.
- LACY expert cost: creating a guided tour took 'approximately 30 minutes of expert time, compared to 20 minutes for a typical live walkthrough', so per-learner expert time falls to 30/N minutes once N learners use it. Pre-study, experts reported 20 to 40 hours per new hire (survey) and interviews cited 10 to 20 hours. With AI assistance, experts spent their effort on 'domain context, design rationale, and organizational knowledge'. Beko has since adopted LACY for onboarding.
- LACY lesson: 'Fully AI-generated documentation can miss tacit knowledge, while purely manual approaches over-rely on time-constrained experts', so experts should 'curate what matters (key components, business logic, intent), while AI operationalizes this guidance'. Also: 'Capture knowledge at natural moments of explanation', for example recording experts during walkthroughs (Voice-to-Tour).
- Cognitive Tours abstract: a 'web-based prototype for creating and following curated paths connecting user needs, design decisions, code, tests, and open questions.' 'AI-assisted skills help audit existing waypoints and tours for possible problems or staleness and suggest candidates for new ones; humans decide what matters, verify relationships, and construct the narrative.' 'This division of work deliberately preserves productive friction'.
- Cognitive Tours: tours are 'human-authored by default'; full automation 'would suppress the understanding they build.' The intended user includes 'the developer themselves who must later make changes'. Storey states the contribution is 'not a validated claim (yet) that tours can reduce or mitigate cognitive or intent debt', though her own six-month use 'exposed a discrepancy between a design decision (captured as an ADR) and a recent implementation choice.'

**Sources opened**

- Kara, Z. B., İsmail, A., Ateş, E., Tamcı, İ. N., İyigün, Z., Aslangül, S. Ş., Devran, Ö., Uçar, B. M., and Tüzün, E. (2026). LACY: Simulating Expert Mentoring for Software Onboarding with Code Tours. arXiv 2603.25391; accepted at ACM FSE 2026 Industry Track. Abstract page and full PDF read (study design, results, threats to validity): https://arxiv.org/abs/2603.25391
- Storey, M.-A. (2026). Cognitive Tours: Making Understanding a Deliverable in AI-Assisted Development. arXiv 2611.08456 (v1, 5 November 2026). Abstract page and full PDF read: https://arxiv.org/abs/2611.08456

**Evidence domain**

software

### Practice

**Knowledge layer**

code mechanics and design rationale (LACY); design rationale, product intent and user needs linked to code (Cognitive Tours)

**Costs**

LACY: about 30 minutes of expert time per tour against 20 minutes per live walkthrough, repaid after two learners. Ongoing cost of keeping tours current as code changes. Tooling: LACY is a VS Code extension built for Beko; Cognitive Tours is a research prototype. Goodwill: curation can feel like a burden for scarce experts.

**Failure modes**

Learners or managers settle for AI-only tours because they feel just as good (LACY's perception gap). Tours go stale as agents change the code. Experts rubber-stamp AI drafts rather than adding domain context and warnings, which removes the value. Tours cover code paths but not why decisions were made. Tours are built once for onboarding and never used again. Curation becomes extra paperwork nobody asked for.

**Diataxis fit**

A tour sits between tutorial and explanation: it is a guided, sequenced path (tutorial form) whose content is mostly the why (explanation). LACY adds quizzes, which bring in retrieval practice. Cognitive Tours explicitly links explanation (rationale, user needs, ADRs) to reference (code and tests). For a team with strong onboarding, tours extend the tutorial and explanation quadrants into ongoing work: each significant feature can leave a short human-curated tour behind.

**Leader action**

Ask the developer or expert who owns a feature to leave a short curated tour linking the user need, decision, code and tests, using AI to draft and check staleness but writing the narrative themselves. Record senior walkthroughs and turn them into tours rather than repeating them. Add a few quiz questions to each tour. Judge tours by comprehension checks, not satisfaction scores, because in LACY learners only moderately rated expert curation as more valuable (M=3.4/5) while their performance favoured it.

### Essay

**Essay relevance**

High for the LACY perception gap (83% vs 57% while learners rated the difference only moderately), which is a concrete, recent, software-specific finding that echoes the retrieval-practice confidence result. Medium for Cognitive Tours as a named direction from a leading researcher; it must be presented as an unevaluated prototype. LACY's tiny sample needs to be stated.

### Uncertain fields (omitted)

- counter_evidence

## Incidents as the classroom

### Basic

**Description**

Using real and simulated production incidents as a structured way to teach engineers how the system and the business actually behave. Google SRE (Site Reliability Engineering book, chapter 28) describes shadow on-call shifts, reverse shadowing, postmortem reading clubs and disaster role play ('Wheel of Misfortune'). Etsy's 2016 Debriefing Facilitation Guide describes facilitated, blameless debriefings whose main output is shared learning ('vicarious experiences'), not remediation tickets.

### Evidence

**Evidence type**

practitioner advice

**Sample and design**

No sample or study design. Both primary sources are practitioner guidance from single organisations (Google SRE teams; Etsy, after four years of running an internal course). Neither is peer reviewed. The SRE book is published by O'Reilly (2016) and is free online; the Etsy guide is a self-published PDF. Related empirical work is small and qualitative: Sillito and Pope (arXiv 2024 preprint, 13 incident reports and seven interviews) and Anandayuvaraj et al. (ICSE 2026, 10 interviews plus five at other organisations).

**Key findings**

- Google SRE, ch. 28 ('Accelerating SREs to On-Call and Beyond', Andrew Widdowson): shadow on-call means copying incoming pages to the newcomer, 'at first only during business hours'. These shifts 'are a great way for a mentor to gain visibility into a student's progress', and the newcomer gets 'a front-row seat to the outage while it unfolds, rather than after the issue is resolved.'
- Google SRE, ch. 28: some teams add reverse shadowing, where 'the experienced on-caller will lurk in the shadows, independently diagnosing the situation' while the newcomer is primary on-call.
- Google SRE, ch. 28: disaster role play is 'commonly referred to as "Wheel of Misfortune" or "Walk the Plank."' The on-callers try to root-cause the issue 'Over the next 30–60 minutes'. 'At its best, these exercises become a weekly ritual in which every member of the group learns something.'
- Google SRE, ch. 28: some teams run 'postmortem reading clubs' and 'tales of fail' gatherings, with 'Regular readings or presentations on outages, including trigger conditions and mitigation steps'.
- Etsy guide (Allspaw, Evans, Schauenberg, 2016): debriefs produce 'thick' descriptions which 'provide a rich source of learning for others in the company, and can help fill a gap in their training that can't otherwise be filled', citing Klein and Hoffman (1993) on 'vicarious experiences'. Debriefing documents 'should be made available, searchable, and shareable.'
- Etsy guide: 'more non-engineers than engineers have taken the course at Etsy, and some of the most insightful debriefings have been facilitated by non-engineers.' The course had been developed over four years.
- Etsy guide: the 'dumb question' tactic 'provides insight to the entire group about the tacit knowledge wrapped up in something that we might talk about or interact with all the time but have very different ideas of what it actually means.'
- Etsy guide: success thresholds are 'Did at least one person learn one thing that will affect how they work in the future?' and 'Did at least half of the attendees say they would attend another debrief in the future?' In a 60-minute debrief, timeline reconstruction 'can easily be 35–40 minutes of discussion.'

**Sources opened**

- Widdowson, A. (ed. Nukala, S.), 'Accelerating SREs to On-Call and Beyond', ch. 28 in Beyer, Jones, Petoff and Murphy (eds), Site Reliability Engineering, O'Reilly, 2016. https://sre.google/sre-book/accelerating-sre-on-call/ (full chapter web page, read via fetch with quote extraction).
- Allspaw, J., Evans, M. and Schauenberg, D., Debriefing Facilitation Guide: Leading Groups at Etsy to Learn From Accidents, Etsy, 2016. https://extfiles.etsy.com/DebriefingFacilitationGuide.pdf (full PDF text extracted and read for the quoted sections).
- Sillito, J. and Pope, M., 'Learning From Lessons Learned: Preliminary Findings From a Study of Learning From Failure', arXiv:2402.09538, 2024. https://arxiv.org/abs/2402.09538 (abstract page).
- Anandayuvaraj, D., Singla, T., Hammadeh, Z., Lund, A., Holloway, A. and Davis, J. C., 'Learning From Software Failures: A Case Study at a National Space Research Center', ICSE 2026, arXiv:2509.06301. https://arxiv.org/abs/2509.06301 (abstract page).

**Evidence domain**

software

**Counter evidence**

No controlled or quantitative study of shadowing, Wheel of Misfortune or debriefs as learning tools was found. Etsy's own success thresholds are self-reported and deliberately low. Sillito and Pope (2024 preprint, abstract) report that turning lessons from failures into real reliability gains is harder than established postmortem processes suggest. Anandayuvaraj et al. (ICSE 2026, abstract) found failure learning to be informal and ad hoc, with recurring failures, time pressure, staff turnover and fragmented documentation blocking systematic learning. Etsy warns that 'Fear of retribution or punishment (even the subtle social kind) will silence participants.' Incidents also sample the system unevenly: they teach what breaks, not the whole product.

### Practice

**Knowledge layer**

Mainly operational and code mechanics, with real product and customer knowledge (how customers use the system, which business rules matter under stress) and design rationale surfacing in debriefs. The product-knowledge part is an inference, not a claim either source makes directly.

**Costs**

Time: a debrief is framed around a 60-minute meeting (Etsy); a role-play scenario runs 30 to 60 minutes (Google), ideally weekly. Shadow shifts add pages and interruptions for the newcomer and mentor time. Facilitator training (Etsy ran an internal course). Goodwill is at risk if reviews turn into blame.

**Failure modes**

Blame silences people, so debriefs become defensive. Meetings drift into remediation tickets instead of learning (Etsy's guide says 'The Goal Is to Learn, Not to Produce Remediation Items'). Write-ups are not made searchable or shareable, so the vicarious learning never leaves the room. Role play becomes rote or is dropped under delivery pressure. Learning stays informal and ad hoc, and the same failures recur (Anandayuvaraj et al.). Shadowing without a mentor who explains reasoning becomes passive watching.

**Diataxis fit**

Postmortems and debrief write-ups sit in explanation (why the system behaved as it did). Runbooks updated after incidents are how-to guides. Wheel of Misfortune scenarios and shadow shifts are practice, closer to tutorials: guided learning by doing, with a mentor. Timelines and incident catalogues can become reference if made searchable, which Etsy recommends.

**Leader action**

Put new engineers on shadow then reverse-shadow on-call shifts with a named mentor. Schedule a recurring Wheel of Misfortune built from real past incidents. Train facilitators (including non-engineers) to run blameless debriefs that spend most of the time on the timeline, invite product and support people, and publish the write-ups somewhere searchable. Use Etsy's two thresholds as a light check that sessions are teaching something.

### Essay

**Essay relevance**

High. Strong, quotable primary sources that explicitly frame incidents as learning, and the Etsy point about non-engineers makes it a product-knowledge practice, not just an ops one. The essay must be clear that the evidence is practitioner experience, not measurement.

## Customer contact: support rotations and discovery

### Basic

**Description**

Putting engineers in direct contact with customers so they learn the product from the user's side. Two forms: support rotations, where an engineer spends a week answering tickets and fixing what users hit (PostHog's 'support hero'), and discovery, where engineers interview customers alongside a product manager and designer (Teresa Torres's 'product trio').

### Evidence

**Evidence type**

practitioner advice

**Sample and design**

No study design or sample. PostHog's account is a single-company practitioner newsletter (Ian Vanagas, 2024). Torres's material is practitioner advice from her coaching and her book Continuous Discovery Habits; the trios page cites her own CDH Benchmark Survey (2022 and 2024) on satisfaction, with no sample size or method given on the page. None of it is peer reviewed.

**Sources opened**

- Vanagas, I., 'Doing support makes you a better engineer', PostHog newsletter, 29 August 2024. https://posthog.com/newsletter/engineers-do-support (full page, read via fetch with extraction).
- Torres, T., 'Why Engineers Should Participate in Discovery', Product Talk, 12 December 2018. https://www.producttalk.org/engineers-and-discovery/ (full page).
- Torres, T., 'Why Product Trios Should Interview Customers Together', Product Talk, 11 March 2020. https://www.producttalk.org/2020/03/interview-customers-together (full page).
- Torres, T., 'Customer Interviews', Product Talk, published 7 December 2022. https://www.producttalk.org/customer-interviews/ (full page).
- Torres, T., 'Product Trios', Product Talk, 5 June 2024. https://www.producttalk.org/product-trios/ (full page).

**Evidence domain**

software

### Practice

**Knowledge layer**

Product and customer knowledge: who the users are, what they struggle with, and why features matter. Support also gives some code mechanics (engineers fix what they built).

**Costs**

Time: one engineer per team per week off the roadmap at PostHog; at least one interview a week per trio in Torres's model, plus synthesis. Goodwill: engineer resistance over lost focus. Money: PostHog later hired dedicated support engineers when volume grew.

**Failure modes**

Support volume swamps the rotation, so heroes firefight and skip the long-term fixes. Rotations become a chore engineers resent. Learning stays with the person on rotation and is not shared. Engineers are told they are in discovery but their input is ignored, so trust erodes. One person becomes the 'voice of the customer', which Torres says gives them too much power. Interviews drop off under delivery pressure.

**Diataxis fit**

Mostly a learning activity outside the four Diátaxis types. Its outputs can feed them: recurring support answers become how-to guides and reference (known issues, FAQs); interview snapshots and opportunity maps are explanation of why the product is shaped as it is.

**Leader action**

Run a weekly support rotation per product team with a clear ticket priority scheme, and protect the rest of the team's focus. Staff dedicated support engineers before volume overwhelms the rotation. Make engineers full members of the discovery trio, start reluctant engineers by watching recorded interviews, and set a weekly interview habit. Ask engineers what they learned from customers at reviews, so customer knowledge counts.

### Essay

**Essay relevance**

High. Direct customer contact is the most obvious way to grow product knowledge without coding, and both sources are vivid and well known. The essay should say plainly that the support is practitioner experience, not measurement.

### Uncertain fields (omitted)

- counter_evidence
- key_findings

## Collaborative domain modelling

### Basic

**Description**

Short, visual workshops where engineers, product people, testers and domain experts model the business together, so domain rules and language move out of individual heads into a shared picture. Example Mapping (Matt Wynne) breaks one user story into rules, examples and open questions on coloured cards. EventStorming (Alberto Brandolini) lays out a business process as events on sticky notes along a paper roll. Domain Storytelling (Stefan Hofer and Henning Schwentner) has domain experts tell how work happens while it is drawn in simple pictographs. All three come from or sit near Domain-Driven Design (DDD), whose evidence base Özkan et al. reviewed systematically.

### Evidence

**Evidence type**

practitioner advice (Example Mapping, EventStorming, Domain Storytelling); systematic literature review (DDD generally)

**Key findings**

- Wynne, 'Introducing Example Mapping' (Cucumber blog, 8 Dec 2015): yellow card for the story, blue for rules (known acceptance criteria), green for examples, red for questions nobody in the room can answer. The minimum group is the 'three amigos: a developer, a tester and a product person'. A well-understood story should take 'about 25 minutes'. The aim is a 'shared understanding' of what the story needs to be done.
- Wynne: the signals are diagnostic. Lots of blue cards suggest a big, complicated story to slice; lots of red cards show the team has 'a lot to learn about this story'; conversations going in circles mean information is missing. The advice is 'based on what I've seen work for several teams in practice', not a study.
- Brandolini, Introducing EventStorming (Leanpub, in progress, last updated 26 Aug 2021): subtitle 'An act of Deliberate Collective Learning'. It is 'deceptively simple: just have a long paper roll available, and a virtually unlimited stock of coloured sticky notes'. Exploration of a complex domain becomes 'question-driven and with a visible collective sketch', and it aims to 'trigger the right conversation between the right people.'
- EventStorming.com (Avanscoperta): 'a flexible workshop format for collaborative exploration of complex business domains', claimed to 'Uncover inconsistencies between different perspectives and competing goals' and 'Gather collective understanding and consensus around the next actions'.
- Domain Storytelling (domainstorytelling.org; Hofer and Schwentner, Addison-Wesley, 2021): 'a technique to transform domain knowledge into effective business software' that 'brings together domain experts and development teams'. 'The domain experts can see immediately whether you understand their story correctly.' Stated purpose includes 'Establish a shared language between domain experts and IT experts'.
- Özkan, Babur and van den Brand (arXiv 2310.01905 v4, 27 Jun 2025): from '36 peer reviewed studies', 'DDD has effectively improved software systems', but 'Some studies lacked empirical evaluations, highlighting challenges in onboarding and the need for expertise.' Adoption involves 'stakeholders such as engineers, architects, managers, and domain experts', and 'More empirical evaluations and open discussions on challenges are needed.'

**Sources opened**

- Wynne, M., 'Introducing Example Mapping', Cucumber blog, 8 December 2015. https://cucumber.io/blog/bdd/example-mapping-introduction/ (full post).
- Brandolini, A., Introducing EventStorming, Leanpub (in progress, 70% complete, last updated 26 August 2021). https://leanpub.com/introducing_eventstorming (book landing page and description only, not the book text).
- EventStorming official site, Avanscoperta S.r.l. https://www.eventstorming.com/ (home page).
- Domain Storytelling official site. https://domainstorytelling.org/ (home page).
- Hofer, S. and Schwentner, H., Domain Storytelling: A Collaborative, Visual, and Agile Way to Build Domain-Driven Software, Addison-Wesley Professional, 2021. https://www.informit.com/store/domain-storytelling-a-collaborative-visual-and-agile-9780137458912 (publisher description and table of contents only).
- Özkan, O., Babur, Ö. and van den Brand, M., 'Domain-Driven Design in Software Development: A Systematic Literature Review on Implementation, Challenges, and Effectiveness', arXiv:2310.01905 v4, 27 June 2025; DOI 10.1016/j.jss.2025.112537. https://arxiv.org/abs/2310.01905 (abstract only).

**Evidence domain**

software

**Counter evidence**

No controlled or quantitative study was found showing that Example Mapping, EventStorming or Domain Storytelling spread domain knowledge across a team; a live search for empirical EventStorming evaluations returned only practitioner write-ups. The one systematic review covers DDD generally and itself says some studies lacked empirical evaluation and that onboarding and the need for expertise are challenges. All three technique sources are written by their originators or vendors who sell training or books, so they are not independent.

### Practice

**Knowledge layer**

Domain rules and ubiquitous language first; product and customer knowledge (how the business process actually runs) second. Little direct code mechanics.

**Costs**

Time: about 25 minutes per story for Example Mapping; EventStorming and Domain Storytelling workshops need domain experts' time, which is often the scarcest. Some facilitation skill or training. Materials are cheap (cards, paper roll, sticky notes, or a whiteboard tool).

**Failure modes**

Domain experts do not attend, so engineers model their assumptions. Sessions are treated as requirements sign-off rather than learning. Outputs (photos of sticky walls) are never turned into anything searchable and decay. Example Mapping drifts into writing formal Gherkin scenarios, which Wynne says can distract from shared understanding. Workshops overrun or loop because information is missing. Teams adopt the ritual without the expertise the DDD review says is needed.

**Diataxis fit**

The sessions themselves are learning activities rather than documents. Their outputs map well: a ubiquitous-language glossary is reference; domain stories and event timelines are explanation; Example Mapping rules and examples can become executable specifications and acceptance tests that act as reference beside the code.

**Leader action**

Make a short Example Mapping session with a developer, tester and product person a standard step before significant stories start. Run EventStorming or Domain Storytelling when a team takes on an unfamiliar domain or a new joiner arrives, and secure the domain experts' time for it. Require the outputs to land somewhere searchable (glossary, diagrams, acceptance tests) in the repo.

### Essay

**Essay relevance**

Medium to high. These are the clearest practices for moving domain rules between people without code, and Example Mapping is cheap enough to recommend outright. The evidence is practitioner-led and the DDD review is thin and indirect, so the essay should present them as well-tried practice, not proven method.

### Uncertain fields (omitted)

- sample_and_design

## Scheduled unassisted practice: aviation and medicine

### Basic

**Description**

Safety-critical fields that automated a core skill now treat that skill as perishable and plan deliberate unassisted practice to keep it. EASA tells airline operators to build manual flying into training and, when feasible, line operations, and to pick safe opportunities for pilots to hand-fly. IATA's 2020 pilot survey report makes the same call and adds that practice must be monitored in a non-punitive way, because pilots avoid hand-flying when flight data is used to discipline them. In medicine, Budzyn et al. (2025) found that experienced endoscopists detected fewer adenomas in colonoscopies done without AI after their centres started using AI routinely. The transferable idea for software teams: if an agent does the work, schedule and protect time when people do it unaided, and measure it without punishing them.

### Evidence

**Evidence type**

Mixed: practitioner advice (EASA SIB, information only and not mandatory); survey-based industry guidance (IATA report on 5,650 pilot responses); measured (Budzyn et al., retrospective multicentre observational study).

**Sample and design**

EASA SIB 2013-05R1 (issued 23 June 2025, revising SIB 2013-05 of 23 April 2013): regulatory safety information bulletin addressed to national aviation authorities and aeroplane operators; not empirical, not peer reviewed; 'information only. Recommendations are not mandatory.' IATA, Aircraft Handling and Manual Flying Skills (2020): survey of 42 questions circulated to over 8,000 people in the industry, 5,650 respondents (56% captains, 30% based in Europe), capturing 'pilots' subjective feedback'; industry report, not peer reviewed. Budzyn et al., Lancet Gastroenterology and Hepatology 2025;10(10):896-903: retrospective observational study at four Polish endoscopy centres in the ACCEPT trial, about three months before and three months after AI polyp detection was introduced (8 September 2021 to 9 March 2022); 1,443 non-AI colonoscopies (795 before, 648 after) by 19 experienced endoscopists (16 physicians, 3 general surgeons, each with over 2,000 colonoscopies); peer reviewed.

**Key findings**

EASA SIB 2013-05R1 (local text extraction of the PDF): 'continuous use of automated systems does not contribute to maintaining pilot manual flying skills'. Operators 'are encouraged to consider incorporating emphasis of manual flight operations, as a means of maintaining basic flying skills, into their training programme and, when feasible, line operations.' 'The operator should identify appropriate opportunities for pilots to practice their manual flying skills', weighing phase of flight, workload, altitude, weather, traffic density, ATC procedures, and pilot and operator experience. Conditions for manual flying 'should be clearly described in the operator's manual'. SMS and FDM should be used to monitor deviations 'to effectively balance the benefits and the drawbacks of manual flying and adjust policies accordingly', and training should be tailored 'in line with EBT principles'. EASA is more cautious than FAA AC 120-123, which 'suggests the possibility of extensive manual flight during normal operations'. IATA 2020 report (local text extraction): survey summary says 'Manual flying skills can be lost if they are not practiced on a regular basis'; 'At some airlines, culture and policy discourage pilots from practicing manual flying, since deviations are being managed in a strict way.' Only about 36% of 5,241 responses said their airline policy 'allows and supports manual flying without any limitations'. Operators should 'Monitor, in a non-punitive way, using Flight Operational Quality Assurance (FOQA) data, pilots' manual flying performance' and 'Encourage regular practice of manual flying skills, when appropriate'. Conclusion: 'Operators must provide all their pilots, even the highly experienced ones, with opportunities, as appropriate, to hand-fly the aircraft.' A quoted respondent: 'FDM is used to punish pilots. No one takes risks flying manually.' Budzyn et al. (accepted manuscript, WRAP): adenoma detection rate in non-AI colonoscopy fell from 28.4% (226/795) to 22.4% (145/648), an absolute difference of -6.0% (95% CI -10.5 to -1.6; p=0.0089, per WRAP abstract). AI exposure was independently associated with lower ADR in multivariable regression (OR 0.69, 95% CI 0.53 to 0.89). Most endoscopists reduced their ADR; 'only four endoscopists increased their ADR'. Authors: 'Continuous exposure to AI might reduce the ADR of standard non-AI assisted colonoscopy'; they attribute it to clinicians possibly becoming 'less motivated, less focused, and less responsible when making cognitive decisions without AI assistance' (an assumption, not tested).

**Sources opened**

1. European Union Aviation Safety Agency, Safety Information Bulletin 2013-05R1, 'Manual Flight Training and Operations', issued 23 June 2025. https://ad.easa.europa.eu/blob/EASA_SIB_2013_05_R1.pdf/SIB_2013-05R1_1 . Read: full text (3 pages) via local extraction of the PDF. 2. International Air Transport Association, 'Aircraft Handling and Manual Flying Skills' report, 2020. Copy hosted at https://www.faasafety.gov/files/events/SO/SO15/2025/SO15138466/AircraftHandlingAndManualFlyingSkillsReport-IATA.pdf . Read: full text via local extraction (summary, recommendations, conclusion, Question 12, free-text policy section). 3. Budzyn K, Romanczyk M, Kitala D, et al. 'Endoscopist deskilling after exposure to artificial intelligence in colonoscopy: a multicenter observational study.' Lancet Gastroenterology and Hepatology 2025;10(10):896-903. doi:10.1016/S2468-1253(25)00133-5. WRAP record https://wrap.warwick.ac.uk/id/eprint/191005 (abstract and figures) and accepted manuscript PDF https://wrap.warwick.ac.uk/191005/3/WRAP-Endoscopist-de-skilling-risk-exposure-artificial-intelligence-colonoscopy-25.pdf . Read: full text of accepted manuscript (results, discussion, limitations).

**Evidence domain**

aviation, medicine

### Practice

**Knowledge layer**

Code mechanics and domain rules: the hands-on skill of doing the work unaided (reading, debugging and changing code, applying domain rules) that an agent otherwise performs.

**Costs**

Time: unassisted work is slower than agent-assisted work, so it costs delivery throughput. Money: equivalent to simulator time in aviation; for software, reserved sprint capacity. Goodwill: low if framed as practice; high if measured punitively (IATA).

**Failure modes**

Practice exists on paper but not in practice because policy or culture discourages it (IATA: only about 36% of responses said manual flying was supported without limits). Monitoring turns punitive, so people avoid unassisted work entirely (IATA 'FDM is used to punish pilots'). Practice is scheduled at the wrong moments, such as under high workload or on risky production changes (EASA's factor list). Practice drifts into the simulator only and never touches real line work. No baseline is measured, so decay is invisible until the agent fails, as with the colonoscopy ADR drop.

**Diataxis fit**

Mainly tutorials: guided, safe, repeatable unassisted exercises. How-to guides support the 'revert to manual' path for when the agent fails. Reference holds the policy (EASA: conditions 'clearly described in the operator's manual'). Explanation carries the why: automation helps but erodes the skill it replaces.

**Leader action**

Write an explicit 'manual flying' policy for agent use: which kinds of task people do unaided, how often, and under what conditions it is off (incidents, deadlines, high-risk changes). Reserve recurring time for it, for example one unassisted ticket per engineer per cycle or periodic agent-off debugging drills. Measure skill without punishing people: review outcomes as learning data, never in performance ratings. Track a baseline (time to diagnose, review quality) before and after agent adoption, as Budzyn did with ADR.

### Essay

**Essay relevance**

High. Aviation gives the policy template (scheduled, bounded, non-punitive practice) and Budzyn gives the rare measured real-world deskilling signal among experts, which makes the case concrete for senior engineers, not just juniors.

### Uncertain fields (omitted)

- counter_evidence

## Agent tutor modes and guarded AI

### Basic

**Description**

Coding agents and chat assistants now ship modes that teach instead of just doing. Claude Code's Explanatory output style adds short Insight blocks explaining its choices; its Learning style also stops at real design decisions, leaves a TODO(human) for the developer to write, then comments on their code. ChatGPT study mode uses Socratic questions, hints and knowledge checks instead of handing over answers. The closest experimental evidence for the idea is Bastani et al. (PNAS 2025): an unguarded GPT-4 helped students practise but hurt their later unassisted exam scores, while a version told to give hints, not answers, removed that harm.

### Evidence

**Evidence type**

Mixed: product features described by vendors (no outcome evidence); measured (Bastani et al. RCT on a guarded tutor; Anthropic RCT on AI use and coding skill as context).

**Sample and design**

Claude Code output styles: vendor documentation, no study. ChatGPT study mode: vendor announcement (29 July 2025), no outcome data. Bastani et al., PNAS 122(26) e2422633122 (2025): randomised controlled trial at one high school in Turkey, nearly 1,000 students in about 50 grade 9 to 11 maths classes; three arms (control, GPT Base, GPT Tutor); four 90-minute sessions of practice followed by an unassisted exam; peer reviewed. Anthropic, 'How AI assistance impacts the formation of coding skills' (29 January 2026): RCT with 52 mostly junior software engineers learning the Trio Python library, AI-assisted versus hand-coding, followed by a quiz; research blog with paper, did not test any learning mode.

**Key findings**

Claude Code docs: Explanatory 'adds short explanations of why it made the choices it made' in blocks labelled Insight. Learning adds the same Insights 'and also asks you to write some of the code'; when Claude 'reaches a piece with a real design decision, such as error handling, a data structure, or business logic with more than one valid approach, it leaves a few lines for you', marks it 'TODO(human)', then 'stops and waits', and afterwards gives 'one Insight about your code'. Set with /output-style, /config or the outputStyle setting; custom styles are Markdown files in .claude/output-styles (project), ~/.claude/output-styles (user) or managed policy. Caveat in the docs: a style 'doesn't guarantee that something always happens or never happens' and 'nothing enforces it'; Explanatory and Learning produce longer responses, so more output tokens. OpenAI study mode post: launched 29 July 2025 on Free, Plus, Pro and Team; Socratic questions, hints, self-reflection, scaffolded responses, personalisation, quizzes; built on 'custom system instructions' written with teachers, scientists and pedagogy experts; may show 'inconsistent behavior and mistakes across conversations'; users can toggle it off; no outcome data, OpenAI cites longer-term studies and a Stanford SCALE partnership. Bastani et al. (PMC full text): practice scores rose 48% with GPT Base and 127% with GPT Tutor versus control; on the unassisted exam GPT Base students scored 17% lower than control (p<0.05) while GPT Tutor was statistically indistinguishable from control (absence of harm, not a gain). GPT Base students did not perceive they had learned less. GPT Tutor's prompt held the correct solution, common mistakes with feedback, and the instruction to 'provide hints to the student without directly giving them the answer'. GPT Base was used as a 'crutch'. Anthropic study: the AI group scored 4.15 points lower on a 27-point quiz, 15.4 percentage points (v3, section 5.2.2; Cohen's d 0.738, p=0.01). The 50% versus 67% group means are from Anthropic's 29 January 2026 blog post, which predates v3's corrections, and were not checked against v3; high scorers used conceptual inquiry, hybrid code-explanation or generate-then-comprehend patterns; low scorers delegated or relied on AI progressively. The article notes learning modes exist (Claude Code output styles, ChatGPT Study Mode) but did not test them.

**Sources opened**

1. Anthropic, 'Output styles', Claude Code documentation. https://code.claude.com/docs/en/output-styles . Read: full page. 2. OpenAI, 'Introducing study mode', 29 July 2025. https://openai.com/index/chatgpt-study-mode/ . Read: full post. 3. Bastani H, Bastani O, Sungu A, Ge H, Kabakci O, Mariman R. 'Generative AI without guardrails can harm learning: Evidence from high school mathematics.' PNAS 2025;122(26):e2422633122. doi:10.1073/pnas.2422633122. https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/ . Read: full text on PMC. 4. Anthropic, 'How AI assistance impacts the formation of coding skills', 29 January 2026. https://www.anthropic.com/research/AI-assistance-coding-skills . Read: full article.

**Evidence domain**

software, education

**Counter evidence**

No controlled study was found that tests Claude Code's Learning or Explanatory styles or ChatGPT study mode on learning outcomes; both vendors publish none. Bastani's guarded tutor only prevented harm: exam scores matched the no-AI control, and GPT Tutor students overrated their own performance. Bastani is one school, one subject, short term, run in late 2023 with GPT-4; the authors note GPT Tutor is passive and does not probe misconceptions. Both modes are prompt instructions the user can switch off; the Claude Code docs say nothing enforces a style, and OpenAI admits inconsistent behaviour. Explanatory's Insights are read, not produced, so they may give a feeling of understanding without retrieval (inference, not tested).

### Practice

**Knowledge layer**

Code mechanics and design rationale: Insights explain why code is shaped as it is; TODO(human) gaps make the developer decide error handling, data structures or business logic. Product or customer knowledge only if a custom style is written to quiz on it.

**Costs**

Time: Learning mode pauses the agent for the human to write code, so tasks take longer. Money: longer responses mean more output tokens (stated in the docs). Goodwill: some engineers will find the interruptions patronising, especially seniors.

**Failure modes**

Developers switch the mode off under deadline pressure, since it is opt-in and toggleable. The model ignores or drifts from the style, because it is an instruction, not a guarantee. Explanatory becomes skim-reading of Insight blocks with no retrieval. TODO(human) gaps land on trivial code or the developer asks another agent to fill them. Guarded tutors raise confidence more than skill (Bastani's GPT Tutor students overrated their performance). Generic styles teach code mechanics but not the organisation's product or domain knowledge.

**Diataxis fit**

Learning style behaves like a tutorial embedded in real work: the learner does the task under guidance. Explanatory sits closer to explanation, delivered inline at the moment of change. Neither is reference or how-to. A custom output style could point to the team's reference docs and ask for predictions before changes.

**Leader action**

Make the Learning style (or a custom style) the default in team or onboarding settings for new joiners and for unfamiliar parts of the codebase, rather than leaving it opt-in. Write a team output style that applies Bastani-style guardrails: hints and links to docs before answers, ask the engineer to predict the impact of a change, quiz on design rationale. Back it with hooks or review checks for anything that must happen, since the style itself is not enforced. Pair it with unassisted checks so confidence is not mistaken for skill.

### Essay

**Essay relevance**

Medium to high. It is the most practical lever a leader has inside the agent itself, and Bastani gives solid evidence that guardrails stop the harm. It must be framed honestly: there is no outcome evidence for the vendor modes, and guardrails have so far shown no gain, only no loss.

## Pairing, mentoring and cognitive apprenticeship

### Basic

**Description**

Knowledge moves from expert to novice when the expert's reasoning is made visible and the novice is coached, then left to work alone. Cognitive apprenticeship (Collins, Brown and Newman) names the methods: modelling, coaching, scaffolding and fading, articulation, reflection, exploration. Ververs, Lam and Prechelt show that industrial pair programming often carries heavy knowledge transfer and name the Teacher and Student behaviours that make it work or fail. Feng, Yun and Wang find that with agentic AI, juniors treat the AI as a first mentor while seniors still supply context and judgement, and they propose Prompt and Code Reviews so seniors can see junior reasoning when live pairing is not feasible.

### Evidence

**Evidence type**

Mixed: qualitative measured studies (Ververs et al.; Feng et al.) plus a theoretical instructional proposal (Collins, Brown and Newman) that cites measured results from reciprocal teaching.

**Sample and design**

Ververs, Lam and Prechelt (arXiv 2507.10305, v1 14 July 2025, v2 29 October 2025): qualitative, open and axial coding of 17 recorded industrial pair programming sessions with 18 developers from 5 German companies, plus interviews with 6 developers from 4 other German companies. Preprint; the paper says it is 'currently under review', so not yet peer reviewed. Feng, Yun and Wang (arXiv 2602.00496, CHI '26, peer reviewed): three-phase qualitative mixed methods, 5 seniors (interviews and Delphi-inspired ranking), 10 juniors (30-minute debugging task in Cursor plus postmortem and interview), 5 further seniors blind-reviewing junior artefacts including prompt histories; convenience and snowball sampling, mostly USA and Canada, summer 2025. Collins, Brown and Newman (Center for the Study of Reading Technical Report No. 403, January 1987; later chapter in Resnick (ed.), Knowing, Learning, and Instruction, 1989): conceptual proposal built on three 'success models' (Palincsar and Brown reciprocal teaching, Scardamalia and Bereiter procedural facilitation of writing, Schoenfeld mathematics problem solving); no new empirical study of its own.

**Key findings**

Ververs et al. (arXiv 2507.10305): pair programming 'often involves heavy knowledge transfer' from one partner to the other. Six effective Teacher facets: Prioritizing Knowledge Transfer ('valuing successful knowledge transfer higher than other outcomes of the session'), Understanding Knowledge Needs, Understanding Knowledge Want, Pushing Helpful and Wanted Knowledge, Providing on Pull, Allocating Time for Learning ('Patience for teaching.'). Two Student facets: Providing a Back Channel and Expressing Knowledge Wants ('Asking the teacher.'). Four Teacher anti-patterns: Pushing Redundant Knowledge, Pushing Unwanted Knowledge, Ineffective or Wrong Explanation, Patronizing Communication Style. One Student anti-pattern: not providing a sufficient Back Channel. Authors propose the facets as learning goals and the anti-patterns as triggers for meta-discussion. The paper does not distinguish product or domain knowledge from code knowledge. Feng et al. (arXiv 2602.00496, CHI '26): 'agency in software engineering is primarily constrained by organizational policies rather than individual preferences'; 16 of 20 participants said their company actively encourages AI use; juniors' self-rated confidence without AI fell from 3.90 to 3.30 (Cohen's d = 0.71), 6 of 10 decreased; juniors see AI as an always-available first mentor but still rely on humans for context and complex decisions; a senior said a product's true nature lives in distributed mental models, and AI struggles with product history and infrastructure conventions; section 4.4.2: 'Seniors see prompt histories as efficient windows into thinking when pair programming is not feasible', though 'S6 and S1 prefer pairing (and even co-using the AI) when possible.' Proposed practices: Preserving Individual Agency, Evolving the Mentorship Pipeline ('senior engineers pass down intuition, critical thinking, and judgment to junior engineers'), and Prompt and Code Reviews ('a collaborative practice to maintain agency by making AI interactions accountable'), kept as 'selective, lightweight artifacts focusing on critical decision points'. Collins, Brown and Newman (TR 403, 1987): modelling 'requires the externalization of usually internal (cognitive) processes'; scaffolding 'involves the teacher in carrying out parts of the overall task that the student cannot yet manage'; 'Fading consists of the gradual removal of supports until students are on their own'; reflection uses an expert's 'post mortem of the problem-solving process' as a target for comparison; the paper names four dimensions of a learning environment: 'content, method, sequence, and sociology'. Cited reciprocal teaching results: poor readers' comprehension scores rose 'from 15% to 85% accuracy after about 20 training sessions', still 60% six months later. Collins, Brown and Holum (American Educator, Winter 1991): 'Cognitive apprenticeship is a model of instruction that works to make thinking visible.'

**Sources opened**

1) Ververs L., Lam T. L., Prechelt L., 'Qualitative Analysis of the Teacher and Student Roles in Pair Programming', arXiv 2507.10305 v2 (2025), https://arxiv.org/abs/2507.10305 (abstract) and https://arxiv.org/html/2507.10305 (full text HTML). 2) Feng D., Yun B., Wang A. Y., 'From Junior to Senior: Allocating Agency and Navigating Professional Growth in Agentic AI-Mediated Software Engineering', CHI '26, arXiv 2602.00496 v2, https://arxiv.org/abs/2602.00496 (abstract) and https://arxiv.org/html/2602.00496 (full text HTML, read in two parts). 3) Collins A., Brown J. S., Newman S. E., 'Cognitive Apprenticeship: Teaching the Craft of Reading, Writing, and Mathematics', Technical Report No. 403, Center for the Study of Reading, University of Illinois, January 1987, ERIC ED284181, https://files.eric.ed.gov/fulltext/ED284181.pdf (full text PDF, text layer extracted; scanned, minor OCR errors). The 1989 Resnick volume chapter itself was not opened. 4) Collins A., Brown J. S., Holum A., 'Cognitive Apprenticeship: Making Thinking Visible', American Educator, Winter 1991, https://www.aft.org/ae/winter1991/collins_brown_holum (full text).

**Evidence domain**

Software (Ververs et al.; Feng et al.) and education (Collins, Brown and Newman)

### Practice

**Knowledge layer**

Mainly code mechanics and working practice in the studies; design rationale and product knowledge are touched only in Feng et al. (product history, distributed mental models). Cognitive apprenticeship is domain-agnostic.

**Failure modes**

Teacher pushes redundant or unwanted knowledge, explains badly or wrongly, or patronises; Student gives no back channel (Ververs et al.). Juniors oscillate between over-reliance on AI and defensive avoidance, and lose confidence working without AI (Feng et al.). AI used as a first mentor cannot supply product history or context (Feng et al.). Scaffolding never fades, so the learner never works alone; Collins et al. treat fading and exploration as the point of the method (inference from their definitions).

**Leader action**

Make expert reasoning visible: ask seniors to narrate their reasoning while pairing or reviewing (modelling), have juniors explain their work and AI output back (articulation), and run post mortems that compare reasoning (reflection), then deliberately remove support (fading). Teach pairs the Ververs et al. facets as explicit goals and name the anti-patterns. Where live pairing is not feasible, adopt Feng et al.'s lightweight Prompt and Code Reviews at critical decision points. Budget time for learning, because Feng et al. find organisational policy, not individual preference, sets how much agency engineers keep.

### Essay

**Essay relevance**

High. It supplies the core mechanism (make thinking visible, then fade) and the only recent software-specific evidence opened on how mentoring changes with agentic AI.

### Uncertain fields (omitted)

- costs
- counter_evidence
- diataxis_fit

## Measuring who understands what

### Basic

**Description**

Teams estimate who understands which parts of a system from version control history, most famously as a truck factor: the smallest number of people whose departure would leave much of the code without an expert. Avelino et al. automated this. Cury and Avelino show that when developers paste in generative AI code, these authorship-based expertise models drift, because authorship no longer implies understanding. Leadership writing (LeadDev, BCG X) proposes measuring growth by judgement, such as how well engineers explain decisions and challenge AI output, rather than by output volume.

### Evidence

**Evidence type**

Measured (Avelino et al.; Cury and Avelino, partly simulated; Jabrayilzade et al.) plus practitioner advice (de Búrca in LeadDev; Paca at BCG X).

**Sample and design**

Avelino, Passos, Hora and Valente, 'A Novel Approach for Estimating Truck Factors', ICPC 2016 (peer reviewed; arXiv 1604.06766): automated truck factor estimation on 133 popular GitHub projects, validated by a survey of developers from 67 of the systems. Cury and Avelino, 'The Impact of Generative AI on Code Expertise Models: An Exploratory Study', arXiv 2507.08160 (July 2025), listed for the Brazilian Symposium on Software Engineering 2025: mined ChatGPT shared links in GitHub source files (2,094 files in 1,135 repositories, 1,666 links), measured how much code was copied, then simulated a uniform 39% copy rate on 24 popular repositories with 10% to 50% of files affected, recomputing the Degree of Expertise (DOE) model and a DOE-based version of Avelino's truck factor algorithm. Jabrayilzade, Evtikhiev, Tüzün and Kovalenko, 'Bus Factor in Practice', ICSE SEIP 2022 (arXiv 2202.01523): survey of 269 engineers and an algorithm adding code review and meeting data, tested on 13 JetBrains projects. de Búrca (LeadDev, 29 September 2026) and Paca (BCG X, 28 November 2025): practitioner opinion, no data of their own.

**Sources opened**

1) Avelino G., Passos L., Hora A., Valente M. T., 'A Novel Approach for Estimating Truck Factors', ICPC 2016, https://arxiv.org/abs/1604.06766 (abstract only). 2) Cury O., Avelino G., 'The Impact of Generative AI on Code Expertise Models: An Exploratory Study', arXiv 2507.08160 (2025), https://arxiv.org/abs/2507.08160 (abstract) and https://arxiv.org/html/2507.08160 (full text HTML). 3) Jabrayilzade E., Evtikhiev M., Tüzün E., Kovalenko V., 'Bus Factor in Practice', ICSE SEIP 2022, https://arxiv.org/abs/2202.01523 (abstract only). 4) de Búrca M., 'AI makes critical thinking harder to build', LeadDev, 29 September 2026, https://leaddev.com/?p=35905 (full article). 5) Paca V., 'Rebuilding the Engineering Growth Ladder for an AI-First World', BCG X, 28 November 2025, https://www.bcg.com/x/the-multiplier/rebuilding-the-engineering-growth-ladder-with-ai (full article). 6) LeadDev, 'The AI Impact Report 2025', https://leaddev.com/the-ai-impact-report-2025 (landing page only; full report not opened).

**Evidence domain**

Software

**Counter evidence**

Avelino et al.'s own survey: only 53% of answers were positive or partially positive about the estimated truck factors, so the numbers are contested even by the developers measured. Jabrayilzade et al. find version control alone misses knowledge carried in code review and meetings. Cury and Avelino's result is simulated with a uniform copy rate; their assumption that developers learn less from copied code is argued from prior literature, not tested; the DOE effect is small; the real data is sparse. All these models measure code authorship, not product or domain understanding. The leadership advice is unmeasured opinion. The 38% mentoring figure could not be traced to an opened primary source.

### Practice

**Knowledge layer**

Code mechanics (file-level authorship). Product and domain understanding is not measured by these models; the leadership pieces target judgement and design rationale.

**Leader action**

Treat truck factor and code-ownership maps as a lower bound on risk once AI-generated code is common, and supplement them with review and meeting signals. Measure understanding directly: require PRs to explain why and the alternatives considered, ask in postmortems what the team believed that was false, run short AI retros, and write stage-specific critical thinking behaviours (for example 'independently validates assumptions before implementation') into career frameworks and 1:1s. Do not use tickets shipped as a proxy for growth.

### Essay

**Essay relevance**

High. Cury and Avelino give a measured reason why the usual ways of seeing who knows what break under AI, and the leadership sources give concrete replacement measures, though those are opinion.

### Uncertain fields (omitted)

- costs
- diataxis_fit
- failure_modes
- key_findings

## Retrieval and spaced practice (testing effect, desirable difficulties, generation effect)

### Basic

**Description**

Three linked findings from memory research. Retrieving something from memory (a test, a recall attempt) makes it stick far better over days than reading it again (the testing effect). Conditions that slow learning and feel harder, such as spacing sessions apart, interleaving topics and testing instead of re-presenting, produce more durable learning, provided the learner can meet the difficulty (desirable difficulties). Producing an answer yourself is remembered better than reading the same answer (the generation effect). For a team whose code is written by agents, the implication is that reading agent output and explanations is the restudy condition: it feels productive and builds confidence, but delayed recall comes from asking people to predict, recall and explain before they look.

### Evidence

**Evidence type**

measured (controlled laboratory experiments and a meta-analysis)

**Sample and design**

Roediger and Karpicke 2006: two between-subjects experiments, peer reviewed (Psychological Science). Exp. 1: 120 Washington University undergraduates, prose passages, study-study versus study-test (free recall without feedback), final test after 5 minutes, 2 days or 1 week. Exp. 2: 180 Washington University undergraduates aged 18 to 24, conditions SSSS, SSST and STTT, final test after 5 minutes or 1 week. Bjork and Bjork 2011: narrative review chapter (not new data) in an edited volume for general readers. Slamecka and Graf 1978: five laboratory experiments on word lists, peer reviewed (Journal of Experimental Psychology: Human Learning and Memory). Bertsch, Pesta, Wiscott and McDaniel 2007: meta-analysis of 445 effect sizes from 86 studies with 11 moderators, peer reviewed (Memory and Cognition). Populations are mostly university students learning word lists or short texts; none involve software developers or product knowledge.

**Key findings**

- Roediger and Karpicke 2006, abstract: 'on the delayed tests, prior testing produced substantially greater retention than studying, even though repeated studying increased students' confidence in their ability to remember the material.' Closing line: 'Testing is a powerful means of improving learning, not just assessing it.'
- Roediger and Karpicke 2006, Exp. 1: at 5 minutes restudy beat testing (81% vs 75%, d = 0.52); after 2 days testing won (68% vs 54%, d = 0.95); after 1 week testing won (56% vs 42%, d = 0.83). The tested group recalled as much at 1 week as the restudy group did at 2 days, which the authors describe as preventing forgetting 'for an additional 5 days relative to repeated study.'
- Roediger and Karpicke 2006, Exp. 2: at 5 minutes SSSS 83%, SSST 78%, STTT 71%; at 1 week STTT 61%, SSST 56%, SSSS 40%. SSSS students 'predicted that they would remember the passage better' than the other groups, yet 'they actually performed the worst.' The authors say testing 'clearly introduced a desirable difficulty during learning.'
- Bjork and Bjork 2011: 'current performance can be a highly unreliable index of whether learning has occurred.' Desirable difficulties 'include varying the conditions of learning', interleaving, 'spacing, rather than massing, study sessions' and 'using tests, rather than presentations, as study events.' They are desirable 'because they trigger encoding and retrieval processes that support learning, comprehension, and remembering', but 'If, however, the learner does not have the background knowledge or skills to respond to them successfully, they become undesirable difficulties.'
- Bjork and Bjork 2011 on generation: the generation effect is 'the longterm benefit of generating an answer, solution, or procedure versus being presented' it, and 'any time that you, as a learner, look up an answer or have somebody tell or show you something that you could ... generate instead, you rob yourself of a powerful learning opportunity.' They report an interleaving study with a delayed-test advantage of '63 percent versus 20 percent'.
- Slamecka and Graf 1978, abstract: across five experiments 'performance in the generate condition was superior to that in the read condition', holding for recognition, free and cued recall and confidence ratings, and across 'between- or within-subjects designs'. They conclude 'the generation effect is real'.
- Bertsch et al. 2007, abstract: across 86 studies the generation effect was .40, 'a benefit of almost half a standard deviation of generation over reading.' Moderators (results section): free recall .32, recognition .46, cued recall .55; within-subjects designs .50 versus between-subjects .28; effect sizes trended larger with longer retention intervals (immediate .41, over 1 day .64); anagram tasks produced a small negative effect.

**Sources opened**

- Roediger, H. L., III, and Karpicke, J. D. (2006). Test-enhanced learning: Taking memory tests improves long-term retention. Psychological Science, 17(3), 249 to 255. Full text PDF read: https://psychology.ecu.edu/wp-content/pv-uploads/sites/216/2019/03/Roediger-Karpicke-2006.pdf
- Bjork, E. L., and Bjork, R. A. (2011). Making things hard on yourself, but in a good way: Creating desirable difficulties to enhance learning. Chapter in Psychology and the Real World (FABBS volume), pp. 56 to 64. Full chapter PDF read: https://bjorklab.psych.ucla.edu/wp-content/uploads/sites/13/2016/04/EBjork_RBjork_2011.pdf (the PDF shows the book title and page numbers; the editors and publisher are not printed in it)
- Slamecka, N. J., and Graf, P. (1978). The generation effect: Delineation of a phenomenon. Journal of Experimental Psychology: Human Learning and Memory, 4(6), 592 to 604. Abstract and opening pages read from PDF: https://andymatuschak.org/prompts/Slamecka1978.pdf
- Bertsch, S., Pesta, B. J., Wiscott, R., and McDaniel, M. A. (2007). The generation effect: A meta-analytic review. Memory and Cognition, 35(2), 201 to 210. Full text PDF read (abstract and moderator results): https://mcdaniel97.github.io/Publications/Bertsch%20et%20al.%202007.pdf
- van Gog, T., and Sweller, J. (2015). Not new, but nearly forgotten: The testing effect decreases or even disappears as the complexity of learning materials increases. Educational Psychology Review, 27(2), 247 to 264. Repository abstract page read: https://repub.eur.nl/pub/92178

**Evidence domain**

education (laboratory memory research with students); no software or workplace studies

### Practice

**Knowledge layer**

product or customer knowledge and domain rules mainly (recall of facts, rules and rationale); applies to design rationale; weakest for code mechanics, which are high in element interactivity

**Costs**

Low money cost. Time: a few minutes of recall or prediction per session, spaced over weeks. Goodwill: retrieval feels slower and less productive than reading, and people rate it as less effective than it is, so it needs a leader to protect it.

**Failure modes**

Quizzes become box-ticking with answers looked up (turning retrieval back into restudy). Questions test trivia rather than product rules or rationale. Recall is asked on unfamiliar material, so it is an undesirable difficulty and demoralises. Practice is massed into onboarding week and never spaced. Agent-generated answers are pasted in, removing the generation step. Teams judge success by how fluent people feel, which the confidence findings show is misleading.

**Diataxis fit**

Retrieval and generation are what make tutorials work: the learner does the step rather than reading it. For ongoing learning they apply to explanation pages, by asking readers to predict or recall the rationale before reading it, and to reference, by spaced recall of key domain rules. Reading AI-written explanations alone is the restudy condition. The existing onboarding quizzes are the natural vehicle; the change is to repeat them spaced over months and to use them after onboarding, not only during it.

**Leader action**

Re-run short onboarding-style quizzes on product and domain rules at spaced intervals (for example monthly) after onboarding. Before an agent writes a change, have the developer write a short prediction of what it will touch and what could break, then compare. Ask for explanations from memory in review or demos before showing the agent's summary. Measure retention with delayed checks, not with how confident people feel.

### Essay

**Essay relevance**

High. It is the strongest classic evidence for why reading agent output is not learning, and the confidence-versus-retention result maps directly onto developers who feel they understand AI-written code. Present with the caveat that the studies use students and simple materials.

### Uncertain fields (omitted)

- counter_evidence
