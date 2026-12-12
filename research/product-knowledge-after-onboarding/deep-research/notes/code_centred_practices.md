# Code-centred practices for building product codebase understanding when agents write most of the code

Scope note: these notes cover practices that work directly on code (questions about one's own code, explain-back review, reading and prediction, deliberate unassisted practice, pairing, plan and spec review). Each section notes how the practice could sit on top of a Diátaxis-style onboarding set (reference, tutorials with videos and quizzes, how-to guides, explanations). "Verified" means I opened the primary source; "unverified" means I saw only a search summary or a citing paper.

Framing evidence used across sections:

- Anthropic RCT (Shen and Tamkin, preprint, 29 January 2026): 52 mostly junior engineers learning the Trio async library. The AI-assisted group averaged 50% on a follow-up quiz against 67% for hand-coders (Cohen's d = 0.738, p = 0.01). The AI group was about two minutes faster, which was not significant (p = 0.391). Debugging questions showed the largest gap. Verified on the Anthropic page. Source: [Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills); preprint at [arXiv 2601.20245](https://www.arxiv.org/pdf/2601.20245) (not opened).
- In the same study, how people used AI mattered. "Generation-then-comprehension" (n=2) averaged 86%, "hybrid code-explanation" (n=3) 68% and "conceptual inquiry" (n=7) 65%. "AI delegation" (n=4) averaged 39%, "progressive AI reliance" (n=4) 35% and "iterative AI debugging" (n=4) 24%. The authors say these are associations, not causes, and the subgroups are tiny. The authors write that cognitive effort, including "getting painfully stuck", is "likely important for fostering mastery". Managers are advised to build "systems or design choices" that keep engineers learning so they can still oversee AI code (paraphrase). Source: [Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills)
- Storey (arXiv, March 2026, v4 April 2026) proposes a "Triple Debt Model": technical debt (code), cognitive debt (people, "the erosion of shared understanding across a team") and intent debt (externalised rationale). She argues generative AI may reduce technical debt while speeding up the other two. I read only the abstract; it says mitigations are discussed but I did not see which ones. Source: [arXiv 2603.22106](https://arxiv.org/abs/2603.22106)
- Tavantzis, Trinkenreich, Greiler, Storey et al. (arXiv, 27 October 2026, under review at ICSE-SEIP): a grey literature review of 76 practitioner sources on cognitive debt. Mitigations reported include documenting design rationale, review-sized changes, "comprehension gates" (checkpoints confirming a developer understands a change before acceptance), knowledge-sharing rituals, and reliability metrics as signals. I read the abstract page only; I could not see how comprehension gates are run. Source: [arXiv 2610.37888](https://arxiv.org/abs/2610.37888)

## Questions about learners' own code (QLCs), including LLM-generated versions, and applying them to AI-assisted pull requests

### Takeaway

There is solid education-research evidence that people who submit working code often cannot answer simple questions about it, and that those answers predict later success better than passing tests does. LLMs can now generate such questions from a submission for fractions of a cent, with low error rates. Nobody I found has tested QLCs on professional developers' pull requests, so applying them to AI-assisted PRs is a plausible extrapolation, not a tested practice.

### Cited Findings

- Lehtinen, Lukkarinen and Haaranen (Aalto, ITiCSE 2021) asked students in an open online introductory course to explain the structure and execution of small programs they had already submitted. About one third struggled to explain their own code. Correct explanations correlated with course success and retention more strongly than submitting a correct program did. The abstract page does not give the sample size. Source: [arXiv 2104.06710](https://arxiv.org/abs/2104.06710)
- Lehtinen, Seppälä and Korhonen (Aalto, ITiCSE 2023) replicated with automatically generated QLCs in a 12-week engineering programming course: 291 students analysed (324 volunteered). 79 of 291 (27%) answered at least one QLC wrongly even though their programs passed functional tests. Students who got the "which line can jump to the except-block" or "purpose of a line" questions wrong had significantly lower median course points (p = .011 and p = .006, Bonferroni threshold .017); the variable-name question showed no difference. The authors frame wrong answers as signs of "fragile knowledge" and QLCs as possible early warnings, but call the link to outcomes a hypothesis, did not interview students, and note selection bias and a small group (10 students) for one question. Source: [arXiv 2306.16267](https://arxiv.org/html/2306.16267v1)
- Goodfellow, Booth, Fagan and Lambert (University of Strathclyde, ITiCSE 2025), "AutoMCQ": sends the student's submitted code, the exercise text and target topics to GPT-4o mini and returns multiple-choice comprehension questions inside CodeRunner/Moodle. Each set carries a disclaimer and a "This question doesn't seem right" button that triggers lecturer review. The ITiCSE paper gives no sample size or accuracy figures and says a larger study is needed. Source: [arXiv 2505.16430](https://arxiv.org/html/2505.16430v1). The paper's motivation explicitly cites students using GenAI tools such as GitHub Copilot.
- The Strathclyde follow-up journal article (Human-Centric Intelligent Systems, 2026) reports a full-scale deployment in an introductory Java class of 239 students. 134 students generated 4,704 questions at a total cost of about $0.50 (around $0.0002 per set of four). Students flagged 57 (1.2%), of which one was judged entirely incorrect, though the authors also say incorrect questions "were not always identified by students". In the pilot, the authors checked 72 questions and found 1 incorrect. End-of-class survey: 16 respondents (of 22 participants); 13/16 said the questions helped them understand their code, 11/16 said they helped identify misunderstandings, 15/16 said the questions adequately tested understanding. Class test averages rose 3% and 4% on the previous year, which the authors call "negligible". Engagement with GenAI quizzes fell from 51–63% to 36–41% of the class over the term. The authors restrict use to formative assessment because quality cannot be guaranteed. Source: [Strathprints PDF](https://strathprints.strath.ac.uk/96355/1/Goodfellow-etal-HCIS-2026-leveraging-generative-AI-to-support-code-comprehension-in-introductory-programming.pdf)
- An Aalto paper (Hellas and colleagues, 2024) tested whether LLMs can answer QLCs about code they themselves generated, and reports that the models make errors on such questions. Unverified: I saw only the search summary. Source: [arXiv 2404.11734](https://arxiv.org/html/2404.11734v1)
- Practitioner literature points the same way: the cognitive debt review lists "comprehension gates" before a change is accepted among reported mitigations. Source: [arXiv 2610.37888](https://arxiv.org/abs/2610.37888)

### Inferences

- The QLC finding transfers neatly to the agent era. Passing tests on an agent-written PR is the analogue of a student's working submission, and both say little about whether the author understands the code. The Anthropic RCT supports this for professionals, showing a comprehension gap after AI-assisted work, largest on debugging.
- A practical design: on each PR, generate three to five questions from the diff plus surrounding files (what happens on this error path, why this table and not that one, which existing module this now depends on). The author answers them without the agent before requesting review, and answers are visible to the reviewer. Strathclyde's cost figures suggest money is not the constraint; reviewer attention and author goodwill are.
- Keep it formative. Strathclyde's falling engagement and the risk of wrong questions suggest a mandatory, graded gate would breed box-ticking. A flag button, as in AutoMCQ, is cheap insurance.
- Diátaxis fit: QLCs are the code-level counterpart of the tutorial quizzes. Wrong answers can link to the relevant explanation or reference page, and recurring wrong answers show which explanation pages are missing or weak.
- Failure modes: the agent can answer the questions for the author unless answering happens in a context without it; question quality depends on the model seeing enough context beyond the diff; questions about trivia (variable names) showed no link to outcomes in the 2023 study, so questions should target control flow, purpose and failure paths.

### Gaps

- No study found that applies QLCs to professional developers, pull requests or AI-generated code in industry.
- No evidence that answering QLCs causes better understanding, as opposed to detecting its absence. The Aalto work is correlational and Strathclyde's test-score change was negligible.
- Sample size for the 2021 Aalto study not shown on the abstract page.

## Review practices that require the author to explain the change, and code review as knowledge transfer

### Takeaway

Large industrial studies at Microsoft and Google show that review is valued for knowledge transfer and team awareness as much as for defect finding, and that understanding the change is reviewing's central difficulty. That makes review the natural place to check whether an author understands agent-written code. I found no controlled study of explain-back or "explain without the agent" rules; support is practitioner advice and the general comprehension evidence above.

### Cited Findings

- Bacchelli and Bird (ICSE 2013) observed, interviewed and surveyed Microsoft developers and managers and classified hundreds of review comments. Defect finding was the top stated motivation, but reviews found fewer defects than expected and delivered other benefits: knowledge transfer, team awareness and alternative solutions. Code and change understanding was "the key aspect" of reviewing, and most developers' understanding needs were not met by tools. Verified from the Microsoft Research abstract page only, not the full paper. Source: [Microsoft Research](https://www.microsoft.com/en-us/research/publication/expectations-outcomes-and-challenges-of-modern-code-review/)
- Sadowski, Söderberg, Church, Sipko and Bacchelli (ICSE-SEIP 2018), Google: interview themes for what developers expect from review were education, maintaining norms, gatekeeping and accident prevention. "The main focus at Google ... is on education as well as code readability and understandability." Review is also used afterwards to trace history and how bugs were introduced. Median change is 24 lines; developers spend an average of 3.2 hours a week (median 2.6) reviewing. Source: [Sadowski et al. PDF](https://sback.it/publications/icse2018seip.pdf)
- Same paper, on knowledge spreading: developers who started within the past year get more than twice as many comments per change; comment counts fall with tenure, which the authors read as reviewers "needing to ask fewer questions as they build familiarity with the codebase", supporting "the hypothesis that the educational aspect of code review may pay off over time". Files seen (edited plus reviewed) grow with seniority and exceed files edited. They cite Rigby and Bird's finding that developers know about more files because of code review. Source: [Sadowski et al. PDF](https://sback.it/publications/icse2018seip.pdf)
- Practitioners report "review-sized changes" and "comprehension gates" as cognitive-debt mitigations. Source: [arXiv 2610.37888](https://arxiv.org/abs/2610.37888)
- Addy Osmani (April 2025) recommends reviewing AI code "as if a human colleague wrote it" and restating AI solutions "in plain English" to check understanding. Practitioner advice, no evidence offered. Source: [Addy Osmani, Substack](https://addyo.substack.com/p/avoiding-skill-atrophy-in-the-age)
- Anthropic's RCT found that the high-scoring usage patterns combined generation with explanation or conceptual questions, while delegation patterns scored lowest. Source: [Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills)

### Inferences

- The knowledge-transfer value in the Google and Microsoft studies flows mainly to the reviewer and through the author's having written the code. When an agent writes the code, the author's learning channel is weakened, so an explicit author explanation (PR description in the author's own words: what changed, why, what was considered and rejected, what would break) restores part of it and gives the reviewer the context Bacchelli and Bird found missing.
- Synchronous walkthroughs (author talks the reviewer through the diff with the agent closed) are a stronger version of the same check. They cost reviewer time, which Google already budgets at around three hours a week, so they suit risky or cross-cutting changes rather than every PR.
- Review-sized changes matter more when agents can produce large diffs cheaply. Google's 24-line median is a useful benchmark for what "reviewable" has looked like.
- Diátaxis fit: PR explanations that recur ("why does billing go through the ledger service?") are candidates for promotion into explanation pages; the reviewer's questions show where reference or how-to pages are missing.
- Failure modes: authors can ask the agent to write the "own words" description; rules about explanation become theatre unless reviewers actually question the author; walkthroughs add latency.

### Gaps

- No controlled or industrial study found that measures whether requiring author explanations improves author understanding of AI-generated changes.
- I did not open the full Bacchelli and Bird paper, so I cannot cite its specific percentages.
- No source found on organisations formally adopting an "explain this PR without the agent" rule with outcomes.

## Code reading and prediction exercises (predict-then-run, tracing, PRIMM, code reading clubs)

### Takeaway

Reading and predicting code before changing it is well established in school computing education (PRIMM) and promoted for professionals through code reading clubs, but the professional evidence is practitioner experience rather than trials. It suits the agent era because reviewing and supervising agent output is mostly a reading task.

### Cited Findings

- PRIMM (Predict, Run, Investigate, Modify, Make) was introduced by Sentance and Waite at WiPSCE 2017 as an extension of use-modify-create: learners predict what code will do, run it to check, investigate line by line, modify it, then make something new. Source: [Sentance slides, "The I in PRIMM"](https://www.slideshare.net/slideshow/the-i-in-primm-code-comprehension-and-questioning/233967029); [academia.edu record](https://www.academia.edu/81075856/Primm)
- The main evaluation (Sentance, Waite and Kallia, Computer Science Education, 2019) was a teacher-training, pilot and larger-scale study in English secondary schools. Unverified: the publisher page returned 403 and I could not confirm sample size or effect sizes. Source: [Taylor and Francis](https://www.tandfonline.com/doi/full/10.1080/08993408.2019.1608781)
- Code Reading Club (with Felienne Hermans among the organisers) runs group sessions on unfamiliar printed code without an IDE, with exercises such as mapping structure and picking out the most important lines; it recommends Hermans' book The Programmer's Brain. Seen through search summaries of the club site and a conference talk; I did not open the club site. Source: [Code Reading Club preview site](https://deploy-preview-64--code-reading-runner.netlify.app); [talk slides](https://speakerdeck.com/mlvandijk/reading-code-75d70c13-7234-44f6-80df-06a0000a2d3c); [Leiden University news](https://universiteitleiden.nl/en/news/2020/02/a-fusion-of-reading-and-programming)
- The Anthropic RCT's largest gap was on debugging questions, and its highest-scoring pattern was "generation-then-comprehension" (generate, then work to understand). Source: [Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills)

### Inferences

- A team version: in a weekly 45-minute session, pick a recently merged agent-written module, have people predict behaviour for given inputs or failure cases, then run it. This is PRIMM's predict-run-investigate stage applied to the product's own code, and it uses code nobody on the team "wrote" by hand.
- Diátaxis fit: this is a tutorial format whose material is live product code rather than a frozen example. Predictions that fail point to gaps in explanation pages; the session can end by updating reference.
- Costs: facilitator time and choosing good snippets. Failure mode: sessions drift into generic code-style debate unless the questions are about behaviour.

### Gaps

- Could not verify PRIMM's quantitative results.
- Found no study of predict-then-run or code reading clubs with professional developers, or measuring codebase knowledge outcomes.

## Deliberate no-AI practice: katas, no-AI days, codebase treasure hunts, debugging drills

### Takeaway

"No-AI days" and "try it yourself first" are discussed by practitioners in 2025-2026, mostly as protection against skill atrophy. The closest rigorous support is indirect: the Anthropic RCT links unassisted effort to better comprehension and debugging. I found no study of no-AI days, katas or treasure hunts in teams.

### Cited Findings

- Addy Osmani (April 2025) recommends no-AI days (citing a developer who keeps "one day a week where he writes code from scratch"), attempting problems before asking AI ("Always attempt a problem yourself before asking the AI"), a fixed period of solo debugging, and a learning journal of "AI assists" to find gaps and practise them unassisted. Source: [Addy Osmani, Substack](https://addyo.substack.com/p/avoiding-skill-atrophy-in-the-age)
- Anthropic's authors write that cognitive effort, including "getting painfully stuck", is "likely important for fostering mastery". The AI group's deficit was largest on debugging questions. Source: [Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills)
- A BCG piece reports 38% of engineering leaders agreeing AI tools have reduced direct mentoring of juniors. Unverified: from search summary only. Source: [BCG](https://www.bcg.com/x/the-multiplier/rebuilding-the-engineering-growth-ladder-with-ai)
- Pluralsight advises leaders to "create protected learning time". Vendor blog; seen in search summary only. Source: [Pluralsight](https://www.pluralsight.com/resources/blog/business-and-leadership/stopping-ai-skills-decay)
- Coding assistants now ship learning modes (Claude Code's Learning and Explanatory output styles, ChatGPT Study Mode), cited as aids. Seen in search summary of a CIO article. Source: [CIO](https://www.cio.com/article/4125236/ai-use-may-speed-code-generation-but-developers-skills-suffer-2.html)

### Inferences

- For product knowledge (as opposed to general coding skill), the most relevant no-AI drills are product-specific: "treasure hunts" (find where a given customer-visible behaviour is implemented, using only search and reading), and debugging drills that replay a real past incident on a branch. These train exactly the debugging and navigation skills the RCT found weakest.
- A full no-AI day costs a day of agent productivity; a narrower rule (first 30 minutes of any bug unassisted, or one drill a fortnight) is cheaper and easier to sustain.
- Diátaxis fit: drills are how-to guides inverted. The guide is withheld during the drill and offered afterwards as the answer key, which also tests whether the how-to is accurate.
- Failure modes: perceived as nostalgia or punishment; generic katas build general skill but not knowledge of this product.

### Gaps

- No primary source found describing a named company running no-AI days, katas or codebase treasure hunts, or measuring results.
- No evidence on the dose needed (how much unassisted work preserves skill).

## Pairing and ensemble (mob) programming with agents

### Takeaway

Industrial pair programming research (Zieris, Prechelt and colleagues at FU Berlin) shows pairing carries heavy knowledge transfer, but that the transfer depends on learnable skills and specific behaviours rather than happening automatically. I found no study of human pairs or ensembles sharing an agent; the "one drives the agent, one navigates" model is untested.

### Cited Findings

- Ververs, Lam and Prechelt (arXiv, July 2025, revised October 2025): grounded theory from 17 recorded industrial pair programming sessions (18 developers, 5 German companies) plus interviews with 6 developers from 4 more companies. Pair programming "often involves heavy knowledge transfer", mainly from one partner to the other. They describe six facets of effective Teacher behaviour (for example "Prioritizing Knowledge Transfer"), two of effective Student behaviour (for example "Expressing Knowledge Wants"), four Teacher anti-patterns (for example "Pushing Unwanted Knowledge") and one Student anti-pattern ("Failing to Provide a Back Channel"). Source: [arXiv 2507.10305](https://arxiv.org/abs/2507.10305)
- Earlier Zieris and Prechelt work (ESEM 2014 "On Knowledge Transfer Skill in Pair Programming"; 2016 grounded theory; ICSE 2020 on session dynamics and knowledge gaps; Zieris PhD thesis 2020 introducing "Togetherness" and push and pull modes) reportedly finds that knowledge transfer skill does not emerge automatically from development skill but can probably be learned. Unverified: from search summaries and citing papers. Source: [GI digital library record](https://dl.gi.de/items/61db3fb4-5b56-4ec7-b321-d953ba32ff38/full); [arXiv 2102.06460](https://arxiv.org/pdf/2102.06460.pdf)
- Osmani recommends staying "in the driver's seat" when pairing with an AI, iterating on its drafts. Source: [Addy Osmani, Substack](https://addyo.substack.com/p/avoiding-skill-atrophy-in-the-age)

### Inferences

- Human pairing around an agent can restore the explanation channel that solo agent use removes: the person who knows the area navigates and explains why the agent's plan is wrong or right, the newcomer drives the prompts. The FU Berlin findings suggest this works only if the expert prioritises transfer and the learner states what they want to know.
- The anti-patterns transfer directly: an expert who takes over the prompting is "pushing", and a learner who silently watches the agent is "failing to provide a back channel".
- Ensembles suit occasional high-value sessions (a new subsystem, an incident follow-up) more than daily work, given the cost of several people per task.
- Diátaxis fit: pairing is where tacit knowledge surfaces; a short note at the end of a session ("what did we explain that is not in the docs?") turns it into explanation pages.

### Gaps

- No empirical study found of human-human pairing or mob programming with an AI agent and knowledge-transfer outcomes.
- I did not locate Microsoft pairing studies on knowledge transfer in this session.

## Writing the spec or plan before prompting, and reviewing agent plans, as a comprehension check

### Takeaway

Spec-driven development (spec-kit, Kiro) puts a written spec and plan in front of the human before code exists, which in principle forces the author to show they understand the change. The one detailed practitioner evaluation I opened found the artefacts verbose and tedious to review and warns of a "false sense of control". There is no evidence yet that it improves developer understanding.

### Cited Findings

- Birgitta Böckeler (Thoughtworks, martinfowler.com, 15 October 2025) tried spec-kit, Kiro and Tessl. On spec-kit's output: "very verbose and tedious to review." She says "I'd rather review code than all these markdown files" and that an effective tool "would have to provide a very good spec review experience". Agents often ignored the specs, prompting her question "False sense of control?" Kiro's requirements-design-tasks structure made it "more intuitive to understand the mental model". She favours small iterative steps over heavy up-front specification. She quotes GitHub's framing: "your role isn't just to steer. It's to verify." The article does not assess developer understanding directly. Source: [martinfowler.com](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- Storey's model treats intent debt (lost rationale, goals, constraints) as separate from cognitive debt; written specs and plans are a way to pay down intent debt. Source: [arXiv 2603.22106](https://arxiv.org/abs/2603.22106)
- Practitioners list "documenting design rationale" among cognitive debt mitigations. Source: [arXiv 2610.37888](https://arxiv.org/abs/2610.37888)

### Inferences

- The comprehension check is in the human writing the short intent first (problem, constraints, which modules should change and why), not in reviewing a long agent-generated spec. A short human-written plan that the agent's plan is then compared against tests understanding; reviewing pages of agent prose mostly tests stamina.
- Reviewing the agent's plan before code is cheaper than reviewing the diff, and a reviewer can ask the author the QLC-style questions at plan stage ("which existing service handles this today?").
- Diátaxis fit: accepted plans and their rationale are raw material for explanation pages and architecture decision records, closing the intent-debt gap Storey describes.
- Failure modes: verbosity, as Böckeler found; the agent writing the "human" plan; specs drifting from the code because agents ignore them.

### Gaps

- No empirical study found that measures whether writing or reviewing specs or plans improves developers' understanding of AI-generated code.
- I did not read the full Storey paper, so I cannot say which mitigations it proposes.
