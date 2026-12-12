# Learning science and AI tutoring: knowledge transfer to developers who no longer write most of their code

Verification legend: "Verified" means I opened the primary source (or a full-text copy) and read the figure or quote there. "Unverified" means I saw it only via a search summary, press release or secondary source. All sources accessed 2026-12-12.

## 1. Naur, "Programming as Theory Building" (1985): what it says, and what follows for agent-directed work

### Takeaway

Naur argues that the real product of programming is a theory held in the programmers' heads, which documentation and code cannot fully carry; a program "dies" when the team holding that theory dissolves. If developers direct an agent rather than build, the theory-forming activity Naur describes may not happen at all, so the "team possessing its theory" may never exist.

### Cited Findings

- Core thesis (verified, from a full-text transcription): "programming properly should be regarded as an activity by which the programmers form or achieve a certain kind of insight," (the sentence continues to call this insight a theory). ([Naur text, gist transcription](https://gist.github.com/onlurking/fc5c81d18cfce9ff81bc968a7f342fb1))
- The three things the theory-holder can do (verified, same source):
  - "The programmer having the theory of the program can explain how the solution relates to the affairs of the world"
  - "The programmer having the theory of the program can explain why each part of the program is what it is"
  - "The programmer having the theory of the program is able to respond constructively to any demand" (the sentence continues: for a modification of the program). ([Naur text](https://gist.github.com/onlurking/fc5c81d18cfce9ff81bc968a7f342fb1))
- Documentation is secondary (verified): the theory view treats "any documentation being an auxiliary, secondary product." The theory "is something that could not conceivably be expressed, but is inextricably bound to human beings." ([Naur text](https://gist.github.com/onlurking/fc5c81d18cfce9ff81bc968a7f342fb1))
- Compiler case (verified): "the full program text and additional documentation is insufficient in conveying to even the highly motivated group B" (the deeper design insight held by group A). ([Naur text](https://gist.github.com/onlurking/fc5c81d18cfce9ff81bc968a7f342fb1))
- Program death and revival (verified): "The death of a program happens when the programmer team possessing its theory is dissolved." and "Revival of a program is the rebuilding of its theory by a new programmer team." ([Naur text](https://gist.github.com/onlurking/fc5c81d18cfce9ff81bc968a7f342fb1))
- Original source: a scanned PDF at the University of Wisconsin is widely linked, but it is image-only and I could not machine-read it, so quotes above come from a text transcription, not the scan. ([scan, Wisconsin](https://pages.cs.wisc.edu/~remzi/Naur.pdf))
- Margaret-Anne Storey (University of Victoria) explicitly connects Naur to AI-era "cognitive debt": "Technical debt lives in the code; cognitive debt lives in developers' minds." She describes a student team that by week 7 or 8 could not make simple changes safely: "They had accumulated cognitive debt faster than technical debt, and it paralyzed them." Her suggestions include requiring at least one person to fully understand each AI-generated change before it ships, recording why changes were made, and regular checkpoints (reviews, retros, knowledge-sharing). Blog dated 9 February 2026. ([Storey, "Cognitive debt"](https://margaretstorey.com/blog/2026/02/09/cognitive-debt/))

### Inferences

- Naur's framing directly undercuts any assumption that strong reference docs and tutorials alone transfer system understanding: by his account they are "auxiliary" and insufficient even for motivated successors (group B). Onboarding materials are necessary scaffolding, not the theory.
- When agents write the code, the people "building" may never form the theory. In Naur's terms the program can be born already "dead", or be maintained by a team in group B's position. Theory must then be built deliberately through other activities (explaining, predicting, modifying, reviewing with justification) rather than as a by-product of coding.
- Naur's three capabilities (relate to the world, justify each part, respond to change) give a ready-made rubric for what product-knowledge checks should test, beyond recall of facts.

### Gaps

- Exact page numbers from the 1985 original (Microprocessing and Microprogramming, vol. 15) not confirmed because the scan was unreadable to my tools.
- No empirical study found that tests Naur's thesis directly in agent-assisted teams.

## 2. "Cognitive debt" and "comprehension debt": origins, what was measured, limitations

### Takeaway

"Cognitive debt" gained traction from the MIT Media Lab preprint "Your Brain on ChatGPT" (Kosmyna et al., June 2025), an EEG and essay-writing study of 54 people, still listed as an arXiv preprint. "Comprehension debt" is a practitioner term for the gap between code that exists and code anyone understands; its coinage is disputed (Jason Gorman 2025 vs Addy Osmani March 2026), and neither attribution could be confirmed from a primary source.

### Cited Findings

- Kosmyna, Hauptmann, Yuan, Situ, Liao, Beresnitzky, Braunstein, Maes, "Your Brain on ChatGPT: Accumulation of Cognitive Debt when Using an AI Assistant for Essay Writing Task". arXiv 2506.08872; v1 10 June 2025, v2 31 December 2025; 216 pages. (Verified from arXiv abstract page.) ([arXiv](https://arxiv.org/abs/2506.08872))
- Design (verified): three groups (LLM, Search Engine, Brain-only) across three sessions; 54 participants in sessions 1 to 3, only 18 completed a fourth session in which LLM users switched to Brain-only and vice versa. Measures: EEG (cognitive load, connectivity), NLP analysis of essays, scoring by human teachers and an AI judge, self-reported ownership, ability to quote one's own essay. ([arXiv](https://arxiv.org/abs/2506.08872))
- Findings per abstract (verified): Brain-only showed the strongest brain connectivity, LLM users the weakest; LLM users reported the lowest ownership and had the most difficulty quoting their own essays. The term "cognitive debt" appears in the title; the abstract speaks of "potential cognitive costs". ([arXiv](https://arxiv.org/abs/2506.08872))
- Peer review status: the arXiv listing gives no journal or conference acceptance as of v2. (Verified absence on the abstract page; I did not search exhaustively for later acceptance.) ([arXiv](https://arxiv.org/abs/2506.08872))
- Comprehension debt, Osmani (verified): "Comprehension debt is the growing gap between how much code exists in your system" and "how much of it any human being genuinely understands." Post dated 14 March 2026. It does not claim to coin the term or credit anyone else; it links "cognitive debt" to the MIT study and Storey. ([Addy Osmani blog](https://addyosmani.com/blog/comprehension-debt/))
- Osmani repeats an unsourced claim that delegators scored below 40% and conceptual inquirers above 65% (this matches the Anthropic study's pattern groups, see section 5, but the post gives no link for that line). ([Addy Osmani blog](https://addyosmani.com/blog/comprehension-debt/))
- Attribution dispute (unverified, via search summaries): an arXiv paper credits Jason Gorman with introducing "comprehension debt" in 2025; a DEV Community post credits Osmani in early 2026. ([arXiv 2604.13277](https://arxiv.org/html/2604.13277); [DEV Community](https://dev.to/alexcloudstar/ai-generated-code-is-creating-a-technical-debt-crisis-nobody-is-auditing-4cjc); O'Reilly Radar also ran "Comprehension debt: the hidden cost of AI-generated code" ([O'Reilly](https://www.oreilly.com/radar/comprehension-debt-the-hidden-cost-of-ai-generated-code/)), not opened)

### Inferences

- The MIT study is about essay writing, not code, with a small sample (and very small switch-over cohort of 18), and is a preprint. It supports a plausible mechanism (offloading reduces engagement and recall of one's "own" work) but should not be cited as proof of harm to developers.
- The "cannot quote own essay" finding is the closest analogue to a developer who cannot explain code merged under their name; it is suggestive, not transferable evidence.
- Safer to describe "comprehension debt" as a practitioner term popularised in 2025 to 2026 than to name a single coiner.

### Gaps

- Gorman's original post not opened; first use of "comprehension debt" unconfirmed.
- No peer-reviewed measurement of "comprehension debt" in production teams found.

## 3. Classic learning science: retrieval, generation, desirable difficulties, spacing, worked examples, expertise reversal

### Takeaway

Testing (retrieval) beats restudying on delayed tests even though restudying feels better; generating beats reading by roughly d = 0.40; desirable difficulties such as spacing and interleaving help mainly at a delay; worked examples help novices but the benefit can reverse for experienced learners. Most of this evidence comes from students and lab materials, not professional software work.

### Cited Findings

- Roediger and Karpicke (2006), Psychological Science 17(3), verified from full text. Abstract: "on the delayed tests, prior testing produced substantially greater retention than studying, even though repeated studying increased students' confidence in their ability to remember the material." Participants: Washington University undergraduates (120 in Exp. 1, 180 in Exp. 2); materials: prose passages; free recall without feedback. ([Roediger & Karpicke 2006 PDF](https://psychology.ecu.edu/wp-content/pv-uploads/sites/216/2019/03/Roediger-Karpicke-2006.pdf))
  - Exp. 1 (verified): at 5 minutes restudying beat testing (81% vs 75%); at 2 days testing won (68% vs 54%); at 1 week testing won (56% vs 42%, d = 0.83). Tested group at 1 week recalled about as much as the restudy group at 2 days.
  - Exp. 2 (verified): at 5 minutes SSSS 83%, SSST 78%, STTT 71%; at 1 week STTT 61%, SSST 56%, SSSS 40%. SSSS participants predicted they would remember better. ([PDF](https://psychology.ecu.edu/wp-content/pv-uploads/sites/216/2019/03/Roediger-Karpicke-2006.pdf))
  - Note: a WashU press release reports "61 vs 40" and "81 vs 75" together; these come from different experiments. ([WashU release](https://source.washu.edu/2006/03/repeated-testtaking-better-for-retention-than-repeated-studying-research-shows/))
- Generation effect: Slamecka and Graf (1978, Journal of Experimental Psychology: Human Learning and Memory) is the classic source (not opened; unverified). Meta-analysis by Bertsch, Pesta, Wiscott and McDaniel (2007, Memory & Cognition 35(2), 201 to 210): 445 effect sizes over 86 studies, overall effect about d = 0.40 (unverified: seen via search summary of the PubMed abstract). ([PubMed 17645161](https://pubmed.ncbi.nlm.nih.gov/17645161/))
- Desirable difficulties: Bjork and Bjork (2011), "Making things hard on yourself, but in a good way", lists spacing, interleaving, testing and generation as difficulties that trigger encoding and retrieval processes that support learning; they distinguish these from undesirable difficulties (unverified: seen via search summary, chapter PDF not opened). ([Bjork & Bjork 2011 PDF](https://bjorklab.psych.ucla.edu/wp-content/uploads/sites/13/2016/04/EBjork_RBjork_2011.pdf)) Spacing benefits appear mainly after a delay; massed practice can look better on an immediate test (unverified, via summary). ([APS Observer](https://www.psychologicalscience.org/observer/desirable-difficulties))
- Expertise reversal: Kalyuga, Ayres, Chandler and Sweller (2003), "The expertise reversal effect", Educational Psychologist 38(1), 23 to 31: techniques highly effective for inexperienced learners can lose effectiveness or have negative consequences for more experienced learners (unverified: abstract seen via search summary). ([UOW record](https://ro.uow.edu.au/edupapers/136)); Kalyuga (2007) review in Educational Psychology Review ([Springer](https://link.springer.com/article/10.1007%2Fs10648-007-9054-3))
- Fluency illusion in AI settings: Bastani et al. found GPT Base students did not perceive they had learned less despite worse exam scores (verified; see section 4). This mirrors Roediger and Karpicke's confidence finding. ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/))

### Inferences

- Reading AI-written code or watching a tutorial video resembles restudying: it feels productive and scores well immediately, but loses at a delay. Quizzes in existing onboarding are the right instinct; the evidence favours repeating retrieval, spaced, after onboarding ends.
- Generation logic suggests developers should predict or sketch before the agent writes (e.g. "what files will this touch, what will break"), then compare.
- Expertise reversal matters for experienced hires: heavily guided tutorials and full explanations (e.g. constant explanatory output) may be redundant for seniors; faded guidance and problem-solving suit them better.
- Limits: most evidence uses undergraduates, word lists or prose passages and short delays. Transfer to professional programming, where the knowledge is a large, changing system, is plausible but not directly demonstrated.

### Gaps

- Did not open primary sources for Slamecka and Graf, Bjork and Bjork, Kalyuga et al., or the worked-example literature (Sweller and Cooper 1985; programming-specific worked-example studies); figures above for these are unverified.
- No studies found on retrieval practice for professional developers' product or codebase knowledge specifically.

## 4. Bastani et al., "Generative AI without guardrails can harm learning" (PNAS 2025)

### Takeaway

In a field RCT with nearly 1,000 Turkish high school maths students, an unrestricted GPT-4 tutor boosted practice scores 48% but cut later unassisted exam scores 17%; a guarded tutor (hints only, teacher-supplied solutions and common mistakes) boosted practice 127% with no exam harm, but also no exam gain.

### Cited Findings (all verified from PMC full text)

- Authors: Hamsa Bastani, Osbert Bastani, Alp Sungu, Haosen Ge, Özge Kabakcı, Rei Mariman. PNAS 122(26), 2025. ([PMC12232635](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/))
- Setting: a large high school in Turkey, Fall 2023, grades 9 to 11, nearly 1,000 students in about fifty classes, four 90-minute sessions, classroom-level randomisation. ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/))
- Arms: control (books and notes, no devices); GPT Base (ChatGPT-like GPT-4 interface, prompt contained the practice problem and cast GPT-4 as a tutor); GPT Tutor (same plus safeguards). ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/))
- Guardrails: the prompt told GPT-4 to give hints without the final answer and included teacher-provided, problem-specific correct solutions, common student mistakes and feedback guidance. ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/))
- Practice (assisted): "48% improvement in grades for GPT Base" and "127% for GPT Tutor" (both p < 0.01). ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/))
- Exam (unassisted): GPT Base students "perform worse than those who never had access (17% reduction in grades for GPT Base)" (p < 0.05); GPT Tutor not statistically distinguishable from control. ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/))
- Mechanism: GPT Base used as a "crutch"; most common message was "What is the answer?"; GPT Base was correct only 51% of the time in the authors' tests (42% logical, 8% arithmetic errors), and the pattern of errors suggested copying. GPT Tutor students sent more, and less superficial, messages. ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/))
- Self-perception: GPT Base students did not perceive worse learning; GPT Tutor students thought they did significantly better though they did not beat control on the exam. ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/))
- Stated limitations: one subject, one school, one country; Fall 2023 models and habits; short-term only; GPT Tutor passive (does not probe misconceptions). ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/))

### Inferences

- The closest analogue for developers: an agent that hands over working code is GPT Base. Productivity during the task overstates learning, and learners will not notice.
- The guardrails that worked were cheap and content-specific (expert-supplied solutions and known mistakes fed to the model). An engineering org could do the same: feed tutoring prompts with internal reference docs, design rationale and common onboarding mistakes.
- Guardrails prevented harm but did not produce a net exam gain, so "tutor mode" alone should not be sold as a learning booster.

### Gaps

- Population is teenagers in maths, not professional developers.

## 5. Anthropic randomised trial (29 January 2026): learning a new library with AI help

### Takeaway

52 mostly junior Python developers learning the Trio async library: the AI group scored 50% vs 67% on a comprehension quiz (d = 0.738, p = 0.01), with the largest gap on debugging, and finished only about two minutes faster (not significant). People who used AI to understand (conceptual questions, asking for explanations, generate-then-question) scored 65% to 86%; people who delegated or used AI to debug scored 24% to 39%.

### Cited Findings (verified from the Anthropic research post; arXiv paper 2601.20245 not opened)

- Published 29 January 2026; Judy Hanwen Shen and Alex Tamkin (Anthropic Safety Fellows Program). ([Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills))
- Design: RCT, 52 mostly junior engineers using Python at least weekly for over a year, new to Trio; 10-minute warm-up, 35-minute task building two features, 25-minute quiz, survey. Participants knew a quiz followed and were encouraged to work quickly. Quiz covered debugging, code reading, code writing and conceptual understanding. ([Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills))
- Result: AI group averaged 50%, hand-coding group 67% ("Cohen's d=0.738, p=0.01"); largest gap on debugging. The chart shows the no-AI score at about 65%, a minor inconsistency within the post. Time: about 23 vs 25 minutes, p = 0.391. ([Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills))
- Low scorers (below 40%): AI delegation (n=4, about 39%, fastest at about 19.5 min); progressive AI reliance (n=4, about 35%); iterative AI debugging (n=4, about 24%, slowest at about 31 min). ([Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills))
- High scorers (65% or more): generation-then-comprehension (n=2, about 86%); hybrid code-explanation (n=3, about 68%); conceptual inquiry (n=7, about 65%, about 22 min, fastest high-scoring pattern). ([Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills))
- Caveats stated: small sample; comprehension measured shortly after the task, so no evidence on long-term skill; pattern analysis is qualitative and not causal; setup was a chat assistant, not an agentic tool like Claude Code, and a footnote expects agentic effects on skill development to be more pronounced. ([Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills))
- Authors' framing: AI assistance should let people work more efficiently "and develop new skills at the same time"; "Cognitive effort" and "getting painfully stuck" are described as "likely important for fostering mastery". They recommend managers deliberately design AI deployment so engineers keep learning and can provide oversight. ([Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills))

### Inferences

- The interaction-pattern results map onto the generation and retrieval findings: the high scorers did cognitive work (asking why, resolving errors themselves); low scorers offloaded it.
- Pattern subgroups are tiny (n = 2 to 7); treat them as illustrative norms for team practice, not as measured effect sizes.
- The 17-point gap emerged after only 35 minutes on a narrow library; whether this compounds or fades over months of agent-directed work is unknown.

### Gaps

- Exact group sizes and the full arXiv paper's statistics not verified (the pattern counts sum to 24, suggesting roughly that many in the AI group).

## 6. Lee et al. (CHI 2025) and 2025 to 2026 studies of developers' understanding of AI-written code

### Takeaway

A Microsoft Research and CMU survey of 319 knowledge workers (936 examples) found higher confidence in GenAI associated with less critical thinking, and higher self-confidence with more; GenAI shifts effort towards verification, integration and stewardship. Evidence is self-reported and correlational. Developer-specific evidence on comprehension is thin beyond the Anthropic RCT.

### Cited Findings

- Lee, Sarkar, Tankelevitch, Drosos, Rintel, Banks, Wilson, "The Impact of Generative AI on Critical Thinking: Self-Reported Reductions in Cognitive Effort and Confidence Effects From a Survey of Knowledge Workers", CHI 2025, article 1121 (verified from Microsoft Research page). ([Microsoft Research](https://www.microsoft.com/en-us/research/publication/the-impact-of-generative-ai-on-critical-thinking-self-reported-reductions-in-cognitive-effort-and-confidence-effects-from-a-survey-of-knowledge-workers/))
- Abstract findings (verified): "higher confidence in GenAI is associated with less critical thinking", while "higher self-confidence is associated with more critical thinking"; qualitatively, critical thinking shifts towards information verification, response integration and task stewardship. ([Microsoft Research](https://www.microsoft.com/en-us/research/publication/the-impact-of-generative-ai-on-critical-thinking-self-reported-reductions-in-cognitive-effort-and-confidence-effects-from-a-survey-of-knowledge-workers/))
- Method: survey, 319 knowledge workers, 936 first-hand examples; data are self-reported (per title). The Microsoft page lists no limitations section. ([Microsoft Research](https://www.microsoft.com/en-us/research/publication/the-impact-of-generative-ai-on-critical-thinking-self-reported-reductions-in-cognitive-effort-and-confidence-effects-from-a-survey-of-knowledge-workers/))
- Developer evidence: the Anthropic RCT (section 5) is the most direct controlled evidence found. Storey's student-team case (section 1) is anecdotal. ([Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills); [Storey](https://margaretstorey.com/blog/2026/02/09/cognitive-debt/))

### Inferences

- "Task stewardship" and verification are the new default activities for agent-directing developers; learning designs should make those activities knowledge-building (e.g. reviewers must explain why a change is correct in product terms), not just checklist approval.
- Lee et al. suggest a self-confidence lever: developers confident in their own system knowledge engage more critically, which argues for building that knowledge rather than relying on AI explanations.

### Gaps

- Search budget did not allow opening other 2025 to 2026 developer comprehension studies (e.g. arXiv work on GenAI in student SE projects citing "comprehension debt", [arXiv 2604.13277](https://arxiv.org/html/2604.13277)). Treat this area as under-sampled.

## 7. AI tutoring and learning modes: what they do, evidence they work

### Takeaway

Claude Code's Learning style leaves `TODO(human)` gaps at real design decisions and adds Insight blocks; Explanatory adds Insights only. ChatGPT study mode (July 2025) and Claude's learning mode (April 2025 for education, later all users) use Socratic questioning via system instructions. None of the vendors publishes outcome evidence; the closest experimental support is Bastani's GPT Tutor (harm prevention, not gains) and the Anthropic pattern data.

### Cited Findings

- Claude Code output styles (verified from docs): built-ins are Default, Proactive, Concise, Explanatory, Learning. Explanatory: does the task and adds short `Insight` blocks explaining choices. Learning: same Insights, and when Claude reaches "a piece with a real design decision, such as error handling, a data structure, or business logic with more than one valid approach, it leaves a few lines for you", marked with `TODO(human)`, then stops and waits; afterwards it gives one Insight on the human's code. Set via `/output-style`, `/config`, or `outputStyle` in settings; custom styles are Markdown files in `.claude/output-styles`. The docs note a style is an instruction, not a guarantee. ([Claude Code docs](https://code.claude.com/docs/en/output-styles))
- ChatGPT study mode (verified from OpenAI post): launched 29 July 2025; Socratic questions, hints, scaffolded responses, personalisation, knowledge checks with feedback; built on custom system instructions written with teachers, scientists and pedagogy experts; OpenAI acknowledges "some inconsistent behavior and mistakes across conversations". No outcome data; OpenAI cites a Stanford SCALE partnership and future studies. ([OpenAI](https://openai.com/index/chatgpt-study-mode/))
- Claude learning mode (unverified, via search summaries of press coverage): announced with Claude for Education on 2 April 2025, working in Projects, using Socratic prompts such as "How would you approach this problem?"; later extended to all Claude.ai users via the style menu, alongside Claude Code Learning and Explanatory modes (around August 2025, date unconfirmed). ([Anthropic, Claude for Education](https://www.anthropic.com/news/introducing-claude-for-education); [Engadget](https://www.engadget.com/ai/anthropic-brings-claudes-learning-mode-to-regular-users-and-devs-170018471/))
- Evidence: Bastani's GPT Tutor is the closest RCT evidence that a hint-not-answer design removes the learning penalty (no exam gain, no harm). ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/)) Anthropic's high-scoring patterns (conceptual inquiry, asking for explanations, generate-then-question) resemble what Explanatory/Learning modes nudge towards, but the study did not test those modes. ([Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills))

### Inferences

- Claude Code Learning style is the only mode found that applies the generation effect inside real work: the developer writes the decision-bearing lines. Explanatory is closer to restudying (reading explanations), which the retrieval evidence suggests feels better than it works.
- A custom output style could encode the organisation's own guardrails (Bastani-style): link reference docs, ask the developer to predict impact before changes, or quiz on design rationale, though nothing enforces it.
- Expertise reversal suggests switching modes by familiarity: Learning for unfamiliar areas, Concise or Default where a developer already holds the theory.

### Gaps

- No controlled study found of Claude Code Learning/Explanatory styles, Claude learning mode or ChatGPT study mode on learning outcomes.
- Did not check Google Gemini "Guided Learning" or similar modes.
