# Research report: The Expertise Trap: why knowing more can make people worse at seeing what they don't know, and how a team balances confident discussion with a culture of investigation and research

Possible essay for the leadership pillar of Lee Sinclair's site, from the article_ideas.md entry "The Expertise Trap" (2027-01-01). Lee's added angle: the balance between a team that has good discussion and real knowledge, and a culture of investigation and research. Experts are valuable because they answer quickly; the trap is that a good-enough answer arrives first and closes the question. Too much investigation is its own failure (analysis paralysis, re-litigating settled decisions). The research should find what the evidence says about when to trust the expert's first answer and when to open the question, and what structures (not exhortations to humility) make that work. Do not lead with Dunning-Kruger, which is about the least skilled and which Dawson and de Meza (2026) dispute. Several items were so far seen only second-hand (press releases, abstracts described by other papers): open the primary source before marking anything verified, and record when a fetch was refused. Overlap to avoid: "Measuring Yourself Against the Machine", "The Chair of Memory", "The Myth of the Heroic Developer", "Cut the List, Not the Criticism"; the Honeycomb incident (article_ideas 12-30) is a candidate case, but not of an expert refusing to revert (see that item), and the Athena essay (mētis, keeping the second option open) a possible callback. Result: the sources do not support "knowing more makes people worse at seeing what they don't know". They support a narrower claim: even experts can stop at a good-enough first answer. Lee's new angle (2027-01-02): the local expert problem is one of convenience. The nearest answer wins because it is close to hand, and coding agents are fast but narrowly focused on the problem in front of them, so developers need to raise the periscope and see the landscape before committing to a path. The agent claims are untested so far: record evidence against them as carefully as evidence for them, including whether agents look around when asked to.

Fields marked uncertain by the researching agent are left out of each section and listed at its end. Every quote should be checked against the named source before it goes into an essay.

## Contents

1. [Atir, Rosenzweig and Dunning 2015: overclaiming by self-perceived experts](#atir-rosenzweig-and-dunning-2015-overclaiming-by-self-perceived-experts) - Evidence: experiments | Read: full text
2. [Bilalić, McLeod and Gobet 2008: the Einstellung effect in chess experts](#bilalić-mcleod-and-gobet-2008-the-einstellung-effect-in-chess-experts) - Evidence: small lab experiments | Read: full text; effect sizes from the authors' later summary
3. [Sheridan and Reingold 2013: the limits of Einstellung](#sheridan-and-reingold-2013-the-limits-of-einstellung) - Evidence: small lab experiment | Read: full text
4. [Ottati et al. 2015 earned dogmatism, and Calin-Jageman 2018 replication](#ottati-et-al-2015-earned-dogmatism-and-calin-jageman-2018-replication) - Evidence: experiments and replication | Read: abstracts only; 2015 paper second-hand
5. [Dane 2010: cognitive entrenchment](#dane-2010-cognitive-entrenchment) - Evidence: theory paper | Read: abstract only
6. [Dawson and de Meza 2026: Dunning-Kruger as artefact and expert overconfidence](#dawson-and-de-meza-2026-dunning-kruger-as-artefact-and-expert-overconfidence) - Evidence: theory paper with data reanalysis | Read: full text and one of two supplements
7. [Curse of knowledge: Camerer, Loewenstein and Weber 1989; Hinds 1999](#curse-of-knowledge-camerer-loewenstein-and-weber-1989-hinds-1999) - Evidence: lab experiments | Read: Camerer full text; Hinds abstract only
8. [Tetlock: expert political judgment and superforecasters](#tetlock-expert-political-judgment-and-superforecasters) - Evidence: observational study and field experiment | Read: papers and one book chapter; key book chapters second-hand
9. [Intellectual humility research](#intellectual-humility-research) - Evidence: mostly correlational studies, some experiments | Read: review full text; most studies abstract only
10. [Hidden profiles: Stasser and Titus 1985](#hidden-profiles-stasser-and-titus-1985) - Evidence: lab experiment and meta-analyses | Read: 1985 study full text; 2012 meta-analysis abstract only
11. [Nemeth: devil's advocate versus authentic dissent](#nemeth-devils-advocate-versus-authentic-dissent) - Evidence: small lab experiments | Read: abstracts only
12. [Edmondson: psychological safety and team learning](#edmondson-psychological-safety-and-team-learning) - Evidence: field study | Read: main sections of the full text
13. [Consider the opposite and the pre-mortem](#consider-the-opposite-and-the-pre-mortem) - Evidence: lab experiments and practitioner article | Read: abstracts and article opening only
14. [Chamberlin and Platt: multiple working hypotheses and strong inference](#chamberlin-and-platt-multiple-working-hypotheses-and-strong-inference) - Evidence: essays, no data | Read: full text
15. [March 1991: exploration and exploitation](#march-1991-exploration-and-exploitation) - Evidence: computer simulation | Read: abstract only
16. [Eisenhardt 1989: fast decisions use more information](#eisenhardt-1989-fast-decisions-use-more-information) - Evidence: case study of eight firms | Read: full text
17. [Reversible and irreversible decisions](#reversible-and-irreversible-decisions) - Evidence: practitioner opinion | Read: full text of both letters
18. [Writing decisions down: design docs, RFCs and ADRs](#writing-decisions-down-design-docs-rfcs-and-adrs) - Evidence: practitioner opinion, a few small studies | Read: full text of the main sources
19. [Incident learning and the expert who will not revert](#incident-learning-and-the-expert-who-will-not-revert) - Evidence: one incident report, practitioner opinion, review chapter | Read: full text of the main sources
20. [Do coding agents look around before they commit](#do-coding-agents-look-around-before-they-commit) - Evidence: benchmark run analyses, one controlled test, one position paper | Read: main text of most; added papers in part
21. [Language models and the Einstellung effect](#language-models-and-the-einstellung-effect) - Evidence: benchmark tests, mostly preprints | Read: main results of each paper
22. [Cognitive biases in LLM-assisted software development](#cognitive-biases-in-llm-assisted-software-development) - Evidence: small observational studies, no control groups | Read: main paper full text
23. [Generative AI and design fixation](#generative-ai-and-design-fixation) - Evidence: lab experiment, mixed later studies | Read: main paper full text; later studies in part or abstract only

## Atir, Rosenzweig and Dunning 2015: overclaiming by self-perceived experts

### Source

**Source and edition:** 

> Atir, S., Rosenzweig, E., & Dunning, D. (2015). When Knowledge Knows No Bounds: Self-Perceived Expertise Predicts Claims of Impossible Knowledge. Psychological Science, 26(8), 1295-1303. doi:10.1177/0956797615588195 (PMID 26174782). Version read: the OnlineFirst full text (pages 1-9, published 14 July 2015) posted on the first author's website, https://static1.squarespace.com/static/59c4844359cc686a11bd4910/t/59d537f8e45a7cb9302b399b/1507145807461/Atir_2015_Psychological+Science.pdf. Abstract also checked against Europe PMC. Data and Study 1 and 4 materials: https://osf.io/2m8cu.

**Date:** 

> Published online 14 July 2015; print issue August 2015 (vol. 26, no. 8). Received 6 Dec 2014, revision accepted 2 May 2015.

### Content

**What it says:** 

> Five studies (labelled 1a, 1b, 2, 3 and 4), all online with US Mechanical Turk workers, 671 participants analysed in total. Overclaiming was measured as the false-alarm rate on invented items (averaged over six rating cutoffs), always with accuracy (hit rate minus false-alarm rate) controlled, following Paulhus et al.'s Overclaiming Questionnaire. Study 1a (N = 100): people rated their own personal-finance knowledge (two 7-point items) and their knowledge of 15 finance terms, 12 real and 3 invented (pre-rated stocks, fixed-rate deduction, annualized credit). 93% claimed some knowledge of at least one fake term; self-perceived knowledge predicted overclaiming, b = 0.09, t(97) = 9.17, p < .001. Study 1b (N = 202) repeated this and added a five-question FINRA financial-literacy quiz, so ACTUAL KNOWLEDGE WAS CONTROLLED here: self-perceived knowledge still predicted overclaiming with quiz score in the model, b = 0.09, t(198) = 11.73, p < .001. Quiz score itself also predicted more overclaiming (b = 0.05 alone; b = 0.02, p = .033 with self-perception in the model), and self-perceived and actual knowledge correlated r = .32. An unplanned order effect appeared in 1b only. Study 2 (N = 124): self-rated knowledge in biology, philosophy and literature predicted overclaiming in that same domain even after controlling for self-ratings in the other two (within-domain bs 0.05 to 0.12); only 2 of 12 cross-domain paths were significant, so a general tendency explains some but not all of it. Study 3 (N = 97, 49 warned vs 48 not; 95 after excluding two outliers): a bolded warning that some items did not exist lowered overclaiming overall (d = 0.45, though this fell to non-significant, p = .128, once accuracy was controlled) but did not weaken the link between self-perceived knowledge and overclaiming (interaction b = -0.005). The authors read this as honest, not strategic, overclaiming. Note the warning study used biology, philosophy and history items, not finance. Study 4 (N = 148; easy quiz 49, hard quiz 50, no quiz 49): an easy US geography and travel quiz raised self-rated geography knowledge (6.37 vs 5.40 on a 10-point scale, d = 0.42) and raised claimed familiarity with three invented places (Monroe, Montana; Lake Othello, Wisconsin; Cashmere, Oregon): easy 0.16 vs hard 0.05 (d = 0.57) and vs no quiz 0.07 (d = 0.60). Only 43% claimed any familiarity with a fake place here. So the fakes in Study 4 were two towns and a lake, not only cities. The discussion speculates that self-perceived experts infer 'I should know this' and feel familiarity, or run a confirmation-biased memory search, and warns that overclaiming may stop people from learning in the areas they think they already know.

**Locator and quote:** 

> Abstract, p. 1: "Studies 1a and 1b showed that self-perceived financial knowledge positively predicts claiming knowledge of nonexistent financial concepts, independent of actual knowledge." Study 1b results, p. 3: "When genuine knowledge was entered into the model with self-perceived knowledge, self-perceived knowledge remained a highly significant predictor of overclaiming, b = 0.09, t(198) = 11.73, p < .001." Study 3, p. 6: the warning "reduced overclaiming as a whole but neither eliminated nor attenuated the positive relationship between self-perceived knowledge and overclaiming." Discussion, p. 7: "the more individuals believe they know about a domain, the more likely they are to claim knowledge in that domain that they cannot possibly possess."

### Evidence

**Verification status:** 

> Primary opened: full text (author-posted OnlineFirst PDF, 9 pages, identical pagination to the journal's online version). Abstract cross-checked on Europe PMC. The journal page (psychologicalscience.org) refused the fetch with 403, and PubMed served a cookie wall.

**Evidence strength:** 

> Peer-reviewed experiments (four correlational studies plus one randomised manipulation, Study 4), with Open Data badge.

**Conflict of interest:** 

> None declared by the authors. Funded by a Templeton Foundation grant through the THRIVE Center ('Cognitive Habits of Intellectual Humility', to Dunning). No related product or consultancy sold.

**Caveats:** 

> Online MTurk samples of 97 to 202 people, not professionals or real experts; 'experts' here means people who rate themselves highly, mostly on everyday domains (personal finance, general biology, US geography). The outcome is a self-rated familiarity or knowledge rating for three planted fake items per domain, with no decision or cost attached. Actual knowledge was controlled only in Study 1b, with a short five-item quiz (mean 3.7 of 5, so a ceiling is possible), and indirectly in Study 4 by randomisation. The warning lowered overall overclaiming; what it failed to change was the slope linking self-perception to overclaiming, so 'a warning did not stop it' is only true in that narrower sense. Study 4's manipulation shifted self-ratings modestly (d = 0.42) and overall fake-place claims were low (43% claimed any). Some press coverage gives different study and participant counts (e.g. 'five studies involving 570 participants'); the paper's own numbers sum to 671 analysed. Nothing here shows team behaviour, group discussion or engineering work.

**Counter case:** 

> The authors' own 2024 follow-up (17-study meta-analysis plus medical and developmental-psychology experts vs novices) shows that real expertise modestly protects against overclaiming. So the trap is feeling expert, not being expert, and the essay cannot use this paper to say that knowing more makes people worse at seeing what they don't know. Separately, overclaiming on a familiarity scale can reflect a lenient response criterion or plausible-sounding foils (the authors note that more knowledgeable people have more to draw on when judging 'plausible-sounding foils'), rather than a real belief that drives decisions.

### Argument

**Claim supported:** 

> Supports 'expertise narrows search' only indirectly and in a reframed form: confidence in one's own expertise makes people report familiarity they cannot have, independent of (Study 1b) and caused by (Study 4) that self-perception. It is moderate support for the idea that in discussion, the person who feels most expert is the one most likely to treat an unknown as known, and weak support for any claim about genuine experts. Combined with the 2024 follow-up it supports a sharper line: the danger is self-perceived expertise outrunning real knowledge, which is exactly what confident discussion rewards.

**Side of balance:** 

> For investigation and research, and for a rule that decides between them: do not take a confident 'I know this' as evidence; check it.

**Structural fix:** 

> The paper offers no practice. What it rules out is useful: a general warning ('some of this may be wrong') lowered overclaiming overall but did not touch the self-perceived-expert effect, so reminders to be careful are not enough. Implied structures: test claimed knowledge against something checkable (Study 1b's quiz, i.e. ask for the source, the log, the doc) rather than accepting stated familiarity; and avoid 'easy win' framings before a decision, since Study 4 shows that an easy warm-up raised false familiarity. The 2024 follow-up suggests the check matters most for the people who see themselves as the experts.

**Leadership action:** 

> Treat 'yes, I know that system' in a design review or incident as a claim to verify, not a conclusion, particularly from whoever is seen or sees themselves as the local expert. Ask for the artefact behind the familiarity (code path, runbook, metric) before the discussion closes. Do not rely on generic caution messaging to fix it. Be wary of rituals that make a team feel expert just before judging (recapping past wins, easy questions first), since boosting felt expertise increased false recognition.

### Site

**Overlap:** 

> Already named in the 'Expertise Trap' entry in article_ideas.md (2027-01-01), which read only the APS press release; this full-text read corrects it: actual knowledge was controlled in Study 1b, there are five studies not 'a series', the warning cut overall overclaiming but not the expert link, and the fake places were two towns and a lake. Light overlap with 'Measuring Yourself Against the Machine' (self-assessment) and 'Checking Isn't Catching' (verification); contrasts with the Athena essay's metis theme of keeping a second option open.

### Other info

**Left out as uncertain:**

- replication_status

*Source file: results/Atir_Rosenzweig_and_Dunning_2015_overclaiming_by_selfperceived_experts.json*

## Bilalić, McLeod and Gobet 2008: the Einstellung effect in chess experts

### Source

**Source and edition:** 

> Bilalić, M., McLeod, P., & Gobet, F. (2008). Why good thoughts block better ones: The mechanism of the pernicious Einstellung (set) effect. Cognition, 108(3), 652-661. doi:10.1016/j.cognition.2008.05.005. Version read: the authors' accepted manuscript ('in press'), Brunel University repository, https://bura.brunel.ac.uk/bitstream/2438/2276/1/Einstellung-Cognition.pdf (handle https://bura.brunel.ac.uk/handle/2438/2276). Companion review read in full: Bilalić, M., McLeod, P., & Gobet, F. (2010). The mechanism of the Einstellung (set) effect: A pervasive source of cognitive bias. Current Directions in Psychological Science, 19(2), 111-115. doi:10.1177/0963721410363571. Version read: accepted manuscript, https://bura.brunel.ac.uk/bitstream/2438/5777/1/Fulltext.pdf. The effect-size-by-skill figures come from a third paper, cited by both: Bilalić, McLeod & Gobet (2008b), Inflexibility of experts: Reality or myth? Quantifying the Einstellung effect in chess masters. Cognitive Psychology, 56, 73-102 (not opened; its numbers are taken from the authors' own summaries in the two papers above).

**Date:** 

> Cognition paper published September 2008 (Crossref issue date; volume 108, issue 3). Current Directions paper April 2010 (19(2)). Cognitive Psychology paper 2008 (vol. 56).

### Content

**What it says:** 

> The Cognition paper is about mechanism, not size. The size of the effect was measured in the companion Cognitive Psychology paper, and the two are often run together. Setup (both papers): a chess position with two winning lines. One is smothered mate, a famous five-move pattern every trained player knows. The other is a less familiar three-move mate. Players are told to find the shortest way to win. Those who settle on the smothered mate are then shown a near-identical position with one bishop moved (c6 to h5) so the smothered mate no longer works; every expert then finds the three-move mate, so they could find it, they just did not while the familiar line was on the board. Effect size by skill level (Cognitive Psychology 2008, as summarised in Table 1 of the 2010 paper): with the familiar solution present, 50% of International Masters (+5 SD), 18% of Masters (+4 SD) and 0% of Candidate Masters (+3 SD) found the shorter mate, against 100% of each group when the familiar line was removed. Weaker control players who only saw the one-solution version scored 63% (Class A, +2 SD), 13% (Class B, +1 SD) and 0% (Class C, average). Matching these up, the familiar solution cut experts' performance to that of players about three standard deviations (roughly 600 Elo) weaker. Grandmasters all found the short mate in this problem but fell for the effect in harder versions, and with easier versions Candidate Masters escaped while weaker players were caught, so the effect appears at every skill level once problem difficulty is matched to the player. Stronger players resist it more, but none are immune. Cognition 2008, Experiment 1 (eye tracking): 10 male Candidate Masters (mean Elo 2090), 5 per group. Group 1 saw only the one-solution problem and all solved it (mean 79 s, SD 25). Group 2 saw the two-solution problem; all five announced the smothered mate as shortest (mean 37 s, SD 20) and all said in retrospective protocols that after finding it they had looked for a shorter mate. Their eye movements said otherwise: the share of time on the smothered-mate squares (f7, g5, g8) stayed high across all six time intervals, with no shift toward the optimal-solution squares (b2, h6, h7, g7) (interaction F(5,20) = 0.6, ns). Group 1's gaze moved progressively onto the optimal squares before solving (F(5,20) = 11.9, p < .001, partial eta squared .75). When Group 2 was then given the one-solution problem, their gaze shifted to the optimal squares in the same way (F(5,20) = 5.4, partial eta squared .57). They did glance at the optimal squares while stuck, so they were not blind to the features; they failed to integrate them. Experiment 2: 23 new experts (3 IM, 9 M, 11 CM) saw only the one-solution problem and solved it in roughly half the time taken by 23 skill-matched players from the earlier study who had first been trapped by the two-solution version (t(44) = 2.16, p = .036, d = .65; no skill by group interaction). The first idea kept slowing people after it had been taken away, like a decaying prime. The authors' interpretation: a familiar pattern activates a schema, which steers attention toward information that fits it and away from information that does not, so the person feels they are searching openly while their search is confined. They link this, speculatively, to confirmation bias, negative transfer, Tetlock's forecasting experts and scientists discounting data. The 2010 Current Directions paper restates both results for a general audience and adds that this mechanism 'ensures a speedy response in familiar situations' and is 'a blessing' as well as a curse, then proposes (as a hypothesis for future work, not a finding) that it underlies many biases across problem solving, reasoning, perception and memory.

**Locator and quote:** 

> Cognition 2008 abstract: 'Having found one solution, expert chess players reported that they were looking for a better one. But their eye movements showed that they continued to look at features of the problem related to the solution they had already thought of.' Introduction, p. 8 of manuscript: 'players believed that they were actively searching for better solutions when in fact they continued to look at aspects of the problem related to the first idea they considered. This is why the Einstellung effect is pernicious - people do not realize that it is influencing their thoughts.' Effect size, manuscript pp. 6-7: 'the presence of a familiar solution that first came to mind reduced the problem solving performance of the experts to that of players about three standard deviations lower in skill.' Skill-level percentages: Table 1 of the 2010 Current Directions paper. Sample sizes: Table 1 (Exp. 1, n = 5 + 5) and Table 3 (Exp. 2, n = 23 + 23) of the Cognition manuscript. 2010 abstract: 'This bias continues unconsciously even when the player believes he is looking for alternatives. The result is that alternatives to the first idea are ignored.'

### Evidence

**Verification status:** 

> Primary opened, full text, for both the 2008 Cognition paper and the 2010 Current Directions paper (authors' accepted manuscripts on the Brunel repository, not the typeset journal versions). DOIs and issue data confirmed via Crossref. The 2008 Cognitive Psychology paper, which holds the effect-size data, was not opened; its figures are as reported by the same authors in the two papers read.

**Evidence strength:** 

> Peer-reviewed lab experiment with eye tracking (Cognition 2008); the quantification comes from a larger peer-reviewed experiment series (Cognitive Psychology 2008); the 2010 paper is a short theory and review piece by the same authors.

**Caveats:** 

> The eye-tracking experiment is tiny: five Candidate Masters per group, all male, from Oxford-area clubs. One chess position carries most of the weight; other problems are reported in the Cognitive Psychology paper, not this one. The familiar solution actually works (it mates in five), so what the experts failed at is finding the best answer when they already had a correct one, not avoiding an error; the instruction 'shortest way to win' was chosen precisely because it is hard to call the shorter mate 'better'. Sheridan & Reingold show the trap largely disappears when the familiar answer is plainly wrong. 'Three standard deviations' is a performance match on one task, not a permanent loss of skill. Retrospective protocols were collected after solving, and the critical-square sets were chosen by a separate panel of eight experts, so the gaze measure depends on those choices. The Exp. 2 comparison group came from an earlier study with different equipment and think-aloud procedure. A small numerical inconsistency exists across the authors' own write-ups: the 2010 footnote gives 37 s versus 78 s for the one-solution problem, while Exp. 1 of the Cognition paper reports 79 s versus 148 s and Exp. 2 reports 'roughly half' without exact means in the text. The leap from chess to scientists, doctors and political experts is argued by analogy in the discussion, not tested. Nothing here involves groups, discussion or teams; it is individual cognition.

**Counter case:** 

> Stronger players resisted the effect better at every level (IM 50% vs Master 18% vs Candidate Master 0%), and Grandmasters escaped it on this problem, so on these data more expertise means less fixation, not more; the trap is that no level of expertise removes it. The authors themselves call the mechanism efficient: satisficing on a good-enough answer saves time, and in most real situations the familiar solution is fine. Sheridan & Reingold found experts disengage quickly from familiar moves that are bad, which suggests expert pattern recognition does filter obvious errors. A leader could also argue that in engineering the cost of a five-move answer instead of a three-move one is usually small, so forcing searches for alternatives every time would waste more than it saves.

### Argument

**Claim supported:** 

> Strongly supports 'expertise narrows search': it is the cleanest direct evidence that a familiar answer confines where experts look, and that experts report searching when they are not. The self-report gap is the key point for the essay, because it means asking an expert 'did you consider alternatives?' gets a sincere yes that may be wrong. It gives indirect support to 'structure reopens them', since the only thing that broke the fixation in the experiment was changing the problem so the familiar answer stopped working (an outside intervention, not willpower). It says nothing directly about discussion or team speed.

**Side of balance:** 

> For investigation and research, with a qualification: it argues that an expert's own sense of having searched cannot be trusted once a good answer has arrived, while conceding that the fast first answer is usually good.

**Structural fix:** 

> Not proposed by the authors, who stop at mechanism. The experimental design implies one: remove or disable the familiar answer and ask again. In the study, taking the smothered mate off the board is what made every expert find the better line. Translated, that means asking 'if we could not do it the usual way, what would we do?' as a standard step, or having someone who was not anchored on the first answer look at the problem. The Exp. 2 result (the first idea keeps slowing people after it is removed) suggests that fresh eyes work better than asking the same person to reconsider.

**Leadership action:** 

> Treat 'I looked at other options' from the person who proposed the first solution as weak evidence, however honest. On design reviews and incident calls, when the first proposal comes from the most experienced engineer and it plainly works, add a deliberate step that takes that option off the table for five minutes and asks for the next best one, or ask someone who has not yet seen the proposal to sketch their approach first. Save this for decisions where the good-enough answer might be costly (architecture, long-lived interfaces, repeated incidents), not for every choice, since the finding also shows the quick answer is usually right and the trap mostly bites when the familiar answer is good but not best.

### Site

**Overlap:** 

> article_ideas.md 'The Expertise Trap' entry (2027-01-01) already cites this work but says the abstract was not opened and describes it from Sheridan and Reingold; that can now be corrected to full text read, and the three-standard-deviation figure should be attributed to the 2008 Cognitive Psychology paper, not the Cognition paper. It sits next to the Athena essay's mētis angle (keeping the second option open) and is distinct from 'Measuring Yourself Against the Machine' and 'The Chair of Memory'. Some thematic contact with 'Checking Isn't Catching' (reviewers believing they checked), but no shared source was found.

### Other info

**Left out as uncertain:**

- conflict_of_interest
- replication_status

*Source file: results/Bilalić_McLeod_and_Gobet_2008_the_Einstellung_effect_in_chess_experts.json*

## Sheridan and Reingold 2013: the limits of Einstellung

### Source

**Source and edition:** 

> Sheridan, H. and Reingold, E. M. (2013). The Mechanisms and Boundary Conditions of the Einstellung Effect in Chess: Evidence from Eye Movements. PLoS ONE 8(10): e75796. doi:10.1371/journal.pone.0075796. PMID 24124515, PMCID PMC3790829. Version read: full-text JATS XML from https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0075796&type=manuscript (article page https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0075796). Appendix S1 (DOCX with per-move frequencies) was not opened.

**Date:** Published 4 October 2013 (received 5 July 2013, accepted 20 August 2013)

### Content

**What it says:** 

> Eye-tracking study of the Einstellung (mental set) effect, where a familiar solution blocks a better one. Sample: 34 chess players, 17 experts (mean Canadian Chess Federation rating 2223, range 1876 to 2580; mean age 30) and 17 novices (unrated but active club players; mean age 26), recruited from online forums and Toronto/Mississauga clubs. Task: choose White's best move, as quickly and accurately as possible, with a 3-minute cap, on 4 experimental problems mixed with 8 fillers in a fixed order. Each experimental problem had a familiar-looking checkmate pattern (the Einstellung move, always a check inside a marked corner 'target region') that did not actually work because of Black's defenders, plus a better move elsewhere on the board. Problem 1: the Einstellung move (Ba7) was good but not best (optimal Ng2). Problems 2 to 4: the Einstellung moves were blunders (Qg7; Qa7/Qa8; Rg8/Nf7) that lost material or weakened White, with optimal moves Na3, Rg5 and Rb3. Move quality was rated by five outside experts (three IMs rated above 2300 FIDE, two GMs above 2500) and by two engines (Houdini 2 Pro, Deep Rybka 4). Findings: experts chose better moves overall (expert ratings t(32) = 6.04, p < .001; engine scores t(32) = 4.93, p < .001). But on Problem 1, exactly the same proportion of experts and novices took the good-but-suboptimal familiar move: 8 of 17 in each group. The other 9 experts found the optimal moves (Ng2 or Nc2). On the blunder problems, all experts and most novices avoided the familiar move. Both groups looked at the target region fast (first fixation 407 ms for experts, 719 ms for novices) and most said in interview that they considered the familiar move first. On Problem 1, players who picked the familiar move, expert or novice, kept looking at the target region throughout the trial (no linear decline), whereas the 9 optimal-move experts gradually looked away (linear trend F(1,34) = 43.45, p < .001). On the blunder problems both groups disengaged over time. Of the 16 players who chose Ba7, 2 experts and 4 novices still thought it led to mate; the rest thought it improved White's position, and some experts said they were unsure it was best. The authors' explanation: a blunder gives feedback that the familiar idea fails, which motivates further search; a good-enough move gives no such signal, so the problem feels solved. They conclude the effect is 'especially pernicious when problem-solvers are not given feedback that they are using a suboptimal strategy'.

**Locator and quote:** 

> Results, 'Analysis of Move Quality': 'an equal proportion of novices and experts selected the suboptimal Einstellung move in Problem 1 (i.e., 8 out of 17 players for both groups) instead of the optimal move on the board... However, when the Einstellung move was a blunder (i.e., Problems 2, 3 and 4), all of the experts and the majority of the novices were able to avoid selecting the Einstellung move.' Discussion, paragraph 3: 'the Einstellung effect may be especially pernicious when problem-solvers are not given feedback that they are using a suboptimal strategy.' Participants: Method, 'Participants' (17 experts, 17 novices, mean CFC rating 2223). Eye-movement figures: Table 1 and Figure 2.

### Evidence

**Verification status:** 

> primary opened (full text, PLoS ONE JATS XML); Appendix S1 with per-move counts for Problems 2 to 4 not opened

**Evidence strength:** peer-reviewed experiment (small-sample lab eye-tracking study)

**Conflict of interest:** 

> None declared ('The authors have declared that no competing interests exist'). Funded by an NSERC grant to Reingold; academic authors with no related product or consultancy.

**Caveats:** 

> Only one suboptimal-move problem (Problem 1), so the headline 8 of 17 rests on a single position and 17 trials per group. Small sample (34). Fixed trial order, with Problem 1 always the first experimental problem, so the suboptimal versus blunder contrast is confounded with order and with specific positions. 'Expert' means club-to-master level (CFC 1876 to 2580), novices were unrated, and the task was lab puzzles with a 3-minute cap, not real games or team decisions. The study does not show that expertise makes people worse: experts were better overall and no worse than novices on Problem 1. It shows expertise did not protect against a good-enough familiar answer. Retrospective reports are self-report gathered after the session. The feedback explanation for the blunder effect is the authors' interpretation, not directly tested. Two novice trials were excluded.

**Counter case:** 

> The same data show expertise working: experts chose better moves overall, every expert rejected the familiar blunders, and 9 of 17 experts found the better move on Problem 1 by deliberately ruling out the familiar idea and searching elsewhere. So the strongest reading against the 'expertise trap' framing is that the trap is a general human tendency to stop at a good-enough first answer, equal in experts and novices, and that experts are better at escaping it once evidence says the first idea fails. Bilalic et al. (2008) did find strong players dropping to the level of much weaker players, but this paper found parity, not expert disadvantage.

### Argument

**Claim supported:** 

> Supports 'expertise narrows search' moderately, and more precisely than the headline suggests: the familiar answer arrives first for experts too (407 ms to first fixation), and when it is good enough, half the experts stopped there and kept staring at it. It supports the essay's angle that the trap is a good-enough answer arriving first rather than ignorance, and the idea that 'structure reopens questions': the escape condition was a signal that the first answer fails. It gives weak support to 'discussion closes questions' only by analogy (a plausible answer feels like a solved problem). It does not support the claim that knowing more makes people worse than novices.

**Side of balance:** 

> A rule that decides between them: trust expert judgement when the familiar option is clearly wrong or clearly right, but force further investigation when the first answer is merely good enough.

**Structural fix:** 

> The paper points to feedback: the effect shrank when the familiar option visibly failed. The practical translation is to create that failure signal on purpose for good-enough answers, for example requiring a named alternative outside the first idea's 'region' before a decision closes, asking someone to show why the first answer is not the best, and treating 'this looks like a pattern I know' as the point to check rather than to stop. The 9 successful experts modelled the routine explicitly: rule the familiar idea out, then look at the other side of the board. The paper itself proposes no organisational practice; these are inferences.

**Leadership action:** 

> An engineering leader would stop treating a plausible, working first proposal from the most senior person as the end of discussion. In design reviews and incident calls they would ask 'what is the best alternative that is not a variant of this?' before agreeing, especially when the first option is decent rather than obviously broken, since that is exactly where experts and juniors failed at the same rate. They would also give space to the person who is still looking elsewhere, because in this study that was what the better experts did.

### Site

**Overlap:** 

> Already cited in article_ideas.md under 'The Expertise Trap' (2027-01-01) with matching figures (17 experts, 17 novices, 8 of 17, all experts avoided blunders). Links to the Athena essay (metis as keeping the second option open) and contrasts with 'Measuring Yourself Against the Machine' and 'The Chair of Memory'. No existing essay under src/ mentions Einstellung.

### Other info

**Left out as uncertain:**

- replication_status

*Source file: results/Sheridan_and_Reingold_2013_the_limits_of_Einstellung.json*

## Ottati et al. 2015 earned dogmatism, and Calin-Jageman 2018 replication

### Source

**Source and edition:** 

> (1) Ottati, V., Price, E. D., Wilson, C., & Sumaktoyo, N. G. (2015). When self-perceptions of expertise increase closed-minded cognition: The earned dogmatism effect. Journal of Experimental Social Psychology, 61, 131-138. doi:10.1016/j.jesp.2015.08.003 (ScienceDirect pii S0022103115001006; page refused fetch, HTTP 403; abstract elided in Semantic Scholar and absent from OpenAlex and Crossref). (2) Calin-Jageman, R. J. (2018). Direct replications of Ottati et al. (2015): The earned dogmatism effect occurs only with some manipulations of expertise. Journal of Experimental Social Psychology, 78, 240-249. doi:10.1016/j.jesp.2017.12.008 (abstract read via api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.jesp.2017.12.008; ScienceDirect returned 403). (3) Ottati, V., Wilson, C., Osteen, C. M., & Distefano, Y. (2018). Experimental demonstrations of the earned dogmatism effect using a variety of optimal manipulations: Commentary and response to Calin-Jageman (2018). Journal of Experimental Social Psychology, 78, 250-258. doi:10.1016/j.jesp.2018.05.010 (abstract read via Semantic Scholar API). Secondary description of the 2015 methods: BPS Research Digest, The Psychologist, December 2015 (bps.org.uk/psychologist/digest-december-2015).

**Date:** 

> Ottati et al.: online 28 August 2015 (vol. 61, November 2015). Calin-Jageman: online 12 January 2018 (vol. 78, September 2018). Ottati et al. reply: 2018, same volume 78.

### Content

**What it says:** 

> Ottati et al. (2015) propose the Earned Dogmatism Hypothesis: social norms entitle experts to be more closed-minded than novices, so situations that make people see themselves as relatively expert lead them to a more closed-minded cognitive style. The abstract reports six experiments confirming this. From the BPS Research Digest (secondary, not checked against the paper): samples were US residents, roughly 30-60 per experiment; manipulations were (a) easy versus hard political knowledge questions with feedback (e.g. 'Who is the current President of the United States?' versus 'Who was Nixon's initial Vice-President?'), (b) an easy versus hard general trivia quiz, and (c) 'switching roles' party scenarios ('You are at a party where...' / 'John is at a party where...') in which a guest is more expert, more novice or similar to the others, with participants rating whether ignoring others' views is justified or predicting their own open-mindedness. Outcome was self-reported open-minded cognition (e.g. 'I am open to considering other political viewpoints'). Mood was measured and did not explain the effect. Ottati et al. (2018) later group the studies into two sets: 'switching roles' experiments and 'success versus failure' experiments. Calin-Jageman (2018) ran direct replications of three key experiments and pooled each with the original. What replicated: (1) the norm itself, that dogmatic behaviour is judged more appropriate for experts than novices, d = 0.45 [0.35, 0.55] across all replications and the original; (2) when participants imagine themselves as experts they predict they will be more closed-minded, d = -0.54 [-0.64, -0.44]. What did not replicate: manipulating expertise through task difficulty produced little to no change in open-minded cognition, d = 0.00 [-0.21, 0.21] for the easy/difficult recall task and d = -0.02 [-0.21, 0.17] for the easy/difficult trivia task. His conclusion: the hypothesis is well supported only for prospective manipulations that ask participants to predict their own social behaviour. Ottati et al. (2018) accept the split (switching roles replicated, success versus failure did not) and test two accounts: a 'restrictive condition' account (the effect exists only in hypothetical, projective judgments) and an 'optimal manipulation' account (it appears whenever relative expertise is manipulated strongly enough). In three new experiments they report the effect with an explicitly relative manipulation, a manipulation prompting recall of real-world situations, and a stronger success-versus-failure manipulation, and say a cross-study prediction of effect sizes favours the optimal-manipulation account.

### Evidence

**Verification status:** 

> Calin-Jageman 2018: primary opened, abstract only (Semantic Scholar API copy of the publisher abstract). Ottati et al. 2018 reply: primary opened, abstract only (Semantic Scholar API). Ottati et al. 2015: fetch refused (sciencedirect.com/science/article/abs/pii/S0022103115001006, HTTP 403); no abstract in Semantic Scholar, OpenAlex or Crossref; methods known from BPS Research Digest (secondary only). No full text of any of the three was read.

**Evidence strength:** 

> Ottati 2015: peer-reviewed experiments (six, small samples). Calin-Jageman 2018: replication (direct replications, peer-reviewed). Ottati 2018: peer-reviewed experiments plus commentary (three new studies by the original lab).

**Conflict of interest:** 

> None known. Academic psychologists (Ottati at Loyola University Chicago; Calin-Jageman at Dominican University). The 2018 reply is by the original lab defending its own effect, which is a methodological interest rather than a commercial one.

**Caveats:** 

> All outcomes are self-reported open-mindedness or ratings of hypothetical behaviour, not observed reasoning or decisions. Expertise was manipulated (felt or imagined), not measured as real skill, so the studies say nothing direct about genuine experts. Original samples were small (about 30-60 per experiment, per the BPS Digest). The parts that replicated robustly are the normative judgment and predictions about oneself in a hypothetical role, which could reflect beliefs about how experts behave more than how people actually think. Manipulations that changed how people felt in the moment (easy versus hard tasks) did not move open-mindedness in the replications. Topic was mostly political views; US online samples. The revived effect in the 2018 reply comes from the original lab only.

**Counter case:** 

> Calin-Jageman's null results for the task-difficulty manipulations are the strongest counter: making someone feel knowledgeable right now did not make them more closed-minded (d near 0 with tight intervals). What survives is a shared belief that experts are allowed to be dogmatic and a prediction people make about themselves, which may not translate to behaviour. Separately, real expertise often predicts better calibrated judgement in domains with fast feedback (e.g. the Sheridan and Reingold 2013 chess results in this research set, where every expert avoided a familiar blunder), so a felt-expertise lab effect is weak grounds for distrusting actual experts.

### Argument

**Claim supported:** 

> Supports 'discussion closes questions' moderately: the robust, replicated finding is a social norm, people judge it more acceptable for the expert in the room to dismiss other views, and expect to do so themselves when cast as expert. That is a claim about roles and permission in a group, which fits a point about how discussion defers to the expert. It supports 'expertise narrows search' only weakly: the cognitive version (feeling expert makes you closed-minded) failed direct replication for two manipulations and is disputed. Should be cited with the replication split stated, not as an established effect.

**Side of balance:** 

> For a rule that decides between them: the problem it shows is the social licence given to the expert role, which a process can counter, rather than evidence against trusting expert knowledge.

**Leadership action:** 

> Treat the title of 'the expert on this' as a role that grants permission to close questions, and design meetings so it does not: ask for alternatives before the recognised expert gives a view, make 'what evidence would change this' a standing question for whoever holds the strongest position, and avoid publicly labelling someone the authority on a topic right before a decision. When citing this research to a team, say plainly that the 'feeling expert makes you closed-minded' version did not replicate, which also models the investigative habit.

### Site

**Overlap:** 

> Already named in article_ideas.md under 'The Expertise Trap' (2027-01-01), which flags that neither paper was opened and the replication was partial. Light overlap with 'The Myth of the Heroic Developer' (deference to a single expert) and 'Cut the List Not the Criticism' (keeping challenge alive in discussion); none of the site essays cite these papers.

### Other info

**Left out as uncertain:**

- locator_and_quote
- replication_status
- structural_fix

*Source file: results/Ottati_et_al_2015_earned_dogmatism_and_CalinJageman_2018_replication.json*

## Dane 2010: cognitive entrenchment

### Source

**Source and edition:** 

> Dane, E. (2010). Reconsidering the trade-off between expertise and flexibility: A cognitive entrenchment perspective. Academy of Management Review 35(4), 579-603. doi:10.5465/AMR.2010.53502832. Versions read: the abstract as indexed by OpenAlex (https://api.openalex.org/works/doi:10.5465/amr.2010.53502832, record W2058398044) and the Crossref metadata record (https://api.crossref.org/works/10.5465/AMR.2010.53502832). The publisher page (https://journals.aom.org/doi/10.5465/amr.35.4.zok579) and the WashU profile page returned HTTP 403. The paper is closed access and no repository copy was found, so the body text and the numbered propositions were not read. The content of the propositions is taken from Trinh (2019, Frontiers in Psychology 10:2505, doi:10.3389/fpsyg.2019.02505, full text read at https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2019.02505/full).

**Date:** October 2010 (Crossref gives print issue date 1 October 2010; vol. 35, issue 4)

### Content

**What it says:** 

> A theory paper, with no data of its own. Dane starts from a body of research suggesting that as people gain domain expertise they lose flexibility in problem solving, adaptation and generating creative ideas. He names the mechanism cognitive entrenchment, defined as 'a high level of stability in one's domain schemas'. The argument, as far as it can be checked from the abstract and from Trinh's (2019) summary: as novices become experts their domain schemas grow larger, more complex, more interconnected, more detailed and more accurate, and repeated use makes those schemas stable. Stable schemas are what make experts fast and accurate, and the same stability makes it hard to step outside them when a problem needs a new framing. His central move is to deny that the trade-off is fixed. Entrenchment varies 'not only with expertise but also with one's task environment and attentional focus'. Trinh reports the two conditions Dane proposes as reducing it: working in a dynamic environment inside one's domain (one that keeps changing and so keeps forcing schema revision), and putting some attention on tasks outside one's domain. Dane concludes that the inflexibility-related limits of expertise 'can be circumvented'. Empirical follow-ups found: (1) Trinh (2019), the closest direct test. A cross-sectional multi-source survey at a US health services organisation, 57 participants kept (of 83) with 118 colleague raters. Self-rated expertise had a small negative total effect on learning flexibility (b = -0.07, p < .05) but a positive effect on self-rated adaptability (b = 0.36) and other-rated expertise a strong positive effect on other-rated adaptability (b = 0.80). Performance goal orientation carried a weak negative indirect effect that held only at average or low learning goal orientation, and humility moderated it (low-humility experts negative, high-humility positive). The author calls the study exploratory and all hypotheses partly supported, and states that 'no study to date has empirically tested these two propositions, nor quantified cognitive entrenchment in organizations'. It does not test Dane's two conditions either. (2) Dane, Rockmann and Pratt (2012, OBHDP 119(2), 187-194, abstract-level summary only), two lab studies (basketball shots; spotting counterfeit designer handbags) finding that intuition beats analysis more clearly at high expertise on non-decomposable tasks. That shows the upside of stable expert schemas, not entrenchment. (3) Dane, Baer, Pratt and Oldham (2011, Psychology of Aesthetics, Creativity, and the Arts 5(1), 3-12, summary only), an idea-generation study suggesting people gain creativity from switching away from their habitual thinking style, related to the 'step off the beaten path' remedy. (4) Conceptual or qualitative uses: Crilly (2017, interviews with technology entrepreneurs and advisors on fixation and pivoting), Brady (2013, forensic structural engineering, arguing design expertise entrenches investigators and the scientific method is the corrective), Sandholtz and colleagues (2019, Organization Science, 'jurisdictional entrenchment' of HR professionals), and Phan and Ngu (2021, Frontiers in Psychology) who argue entrenchment can be beneficial because it lowers cognitive load. OpenAlex counts 842 citing works (Crossref 239), but I found no study that measures entrenchment directly and tests the dynamic-environment or outside-focus conditions.

### Evidence

**Verification status:** 

> Primary opened, abstract only (via OpenAlex index and Crossref metadata). Full text not read: fetch refused (HTTP 403) at https://journals.aom.org/doi/10.5465/amr.35.4.zok579 and https://profiles.wustl.edu/en/publications/reconsidering-the-trade-off-between-expertise-and-flexibility-a-c/; OpenAlex reports no open-access copy. Proposition content rests on Trinh (2019), full text read.

**Evidence strength:** 

> Theory paper (peer-reviewed conceptual article in Academy of Management Review). Its empirical base is the prior literature it reviews, not new data. The nearest direct empirical follow-up (Trinh 2019) is a small cross-sectional survey.

**Replication status:** 

> Not applicable in the usual sense, since the paper makes propositions rather than reporting results. No direct test of the two moderating conditions (dynamic task environment, outside-domain attentional focus) was found; Trinh (2019) says explicitly that none existed up to 2019, and my OpenAlex search of citing works to 2026 found none that measures entrenchment and tests those conditions. Disputes: Phan and Ngu (2021, Frontiers in Psychology, doi:10.3389/fpsyg.2021.662898 and 10.3389/fpsyg.2021.666274) argue entrenchment can be adaptive because it lowers cognitive load; Dane, Rockmann and Pratt (2012) show the benefit side of expert schemas on non-decomposable tasks. Supporting evidence for the underlying mechanism comes from outside this paper, e.g. the Einstellung studies (Bilalic, McLeod and Gobet 2008; Sheridan and Reingold 2013, which found the trap only when the familiar solution was good but not best).

**Counter case:** 

> Stable schemas are what expertise is. Dane, Rockmann and Pratt (2012) found expert intuition outperforms analysis on non-decomposable tasks, and Phan and Ngu (2021) argue that entrenchment saves cognitive effort and supports optimal performance. Sheridan and Reingold (2013) found experts reliably avoided a familiar move when it was an outright blunder; the trap showed only when the familiar answer was good but not the best. Trinh's (2019) data found expertise positively related to adaptability as rated by colleagues. Read together, the evidence says expertise mostly helps, and entrenchment is a narrower failure that bites when the environment has shifted or a good-enough answer arrives first. An essay that presents expertise as generally making people inflexible would overstate Dane, whose own conclusion is that the limitation can be avoided.

### Argument

**Claim supported:** 

> Supports 'expertise narrows search' moderately, as the standard conceptual statement of the mechanism (stable domain schemas), though the empirical weight comes from other studies. Supports 'structure reopens them' moderately in spirit: Dane's whole point is that entrenchment depends on conditions that can be arranged (task environment, attentional focus), not on the expert's character. This fits the essay's line that the fix is structural rather than a call for humility. Weak and indirect on 'investigation and speed can coexist': his claim that the expertise-flexibility trade-off is not inevitable is a theoretical parallel, not evidence. Says nothing directly about 'discussion closes questions', since it is about individual cognition.

**Side of balance:** 

> A rule that decides between them: keep trusting expert schemas, but expect them to fail when the environment is stable and attention stays inside the domain, and change those conditions rather than the expert.

**Leadership action:** 

> Stop treating a senior engineer's inflexibility as a personality trait and look at the conditions around them. If your most expert people have owned the same stable system for years, expect their first answer to be fast and usually right, and expect it to miss when something about the system has changed. Build in variety: time on neighbouring systems, exposure to other teams' incidents, and problems framed from outside their specialty. On decisions where the environment may have moved (new load patterns, new tooling, a post-incident review), ask explicitly what has changed since the expert's model formed, rather than asking them to be more humble.

### Site

**Overlap:** 

> Fits the 'The Expertise Trap' entry in article_ideas.md (2027-01-01), which uses Einstellung and earned dogmatism but does not yet cite Dane; Dane supplies the named mechanism and the 'conditions, not character' argument that matches the idea's structural angle. Touches The Chair of Memory (expert knowledge held in stable, tacit schemas) and Athena (metis as keeping the second option open). Little overlap with Measuring Yourself Against the Machine, The Myth of the Heroic Developer or Cut the List Not the Criticism beyond the general theme of expert judgement.

### Other info

**Left out as uncertain:**

- caveats
- conflict_of_interest
- locator_and_quote
- structural_fix

*Source file: results/Dane_2010_cognitive_entrenchment.json*

## Dawson and de Meza 2026: Dunning-Kruger as artefact and expert overconfidence

### Source

**Source and edition:** 

> Dawson, C., & de Meza, D. (2026). Talking the talk, not walking the walk: The coevolution of overconfidence and loss aversion. Psychological Review. Advance online publication (no volume or pages yet). doi:10.1037/rev0000644. Two authors only, so cite as 'Dawson and de Meza', not 'et al.'. Version read: published version of record, CC BY 4.0, at LSE Research Online, https://researchonline.lse.ac.uk/id/eprint/138659/1/2028-00629-001.pdf (article pages 1 to 15 plus references). Also read: Supplemental Material B, which holds the Dunning-Kruger argument, linked from https://doi.org/10.1037/rev0000644.supp; and the University of Bath release of 27 July 2026, https://www.bath.ac.uk/announcements/new-research-turns-the-dunning-kruger-effect-on-its-head-rethinking-the-confident-incompetent/.

**Date:** Published online 20 July 2026. Press release 27 July 2026.

### Content

**What it says:** 

> The paper is mainly an evolutionary signalling theory, not a study of Dunning-Kruger. It argues that overconfidence evolved because it is a credible signal of ability: acting on inflated self-belief costs the able less, and being thought able benefits them more. Loss aversion evolves alongside it as a hidden brake on the bad decisions. Dunning-Kruger does not appear in the abstract. In the main text it gets one footnote (note 14, p. 9), which points to Supplemental Material B.
> 
> Data: no new data were collected. The authors reanalyse Jansen, Rafferty and Griffiths (2021): about 4,000 Mechanical Turk workers in each of two studies, who answered 20 multiple-choice questions in grammar or logic and then guessed their own score, with no reward for an accurate guess. (Jansen et al. analysed 3,515 and 3,543 after exclusions.) Mean score against mean guess: grammar 10.17 (SD 3.40) against 12.49 (SD 3.91); logic 9.45 (SD 3.59) against 10.86 (SD 4.05). 25.35% (grammar) and 35.42% (logic) UNDERestimated their score.
> 
> The artefact argument (Supplement B): (1) a test score is a noisy measure of ability, so regressing self-estimate on score flattens the slope and produces a Dunning-Kruger-like pattern; (2) an ordinary regression gives a different line depending on which variable is predicted from which, and the classic analysis uses only one direction.
> 
> The reversal: regressing score on self-estimate gives slopes of 0.25 (grammar) and 0.18 (logic), which the authors invert (1/slope above 1) and treat as an upper bound. A symmetric (reduced major axis) regression, which treats the two directions as equally legitimate, gives slopes of 1.15 (grammar) and 1.13 (logic). A slope above 1 means the gap between guess and score widens as score rises, hence 'the most competent are the most overconfident'.
> 
> What the same supplement concedes: correcting only for an unreliable test does not remove the classic pattern. Even at an assumed reliability of 0.5 the low scorers still overestimate most ('the qualitative pattern persists'). The reversal comes from the choice of regression method and the assumption about where the error sits.

**Locator and quote:** 

> Supplemental Material B, conclusion: "To conclude, if b-on-a is as legitimate as a-on-b, the 'best estimate' is that the most competent are the most overconfident." (b is the self-estimate, a is the test score. Note the 'if'.) Supplemental Material B, on correcting for test unreliability: "As reliability declines (e.g., r = 0.5), the corrected slope estimates approach unity, but the qualitative pattern persists." Main text p. 10: "the symmetric regression slopes for the grammar and logic tasks are both above unity—1.15 and 1.13, respectively. Overall, the evidence is consistent with the necessary conditions of the signaling model." Main text, Remark 1, p. 6: "Overconfidence, whether measured by b − a or b/a, may not monotonically increase in a." The press release is much firmer (Dawson): "overconfidence is a universal human trait, but it is the most capable among us who exhibit it the most."

### Evidence

**Verification status:** 

> Primary opened: full text of the version of record (LSE repository) and Supplemental Material B. Not opened: Supplemental Material A (formal proofs; my download returned an HTML page instead of the PDF) and the authors' analysis script (api.osf.io and osf.io returned 403). The publisher's PDF at psycnet.apa.org served a bot-check page. The regressions were not rerun on raw data; the slope arithmetic was checked from the published means and SDs.

**Evidence strength:** 

> Peer-reviewed theory paper with a secondary reanalysis of one public dataset. Not preregistered (stated by the authors). Not an experiment on experts.

**Conflict of interest:** 

> Authors declare none, and no specific grant funding. Open access paid by the University of Bath. No related product or consultancy found in the paper.

**Caveats:** 

> 1. No experts were studied. 'Most able' means people scoring high on a 20-question grammar or logic quiz on Mechanical Turk. It says nothing directly about experienced engineers, professional expertise, or learning more over time.
> 
> 2. The reversal depends on the method. My own check, not a criticism found in print: a reduced major axis slope is by construction the SD of the guesses divided by the SD of the scores (3.91/3.40 = 1.15; 4.05/3.59 = 1.13), exactly the published slopes. Its size does not depend on how well guesses track scores; a simulation with unrelated guesses and scores gives the same 1.15. So 'slope above 1' says that guesses are more spread out than scores. It does not by itself show that able people overrate themselves more.
> 
> 3. Guesses barely tracked scores: the published figures imply correlations of about 0.29 (grammar) and 0.20 (logic). The conventional slopes they imply are about 0.33 and 0.23. For test error alone to reverse the pattern, the quizzes would need reliability below roughly those values, lower than the 0.39 and 0.55 the authors cite as examples of poor and moderate reliability.
> 
> 4. Guesses were not rewarded for accuracy, and the study was a one-off quiz with no decision attached.
> 
> 5. The theory does not require the top people to be the most overconfident: Remark 1 says the relation need not be steadily rising, and in the worked example (Table 1) only the middle type is overconfident and the most able type is realistic.
> 
> 6. The evolutionary story is not tested directly; the authors acknowledge the 'Just-So' objection and call the evidence 'consistent with the necessary conditions'.
> 
> 7. The press release's 'thousands of participants across massive replication datasets' is mainly one paper's two online studies.

**Counter case:** 

> The strongest argument against using it is in its own supplement: allow for a badly unreliable test and the classic pattern shrinks but remains. The team that gathered the data concluded that low performers really are less able to tell when they are wrong. A sceptic can accept that much of the Dunning-Kruger graph is regression to the mean without accepting that experts are the worst offenders. The paper also argues against the essay's drift on a second front: it treats overconfidence as useful, because confident self-belief, though exaggerated, still carries real information about ability, and it says that trying to eliminate overconfidence and loss aversion in an organisation 'may be misguided' (p. 15).

### Argument

**Claim supported:** 

> Weak support for 'knowing more makes people worse at seeing what they don't know'. It supports only the narrower point that competence is not shown to protect against overconfidence: average guesses were above average scores, and the picture of error belonging to the unskilled is statistically shaky. It does not test whether expertise narrows search (Dane, and the Einstellung studies, address that). It gives moderate theoretical support for a point about discussion: listeners rationally treat confidence as evidence of ability even though it is exaggerated, so a confident voice can settle a question beyond what it deserves. Does it contradict Dunning-Kruger? It disputes the usual reading (least able, most overconfident), but it does not prove the opposite. Safe wording: 'A 2026 paper argues that the famous graph is largely a statistical artefact, and that the ablest may be the most overconfident. The first half has wide support. The second depends on how you draw the line.'

**Side of balance:** 

> Mixed. Argues for giving confident, able people some weight (confidence carries signal), and for checking the size of their claims (it is inflated). Best used for a rule that decides between discussion and investigation.

**Structural fix:** 

> The paper tests no workplace practice. What it offers is the idea that talk and action can be separated: overconfidence does its work at the persuasion stage, and caution belongs at the decision stage. It cites mixed evidence (p. 13) that accountability and real stakes can temper inflated beliefs in some settings but appear less effective in persuasion or advocacy. An inference for the essay, not a finding: let people argue confidently, then require a written prediction, a stated downside and a cheap test before committing.

**Leadership action:** 

> Do not use Dunning-Kruger to sort the team into confident novices and reliable experts. Apply the same check to everyone's estimates, senior people included. Keep score of predictions against outcomes, and compare each person over many calls, since one result mixes skill with luck (the paper's own statistical point). Take a strong engineer's confidence as a reason to look at their option first, not as a reason to skip looking. These are inferences from the paper, not recommendations it makes.

### Site

**Overlap:** 

> Already named in the 'Expertise Trap' entry in article_ideas.md (1 January 2027), from the press release only. Corrections from reading the paper: there are two authors, not 'Dawson, de Meza and colleagues'; the Dunning-Kruger material is a supplement to a theory paper on overconfidence and loss aversion; and 'high-ability people tend to be the most overconfident' is conditional on method. Light overlap with 'Measuring Yourself Against the Machine' (self-assessment). No essay in src/content mentions Dunning-Kruger. Supports the existing note not to lead with it.

### Other info

**Left out as uncertain:**

- replication_status

*Source file: results/Dawson_and_de_Meza_2026_DunningKruger_as_artefact_and_expert_overconfidence.json*

## Curse of knowledge: Camerer, Loewenstein and Weber 1989; Hinds 1999

### Source

**Source and edition:** 

> (1) Camerer, C., Loewenstein, G., & Weber, M. (1989). The Curse of Knowledge in Economic Settings: An Experimental Analysis. Journal of Political Economy, 97(5), 1232-1254. Version read: full published article, https://www.cmu.edu/dietrich/sds/docs/loewenstein/CurseknowledgeEconSet.pdf (hosted on Loewenstein's university site). (2) Hinds, P. J. (1999). The curse of expertise: The effects of expertise and debiasing methods on prediction of novice performance. Journal of Experimental Psychology: Applied, 5(2), 205-221. doi:10.1037/1076-898X.5.2.205. Version read: abstract only, via the OpenAlex record. Companion: Hinds, P. J., Patterson, M., & Pfeffer, J. (2001). Bothered by abstraction: The effect of expertise on knowledge transfer and subsequent novice performance. Journal of Applied Psychology, 86(6), 1232-1243. doi:10.1037/0021-9010.86.6.1232. Abstract only, via OpenAlex.

**Date:** Camerer et al.: October 1989. Hinds: June 1999. Hinds, Patterson and Pfeffer: 2001.

### Content

**What it says:** 

> CAMERER, LOEWENSTEIN AND WEBER (full text). The paper names the 'curse of knowledge' in print and credits the term to Robin Hogarth (p. 1233, note 1). Better-informed people cannot ignore what they know when predicting what less-informed people will think. Design: 51 Wharton students saw company reports up to 1979 and predicted 1980 earnings for eight real companies. Other subjects saw the same reports WITH the actual 1980 earnings filled in and had to guess the first group's average prediction, for money. They did this either in a market (two experiments, nine Wharton students each, trading assets whose payout was the first group's prediction) or alone (Chicago MBA students: 19 with incentives only, 13 with incentives plus feedback after each guess). Result: estimates were pulled towards the real outcome. Payment for accuracy plus feedback did no better than payment alone. Judgments made after market trading showed about half as much bias; the difference was significant at 5 percent for three of eight companies. The suggested reason is that less biased traders roughly knew who they were (predicted and actual ranks on judgment earnings correlated .58 and .78) and acted slightly more often, an effect the authors call small. This is about INFORMATION handed to students minutes earlier, not about expertise. HINDS (abstract). Study 1: experts, intermediate users and novices predicted how long novices would take on a complex task. Study 2: expertise was manipulated experimentally. In both, people with more expertise were worse predictors and were resistant to debiasing techniques; intermediates may be more accurate than experts. Figures reported by a secondary source that quotes the full text (Management Craft, an AI-agent-written page) and NOT checked against the paper: learning a mobile handset took novices 31.5 minutes on average, against predictions of 12.86 by experts (salespeople), 20.09 by intermediate users (customers) and 15.71 by the novices themselves; Study 2 used a 39-piece LEGO model; the debiasing prompts were recalling one's own first attempt or reading a list of problems novices hit; with prompts intermediates improved by 20% and experts got 2% worse. Sian Beilock's 2011 Psychology Today account independently gives the phone task, about 30 minutes actual and under 13 predicted by sales staff, and customers as the best predictors. HINDS, PATTERSON AND PFEFFER (abstract). On an electronic circuit-wiring task, experts instructing novices used more abstract and fewer concrete statements than beginners did. Novices taught by beginners did better on that task and reported fewer problems with the instructions, but novices taught by experts did better on a DIFFERENT task in the same domain.

**Locator and quote:** 

> Camerer et al., abstract, p. 1232: "Better-informed agents are unable to ignore private information even when it is in their interest to do so; more information is not always better." Same abstract: "market forces reduce the curse by approximately 50 percent but do not eliminate it." P. 1241: "feedback apparently did not reduce bias." Conclusion, p. 1247, the most useful line for the essay (an argument, not something the experiment measured): "The curse of knowledge makes personal expertise seem more widely shared than it is, making it difficult for people to convey their expertise to others and reducing the apparent need (from the perspective of the better-informed individual) for such a transfer of knowledge." Hinds 1999, abstract: "those with more expertise were worse predictors of novice performance times and were resistant to debiasing techniques intended to reduce underestimation." Hinds et al. 2001, abstract: "beginner-instructed novices performed better than expert-instructed novices and reported fewer problems with the instructions when performing the same task."

### Evidence

**Verification status:** 

> Camerer et al. 1989: primary opened, full text. Hinds 1999: primary opened, abstract only (closed access; academia.edu and semanticscholar.org refused with 403, both former Stanford copies are gone: https://stanford.edu/~phinds/PDFs/Curse-of-Expertise-Hinds99.pdf returns 404 and the Stanford WTO copy is replaced by a site-migration notice; an Internet Archive fetch failed). Hinds et al. 2001: abstract only. Study details and minute figures for Hinds 1999: secondary only. Ryskin and Brown-Schmidt 2014 and Tullis and Feder 2023: opened on PubMed Central, read in part.

**Evidence strength:** 

> Peer-reviewed experiments in both cases. Camerer et al. is a small laboratory market study with cash incentives; Hinds combines a comparison of existing user groups (Study 1) with an experimental manipulation of expertise (Study 2).

**Replication status:** 

> The general effect has wide support, with a dispute over size in one paradigm. No direct replication of Camerer et al.'s market design or of Hinds 1999 was found; conyso.com reports the same null result for Hinds after searching citing papers and the FORRT database (checked September 2026). Conceptual support: Tullis and Feder (2023), The 'curse of knowledge' when predicting others' knowledge, Memory & Cognition, doi:10.3758/s13421-022-01382-3, four experiments: when people had to answer a trivia question before estimating how many novices would know it, studying the facts made the estimates worse. They blame missing cues about what others know, not over-reliance on one's own experience, and cutting that reliance did not help. Dispute: Ryskin and Brown-Schmidt (2014), Do Adults Show a Curse of Knowledge in False-Belief Reasoning?, PLoS ONE, https://pmc.ncbi.nlm.nih.gov/articles/PMC3965426/, ran seven larger experiments on Birch and Bloom's (2007) false-belief task. Their first failed to replicate it, and the combined knowledge effect was d = 0.20 against an original .469. They say its impact on real-life perspective-taking 'may need to be reevaluated'. That is a different task from either item here, so it limits the general label, not Hinds directly.

**Conflict of interest:** 

> None apparent for either paper. All authors were university academics; Camerer et al. acknowledge the Wharton Risk and Decision Processes Center, NSF, the Sloan and Russell Sage Foundations, the IBM Faculty Research Fund and the Deutsche Forschungsgemeinschaft. Hinds's funding statement was not seen.

**Caveats:** 

> Neither paper tests team discussion or software work. Camerer et al. studied students given one extra fact, so it shows an effect of information, not of years of expertise, and only eight companies. Its market-versus-individual comparison used different student bodies and different pay per judgment, not random assignment, so the 'half' is an estimate. Hinds measured predicted time, not quality of explanation. Groups in Study 1 were existing salespeople, customers and novices, who may differ in more than expertise. On the secondary figures everyone underestimated, novices included (15.71 against 31.5 minutes), so experts were not uniquely wrong. 'Debiasing failed' is accurate for experts facing the two prompts tried, but should not be widened to 'nothing works'. Do not print the minute figures, the LEGO detail or the 20% and 2% changes as read from Hinds unless the full text is obtained. The popular claim that the curse makes experts poor explainers rests better on Hinds et al. 2001 than on either 1989 or 1999.

**Counter case:** 

> Hinds, Patterson and Pfeffer 2001 is the strongest counterweight and comes from the same lead author: novices taught by experts transferred better to a different task in the same domain. Expert abstraction costs something now and pays later, so replacing experts with near-peers is not a free win. The 1999 abstract also does not say that ignorance helps: the best predictors were in the middle, with some experience. Knowledge is still what makes the judgment possible. Ryskin and Brown-Schmidt's smaller effect warns against treating the curse as large in everyday conversation. Camerer et al. note that the curse can even improve outcomes in markets, because informed sellers price as if buyers knew what they know.

### Argument

**Claim supported:** 

> Strong support for a narrow claim: knowing more can make people worse at judging what others do not know, and being paid, corrected or reminded does not reliably fix it. Moderate, inferred support for 'discussion closes questions': if an expert believes the context is already shared, nobody is prompted to state it, and silence looks like agreement (the p. 1247 argument; not measured). Little support for 'expertise narrows search'. It does NOT show experts are blind to their own ignorance. The trap here is a blind spot about other people's gaps, and the essay should keep it separate from Atir et al. (own gaps) and Einstellung (search). Regarding the Dunning-Kruger question: no contradiction, since this concerns estimating others' performance, not one's own ability.

**Side of balance:** 

> For a rule that decides between them: trust the expert on the substance, but measure, rather than ask the expert, how hard it will be or how clear it is to others.

**Structural fix:** 

> Partly from the sources: (a) include someone with intermediate experience when predicting how long newcomers will need (Hinds 1999 abstract); (b) have recent learners give the concrete how-to and experts the underlying principles (Hinds et al. 2001, both halves of the result); (c) do not rely on incentives, after-the-fact feedback or a reminder to think like a beginner. Camerer et al.'s halving came from a structure in which independent judgments were acted on by several people and the less biased acted a little more often. Our inference, not tested in these papers: observe a newcomer doing the task, and have the listener restate the explanation before a discussion closes.

**Leadership action:** 

> Do not let the most senior engineer alone estimate work or onboarding time for people who do not know the system. Collect estimates separately, include someone who learned it in the last year, then compare with a timed real attempt. Test a runbook or design document by watching someone unfamiliar use it, rather than asking its author whether it is clear. Pair a recent learner (steps) with the expert (principles) for handovers. In a design discussion, treat 'everyone knows that' as a cue to write the assumption down. These are applications to engineering, not findings from it.

### Site

**Overlap:** 

> No existing essay or article_ideas.md entry names the curse of knowledge, Camerer or Hinds (searched). Closest: 'The Learning Stopped After Onboarding' (teach-backs, people explaining changes, expert-curated code tours), 'The First Rung' (cites the expertise reversal effect, guidance that helps novices can hinder experts) and 'The Myth of the Heroic Developer' (one person's expertise must become something the team can do). Lighter: 'The Chair of Memory' (codifying what experts know). 'Measuring Yourself Against the Machine' is about self-assessment, which this item is not. Belongs to the 'Expertise Trap' entry of 2027-01-01 as a new strand.

*Source file: results/Curse_of_knowledge_Camerer_Loewenstein_and_Weber_1989_Hinds_1999.json*

## Tetlock: expert political judgment and superforecasters

### Source

**Source and edition:** 

> (1) Tetlock, P. E. (2005). Expert Political Judgment: How Good Is It? How Can We Know? Princeton University Press. Only the publisher's Chapter 1 PDF was read (pp. 1-24): https://assets.press.princeton.edu/chapters/s11152.pdf (same chapter also at s7959.pdf). (2) Mellers, B., Ungar, L., Baron, J., et al., & Tetlock, P. E. (2014). Psychological Strategies for Winning a Geopolitical Forecasting Tournament. Psychological Science, 25(5), 1106-1115. doi:10.1177/0956797614524255. OnlineFirst full text (numbered 1-10) from eScholarship: https://escholarship.org/uc/item/4rg4n9vr. (3) Mellers, B., Stone, E., Atanasov, P., et al., & Tetlock, P. (2015). The Psychology of Intelligence Analysis: Drivers of Prediction Accuracy in World Politics. Journal of Experimental Psychology: Applied, 21(1), 1-14. doi:10.1037/xap0000040. Main sections read: https://faculty.wharton.upenn.edu/wp-content/uploads/2015/07/2015---the-psychology-of-intelligence-analysis.pdf. (4) Mellers, B., Stone, E., Murray, T., et al., & Tetlock, P. (2015). Identifying and Cultivating Superforecasters as a Method of Improving Probabilistic Predictions. Perspectives on Psychological Science, 10(3), 267-281. doi:10.1177/1745691615577794 (abstract only). Note: this is the 2015 superforecaster paper and it is in Perspectives on Psychological Science, not Psychological Science. (5) Tetlock, P. E., & Gardner, D. (2015). Superforecasting: The Art and Science of Prediction. Crown. Not opened.

**Date:** 

> Book 2005 (forecasts gathered from the 1980s to 2003). Mellers et al. 2014 (received 11 June 2013, accepted 24 January 2014, print May 2014). Both Mellers et al. papers 2015. Tetlock and Gardner 2015.

### Content

**What it says:** 

> EXPERT POLITICAL JUDGMENT (2005). Tetlock asked 284 people who made a living commenting or advising on political and economic trends for probabilities on future events, mostly in a three-outcome format, and scored calibration and discrimination (sample and format from Menand's New Yorker review). Chapter 1, read directly, says that against dilettantes, chance ('dart-throwing chimps') and simple extrapolation algorithms there were 'few signs' that expertise improved either score. What experts thought predicted accuracy poorly; how they thought predicted it consistently. Foxes (many small ideas, self-critical, tolerant of contradiction) edged out hedgehogs (one big idea extended everywhere), and their clearest wins were in long-term forecasts INSIDE their own specialism. Well-informed hedgehogs in particular built up excessive enthusiasm for their predictions. Menand reports the key interaction from later chapters: hedgehogs did worse in areas they specialised in, while foxes got a modest benefit from expertise; of outcomes called impossible or nearly so, about 20% happened for hedgehogs and 10% for foxes. So the finding is not that knowledge hurts. It is that knowledge hurt people who used it to defend one idea. Experts were also slow to update, blamed bad luck or timing, and misremembered their forecasts as better than they were. GOOD JUDGMENT PROJECT, Mellers et al. 2014. A two-year IARPA-sponsored tournament with 199 questions and random assignment to training and group conditions. Year 1 began with 2,246 participants (1,593 survey forecasters, 653 market traders) and Year 2 with 1,648. Entry needed a bachelor's degree; 64% had some postgraduate training, 83% were male, 76% US citizens. A probability-training module of about 45 minutes improved standardised Brier scores in both years (Year 1 training effect F(2,1586) = 14.29; Year 2 F(1,882) = 19.12; both p < .001). Interacting teams beat lone forecasters who saw the crowd's numbers, who in turn beat isolated forecasters (Year 1 F(2,1586) = 60.68; Year 2 F(1,882) = 62.76). Teams were trained to keep high standards of evidence, explain forecasts and offer constructive critiques, and members who commented more were more accurate (r = -.19 and -.22 with Brier score, where lower is better). The top 2% (60 people, five teams of 12) did not regress in Year 2, answered more questions and made 7.8 forecasts per question against 1.6 for regular teams. Mean Brier scores for first-week forecasts in Year 2: superforecasters 0.25, trained teams 0.40, untrained individuals 0.46; in the last week 0.07, 0.16 and 0.26. MELLERS ET AL. 2015 (JEP: Applied), 743 participants and more than 150,000 forecasts. Strongest correlate of accuracy was how often people updated (r = -.49), then deliberation time (-.30) and team membership (-.30), inductive reasoning on Raven's (-.23), political knowledge (-.18 and -.20), training (-.17) and actively open-minded thinking (-.10). In this study MORE knowledge went with BETTER forecasts. The one-item self-rated hedgehog-fox scale did not reach significance (r = .09, in the expected direction). MELLERS ET AL. 2015 (Perspectives, abstract): superforecasters are 'partly discovered and partly created', explained by ability and style, task skills, motivation and enriched environments.

### Evidence

**Verification status:** 

> Mixed. Tetlock 2005: primary, book excerpt only (Chapter 1, pp. 1-24); chapters 2 and 3, where the fame and expertise results sit, were not opened, and those details come from Menand's review in the New Yorker (read in full text) and Metaxas and Leigh 2013. Mellers et al. 2014: primary, full text minus supplement. Mellers et al. 2015 JEP: Applied: primary, main sections and tables. Mellers et al. 2015 Perspectives: abstract only (Europe PMC); the journal page https://www.psychologicalscience.org/journals/perspectives/1745691615577794/ returned 403. Tetlock and Gardner 2015: not opened, do not cite for specifics. Also refused: Chronicle profile (403), Wall Street Journal 'Numbers Guy' piece (401), Wharton podcast page (403).

**Evidence strength:** 

> Expert Political Judgment: long-running observational study published as a university press book. Mellers et al. 2014: peer-reviewed randomised field experiment for training and teaming; the superforecaster condition was selected, not randomised. Mellers et al. 2015 (JEP: Applied): peer-reviewed correlational and mediation analysis of the same tournament. Superforecasting: trade book by the study leader.

**Caveats:** 

> Geopolitical forecasting over weeks to years is not software engineering: feedback is slow, causes are tangled, and questions were written to be hard. Engineers usually get faster feedback, which is where expertise tends to pay. 'Experts' in the 2005 book were compared with 'dilettantes' who were mostly other experts forecasting outside their field, not with the public; Tetlock told the Wall Street Journal that Berkeley undergraduates given short briefings did worst of all, below the worst hedgehogs (quoted in Drezner, Foreign Policy, 6 January 2006). So the book does not say anyone can do the expert's job. Good Judgment Project forecasters were educated, self-selected volunteers, above average in intelligence and political knowledge. Superforecaster teams combined selection, a title, peers and much more effort, so their edge cannot be credited to teamwork alone. Random assignment covers training and teaming, not open-mindedness or updating, which are correlational. The teams got coaching on evidence and critique, so the result is about trained, scored teams and not about ordinary meetings. Forecast counts vary by source: Menand gives 82,361 forecasts, Metaxas and Leigh give 27,450 judgments about the future, probably because each question had three outcome probabilities (my inference).

**Counter case:** 

> Three arguments. (1) Selection of questions: Bryan Caplan (EconLog, 26 December 2005) points out that Tetlock excluded questions experts would call dumb, so the book shows overconfidence on contested questions, not on the settled core of a field: "this does not show that experts are overconfident about their core findings." (2) Knowledge helps in the follow-up data: in Mellers et al. 2015 political knowledge predicted better accuracy even after training and teamwork were controlled, and Moore et al. 2017 (p. 3558) found self-rated expertise 'not strongly related to calibration, accuracy, or Brier score', meaning it did no reliable harm either. (3) Expertise wins where causes are regular: proliferation specialists had an AUC of 0.97 at 25 years against 0.89 for generalists (Tetlock et al., commentary, Futures & Foresight Science 2024, e173). Tetlock's own chapter 1 adds that foxes can be too open, giving credit to too many stories.

### Argument

**Claim supported:** 

> Expertise narrows search: moderate support, and conditional. The evidence fits 'deep knowledge in service of one big idea makes people overconfident', not 'knowing more makes people worse'. Discussion closes questions: this item argues AGAINST it as a general claim, since randomised teams that discussed rationales beat people working alone. Structure reopens questions: strong support, because those teams were trained in critique, gave numbers, updated often and were scored. Investigation and speed can coexist: modest support, from the 45-minute training that paid off over a whole tournament year and from frequent small updates being the strongest correlate of accuracy.

**Side of balance:** 

> For a rule that decides between them. Discussion is worth having when claims are explicit, scored and revisited; expert judgement earns more trust where causes are regular and feedback is clear, and less on contested, slow-feedback questions.

**Structural fix:** 

> Practices that map onto what was tested: (a) write the prediction as a probability with a date before discussing it, so it can be scored; (b) have people record an estimate alone, then share reasons, and discuss evidence rather than positions (the tournament tested sharing and critique; recording alone first is an extrapolation); (c) train the group briefly in base rates, averaging estimates and constructive critique; (d) revisit open predictions on a schedule, since updating was the strongest correlate of accuracy; (e) keep score visibly at team level. Chapter 4 of the book, as summarised in chapter 1, explains why the written record matters: experts rewrote their bets afterwards.

**Leadership action:** 

> Before a significant technical decision, ask the senior engineer for a number and a date ('80% that this migration finishes by March, and here is what would move me to 50%'), record it, and put it back on the agenda monthly. Score the past year's predictions as a team. Do not read confidence, seniority or how often someone is asked as a sign of accuracy, and do not replace the expert with a novice either: in this evidence knowledge helps when it comes with updating. Give extra weight to the specialist on problems with regular causes and quick feedback, and ask for outside estimates on novel or contested ones.

### Site

**Overlap:** 

> No existing essay or article_ideas.md entry names Tetlock, Good Judgment or superforecasting (searched). It would add to 'The Expertise Trap' entry (2027-01-01). Light contact with 'Measuring Yourself Against the Machine', which uses developers' wrong forecasts of AI speed-up (24% predicted saving, 19% slowdown), and with 'Cut the List, Not the Criticism' on keeping critique. Fox versus hedgehog echoes Athena's metis, keeping a second option open. Distinct from 'The Chair of Memory' and 'The Myth of the Heroic Developer', though fame outrunning accuracy is near the latter's theme.

### Other info

**Left out as uncertain:**

- conflict_of_interest
- fame_finding
- locator_and_quote
- replication_status

*Source file: results/Tetlock_expert_political_judgment_and_superforecasters.json*

## Intellectual humility research

### Source

**Source and edition:** 

> (1) Leary, M. R., Diebels, K. J., Davisson, E. K., Jongman-Sereno, K. P., Isherwood, J. C., Raimi, K. T., Deffler, S. A., & Hoyle, R. H. (2017). Cognitive and Interpersonal Features of Intellectual Humility. Personality and Social Psychology Bulletin, 43(6), 793-813. doi:10.1177/0146167217697695. Abstract read via Europe PMC and OpenAlex. (2) Porter, T., & Schumann, K. (2018). Intellectual humility and openness to the opposing view. Self and Identity, 17(2), 139-162. doi:10.1080/15298868.2017.1361861. Abstract read via OpenAlex. (3) Porter, T., Elnakouri, A., Meyers, E. A., Shibayama, T., Jayawickreme, E., & Grossmann, I. (2022). Predictors and consequences of intellectual humility. Nature Reviews Psychology, 1(9), 524-536. doi:10.1038/s44159-022-00081-9. Read at https://pmc.ncbi.nlm.nih.gov/articles/PMC9244574/. On credibility: (4) Koetke, J., Schumann, K., Bowes, S. M., & Vaupotic, N. (2025). The effect of seeing scientists as intellectually humble on trust in scientists and their research. Nature Human Behaviour, 9(2). doi:10.1038/s41562-024-02060-x. Read at https://gwern.net/doc/science/2024-koetke.pdf. (5) Alzahawi, S., & Flynn, F. J. (2025). Does expressing uncertainty help or harm leaders? The Leadership Quarterly, 36(5), 101880. doi:10.1016/j.leaqua.2025.101880. Abstract read at https://www.gsb.stanford.edu/faculty-research/publications/does-expressing-uncertainty-help-or-harm-leaders. (6) Lohre, E., & Teigen, K. H. (2024). When leaders disclose uncertainty. Quarterly Journal of Experimental Psychology, 77(6), 1221-1237. doi:10.1177/17470218231204350. Abstract read via OpenAlex.

**Date:** 

> Leary et al.: online 17 March 2017, print June 2017. Porter and Schumann: online 9 August 2017, print 2018. Porter et al.: 27 June 2022. Koetke et al.: accepted 10 October 2024, journal issue February 2025. Lohre and Teigen: online 31 October 2023. Alzahawi and Flynn: listed April 2025, issue September 2025.

### Content

**What it says:** 

> WHAT IT IS. Leary et al. define intellectual humility (IH) as the degree to which people recognise that their beliefs might be wrong. Across four studies with a new self-report scale, people high in IH were more open and curious and less dogmatic (Study 1), less certain their religious beliefs were correct (Study 2), less inclined to call politicians who changed position flip-floppers (Study 3), and more attuned to the strength of persuasive arguments (Study 4; the Duke press release says the topic was flossing). These are links with a trait, not evidence that raising humility improves judgement. Sample sizes were not obtained. CAN IT BE CHANGED? Porter and Schumann's Studies 1 to 3 (N = 181 students, 188 and 169 MTurk adults) were correlational. In Study 4, 104 college students were randomly assigned to read an article saying intelligence can be developed or one saying it is fixed; the growth group then reported higher IH and more openness in imagined classroom disagreements (Ns and design from the Heterodox Academy summary). The contrast was growth versus fixed with no neutral group reported, so it cannot say whether growth raised humility or fixed lowered it. Porter et al. 2022 conclude that brief exercises can raise IH temporarily, but that most of the experiments used small to medium samples, relied on self-report and had not been replicated. The exceptions they name are self-distancing and the illusion of understanding, where explaining in detail how a policy works lowers people's overestimate of what they know; listing two things you do not know also lowered confidence. They rate the evidence for classroom teaching as limited and inconclusive, and say individual interventions are unlikely to last without wider social change. Later, larger tests are mixed (see replication_status). DOES IT COST CREDIBILITY? It depends on what is expressed. Koetke et al. (five preregistered studies, N = 2,034) found that a scientist described as high in IH was trusted more than one described as low (Study 2: 6.43 vs 5.62 on a 7-point scale; Study 3: 6.46 vs 5.33), including on the expertise subscale. But against a neutral description the trust gain was not significant in Study 2 (P = .078) and was significant in Study 3 (6.46 vs 5.98). Study 5 (N = 679) tested what the scientist actually says: there was no overall effect on trust (P = .052) or on perceived expertise (P = .274), and stating the limits of the methods or results lowered belief in the research relative to control (5.02 and 4.89 vs 5.39). Saying one had been wrong and had updated did not lower it (5.32). Alzahawi and Flynn (five experiments) found the opposite of a humility bonus for leaders: those who expressed uncertainty were seen as less effective, less warm and less competent, and lost advice-taking, selection and rewards, with no evidence that moderate doses helped. Lohre and Teigen found leaders were seen as more competent when they said 'It is uncertain' rather than 'I am uncertain' (overall d = 0.45 [0.16, 0.74]).

**Locator and quote:** 

> Leary et al. 2017, abstract: "people high in intellectual humility were more attuned to the strength of persuasive arguments than those who were low." Porter and Schumann 2018, abstract: "making salient a growth mindset of intelligence boosted intellectual humility, and, in turn, openness to opposing views." Porter et al. 2022, section 'Improving intellectual humility': "Though promising, most of these experiments were run on small to medium-sized samples and have not been subject to replication." Same paper, 'Summary and future directions': "Individual-focused interventions to boost intellectual humility are not likely to be effective in the long term without corresponding societal changes." and "In moments that require decisive action, focusing on one's fallibility and limits of knowledge might not be the best strategy." Koetke et al., Study 5 results: "only personal IH successfully increased perceptions of IH without backfiring". Alzahawi and Flynn, abstract: "Leaders who express uncertainty are perceived as less effective, less warm, and less competent."

### Evidence

**Verification status:** 

> Mixed. Full text opened: Porter et al. 2022 (PMC) and Koetke et al. 2025 (hosted PDF). Abstract only: Leary et al. 2017, Porter and Schumann 2018, Alzahawi and Flynn 2025, Lohre and Teigen 2024, Knochelmann et al. 2025, Prinzing and Vazquez 2026, Lohre et al. 2024. Porter and Schumann design details and Ns are secondary (Heterodox Academy and BPS Research Digest summaries). Fetches that failed: the Leary PDF at dukespace.lib.duke.edu (connection closed, then 503); tandfonline.com for Porter and Schumann (403); onlinelibrary.wiley.com and osf.io for Knochelmann et al. (403).

**Evidence strength:** 

> Peer-reviewed throughout. Leary et al.: mostly correlational scale-validation studies. Porter and Schumann: three correlational studies and one small randomised experiment. Porter et al. 2022: narrative review, not a meta-analysis. Koetke et al.: one correlational and four randomised preregistered studies. Alzahawi and Flynn, and Lohre and Teigen: randomised experiments.

**Conflict of interest:** 

> No sale of a product or consultancy found. The field is heavily funded by the John Templeton Foundation, which promotes the topic: it supported Leary et al. (Duke press release) and several authors of the 2022 review (its acknowledgements). Leary also wrote a Templeton white paper on IH. Porter et al. 2022 and Koetke et al. declare no competing interests. Statements for the papers read only in abstract were not seen.

**Caveats:** 

> Most of this literature asks people how humble they are. Porter et al. 2022 warn that self-report makes a false impression of high humility easy to create, and that no validated behavioural task existed. Hanel et al. found that self-reported IH was uncorrelated with IH coded from real debates, a serious problem for the trait findings. Samples are mostly US students and online workers, and topics are politics, religion and science news, not technical decisions. Porter et al. call the social evidence cross-sectional and much of the individual-benefit evidence correlational. Nothing here tests experts reasoning in their own field or engineering teams. Leary's Templeton white paper (pp. 12-13) says no research had directly examined whether IH leads to more accurate knowledge or better decisions. Koetke et al. is about the public judging unknown scientists from short articles, and the leader studies are experiments too, so neither shows what happens to a known colleague with a track record.

**Counter case:** 

> Two lines. First, humility carries a price for leaders: Alzahawi and Flynn found a consistently negative effect of expressed uncertainty on perceived competence, warmth and influence, with no safe moderate dose, and the 2024 Registered Report found that certainty persuades even when it comes from experts. Second, trying to make people humbler may not change what they do: the 2025 tournament raised stated IH without raising engagement with diverse viewpoints, and the 2026 dialogue studies found no gain at all. Leary's white paper adds that humble people may be slower because they consult more sources and weigh more alternatives, and that an expert should be more confident than a non-expert in their own area.

### Argument

**Claim supported:** 

> Moderate support for the essay's premise that structure beats exhortation: single-session boosts are short-term, mostly self-reported and weakly replicated, and the 2022 review itself says individual interventions will not last without wider change. It gives a caution against 'discussion opens questions' as a general rule, since an hour of good dialogue did not raise humility (in adolescents, on ethics and politics). It explains why experts close questions: projecting certainty is rewarded, so staying quiet about doubt is a sensible response to incentives. It does NOT directly support 'expertise narrows search'. Leary's suggestion that education may lower IH inside one's own field is offered explicitly without evidence.

**Side of balance:** 

> Mainly for a rule that decides between them. The research favours openness but warns that humility is a poor fit when decisive action is needed, and the credibility findings favour confident statement of what is known with doubts attached to the question rather than to the person.

**Structural fix:** 

> Three practices, two with direct experimental support for changing self-assessment. (a) Explain it: ask people to write out how the thing works before the decision, since this reduced overestimated knowledge and that part held in a close replication (it did not soften extreme attitudes). (b) Name the unknowns: list two things you do not know before answering, which lowered confidence in one study. (c) Inferred, not tested in teams: put an 'unknowns' or 'what we have not checked' section in every design document, so that doubt is required by the template and costs no individual any standing. Lohre and Teigen's result fits this, because it turns 'I am uncertain' into 'this is uncertain'.

**Leadership action:** 

> Stop asking people to be humble and change what the process asks for. Require a written explanation and a list of unknowns before a significant decision. Voice doubt about the problem and pair it with a next step: 'the failover behaviour is unknown, we will test it by Thursday' rather than 'I'm not sure' (the next step is an inference, not a tested finding). Do this only where the uncertainty really lies in the situation, and not to hide a personal gap. Say openly when you were wrong and changed your mind: for scientists, that raised perceived humility without lowering belief in their work. Do not promise people that admitting doubt is free; the leader evidence says it has a cost, so the leader should be the one to absorb it by rewarding the person who raises it.

### Other info

**Left out as uncertain:**

- overlap
- replication_status

*Source file: results/Intellectual_humility_research.json*

## Hidden profiles: Stasser and Titus 1985

### Source

**Source and edition:** 

> Stasser, G., & Titus, W. (1985). Pooling of Unshared Information in Group Decision Making: Biased Information Sampling During Discussion. Journal of Personality and Social Psychology, 48(6), 1467-1478. doi:10.1037/0022-3514.48.6.1467. Version read: full-text scan hosted by the University of Münster, https://www.uni-muenster.de/imperia/md/content/psyifp/aeechterhoff/vorlesungkommunikation/stasser_titus_unsharedinfogroupdisc_jpsp1985.pdf. Companion meta-analysis: Lu, L., Yuan, Y. C., & McLeod, P. L. (2012). Twenty-Five Years of Hidden Profiles in Group Decision Making: A Meta-Analysis. Personality and Social Psychology Review, 16(1), 54-75. doi:10.1177/1088868311417243 (abstract only, read through Europe PMC, PMID 21896790).

**Date:** 

> June 1985 issue (received 1 February 1984, revised 6 July 1984). Meta-analysis: online 6 September 2011, print February 2012.

### Content

**What it says:** 

> DESIGN. 228 introductory psychology students at Miami University (Ohio) read descriptions of three invented candidates for student body president, gave a private preference, handed the descriptions back, and then met in four-person groups to choose one. Candidate A was best by design (8 positive, 4 neutral, 4 negative attributes; B and C each had 4 positive, 8 neutral, 4 negative). In the shared condition (18 groups) everyone read everything. In two unshared conditions each member got the 8 shared items per candidate plus a quarter of the unshared ones, arranged so that each person's own sheet made A look worse while the group as a whole still held the full picture. In 'unshared/consensus' (21 groups) the sheets all leaned to B; in 'unshared/conflict' (17 deciding groups, one more failed to decide) they were split between B and C. Participants in every condition were told that colleagues might hold information they lacked. RESULTS. A was chosen by 83% of shared groups but only 18% of the 38 unshared groups (24% consensus, 12% conflict), p < .001. Discussion made things worse, not better: in the consensus condition individual support for the wrong candidate B rose from 61% before discussion to 75% after, and support for A went from 25% to 20%. The candidate who started with a plurality usually won. The seven unshared groups that did choose A all happened to have at least two members who already favoured A. After discussion people recalled more of the positive points about the winner, which most had already read, and not significantly more of the points against it. INTERPRETATION. The authors propose 'biased sampling': a fact known to more people is likelier to be mentioned, and people mention facts that fit their current preference. IMPORTANT: this 1985 study did not record or code what was said. The claim that groups discuss shared facts more is inferred here from decisions and recall. Direct discussion-content evidence came later (Stasser, Taylor & Hanna 1989, as described in Stasser & Stewart 1992; Larson, Foster-Fishman & Franz 1998). META-ANALYSIS (Lu et al. 2012, abstract): 65 studies, 101 independent effects, 3,189 groups. Groups mentioned two standard deviations more common than unique information. Hidden-profile groups were eight times less likely to find the solution than groups with full information. Pooling more of the unique information went with better decisions, and how much of it was covered mattered more than what share of the talk it took up. Communication medium made no difference to pooling or decision quality. SECOND META-ANALYSIS (Mesmer-Magnus & DeChurch 2009, results read): 72 studies, 4,795 groups; information sharing went with better team performance, and structured discussion (rho = .41, k = 13), demonstrable tasks (.45, k = 5) and cooperation (.57, k = 14) went with more sharing.

**Locator and quote:** 

> Abstract, p. 1467: "Even though groups could have produced unbiased composites of the candidates through discussion, they decided in favor of the candidate initially preferred by a plurality rather than the most favorable candidate." Same abstract: "discussion tended to perpetuate, not to correct, members' distorted pictures of the candidates." Group decisions: Table 3, p. 1473, and pp. 1473-1474. Closing discussion, p. 1477: "unstructured discussion in the face of a consensus requirement may often fail as a means of combining unique informational resources. Ironically, our analysis also suggests that this failure to consider unique information is most likely when the unique information counters the prevailing sentiment in the group and could change its final decision." Lu et al. 2012, abstract: "hidden profile groups were eight times less likely to find the solution than were groups having full information."

### Evidence

**Verification status:** 

> Primary opened: full text of Stasser and Titus 1985. Lu, Yuan and McLeod 2012: abstract only (journals.sagepub.com returned 403; no open copy listed in OpenAlex). Also opened: Lightle, Kagel and Arkes 2009 (accepted manuscript, key sections), Mesmer-Magnus and DeChurch 2009 (PDF, relevant sections), Coffeng et al. 2021 (open-access article, read through a page-extraction tool), Phlegar et al. 2026 (open-access text, results section). Abstract only: Schulz-Hardt et al. 2006, Greitemeyer and Schulz-Hardt 2003, Greitemeyer et al. 2006, Mojzisch and Schulz-Hardt 2010, Stasser and Stewart 1992, Larson et al. 1998, Klocke 2007, Toma et al. 2013, Nicholson et al. 2021, Sohrab et al. 2015, Wittenbaum et al. 2004, Li et al. 2026. Stasser, Taylor and Hanna 1989 and Stasser, Stewart and Wittenbaum 1995 were not opened, so do not quote figures from them.

**Evidence strength:** 

> Peer-reviewed randomised laboratory experiment (single study, 56 group decisions), backed by a peer-reviewed meta-analysis of 65 studies and a second meta-analysis of 72 studies on team information sharing.

**Replication status:** 

> The core effect is well replicated. Lu et al. (2012) pool 65 studies with a large average effect. Lightle, Kagel and Arkes (2009, Management Science 55(4), 568-581) replicated the design with cash incentives and agreed attribute values: only 2 of 18 groups (11.1%) found the best candidate from memory, while 12 of 12 did when they kept their information sheets. Their second experiment, with less to remember, reached 35%, no better than chance. Coffeng et al. (2021, Management Decision 59(13), 38-55) found 8 of 42 groups of Dutch non-profit board members (19%) chose the best option. Phlegar et al. (2026, Communications Psychology, doi 10.1038/s44271-026-00490-z; 370 online triads) found groups did worse when a newcomer held the critical fact (15% correct) than when an original member did (28.7%). No failed direct replication was found; no preregistered direct replication of the 1985 study was found either. The dispute is over WHY it happens. Greitemeyer and Schulz-Hardt (2003, JPSP 84(2), 322-339) showed most people still miss the answer when they read a protocol with all the information exchanged, because they judge new facts by their first preference. Lightle et al. blame memory errors: a misremembered shared fact gets corrected by others, a misremembered private one cannot be. Wittenbaum, Hollingshead and Botero (2004) argue that people often withhold information on purpose.

**Conflict of interest:** 

> None found. The authors were academic psychologists at Miami University and Briar Cliff College, and the paper promotes no product or service.

**Caveats:** 

> (1) Students, invented candidates, one short meeting, no stakes and no working history. (2) The task is rigged so that shared facts point the wrong way. It shows what happens when a hidden profile exists, not how often real teams face one; where shared facts point the right way, the same habit does no harm. (3) 'Best' means most pre-rated positive attributes, and the authors say they do not mean 'correct'. Full-information groups still missed it 17% of the time. (4) Participants worked from memory, unlike most workplace meetings. (5) The 1985 study did not record discussion content. (6) It is not a study of experts: nobody had expertise, only different facts. Applying it to an expert-led engineering team is an inference, though the authors themselves name groups of people with 'differing areas of expertise' as the case that matters (p. 1477). (7) 'Eight times less likely' comes from the meta-analysis abstract; the underlying statistic (probably an odds ratio) was not checked, so quote the wording and do not convert it into a percentage.

**Counter case:** 

> The strongest challenge is to the idea that better discussion fixes this. Greitemeyer and Schulz-Hardt (2003) found hidden profiles are 'hardly ever solved' even when all the information is on the table, because people weigh it to fit their first preference. Several structures raise sharing without improving the decision: in Greitemeyer et al. (2006) advocacy groups discussed more unshared information but did not significantly improve decision quality with experience; in Klocke (2007) training raised the amount discussed with no effect on decision quality; in Coffeng et al. (2021) board groups using an advocacy procedure or a pros-and-cons table did no better than free discussion (3 of 21 versus 5 of 21, p = .43), though they felt they had weighed things more adequately. Lightle et al. (2009) go further and say the failure comes mainly from the structure of the problem and memory, not from how groups talk. Expert roles can also backfire: Toma et al. (2013) found assigning them increased pooling when members cooperated and reduced it when they competed.

### Argument

**Claim supported:** 

> Strong support for 'discussion closes questions': in the unshared groups, talking strengthened the starting preference instead of testing it. Moderate and mixed support for 'structure reopens them': structure reliably gets more information mentioned, less reliably gets a better decision. Weak and indirect support for 'expertise narrows search', because the study manipulates who holds which fact, not expertise. It adds a team-level version of the trap: a group can feel well informed and agree while one member holds the fact that would change the answer. Do not write that the study shows experts ignore novices.

**Side of balance:** 

> For investigation and for structured discussion, against relying on open discussion and early consensus. It also hints at a deciding rule: investigate what is privately held when the early agreement rests on facts everyone already had.

**Structural fix:** 

> Ranked by the evidence found. (1) Keep the source material in the room. Lightle et al. 2009: when members brought their information sheets into the meeting 12 of 12 groups found the best candidate, against 2 of 18 working from memory (only 24 students, regrouped each round; the sheets rounds always came last; attributes had numeric scores and both conditions used a shared checklist). Written facts circulated beforehand are the workplace equivalent, by inference. (2) Share facts before preferences. Mojzisch and Schulz-Hardt 2010, four experiments: learning others' preferences at the start made hidden profiles harder to solve, because people paid less attention to the information that followed. (3) Get real disagreement into the room. Schulz-Hardt et al. 2006, 135 three-person groups: groups whose members started with different preferences solved far more hidden profiles than unanimous ones, even when nobody's starting preference was right. In the 1985 study itself, split preferences did NOT help, so do not cite it for dissent. (4) Frame the question as having an answer to find. Stasser and Stewart 1992: 67% of groups told they had enough evidence to solve a murder mystery found the culprit, against 35% of groups told they had to judge on insufficient evidence. (5) Say who knows what, in a cooperative setting. Toma et al. 2013 found expert roles helped pooling under cooperation and hurt it under competition. (6) Have the leader repeat unshared facts. Larson et al. 1998: directive leaders repeated unshared information more, while participative leaders drew out more information overall. (7) A short mental-simulation exercise beforehand improved information exchange and decisions in one pair of studies (Nicholson et al. 2021). Weak on its own: advocacy rounds and pros-and-cons tables (Greitemeyer et al. 2006; Coffeng et al. 2021).

**Leadership action:** 

> Before a design review or incident decision, ask each person to write down the facts they hold, especially ones they think others lack, and circulate them before anyone says which option they prefer. Speak last, and ask the senior engineer to do the same. Keep the logs, notes and design doc open in the meeting so nobody argues from memory. When the room agrees quickly, ask 'What does one of us know that the rest of us don't?' and ask the newest person by name, since Phlegar et al. (2026) found a newcomer's critical fact was less likely to lead to the right decision. Repeat the unusual fact aloud and ask what it would change, because mentioning it is not enough. Keep this for decisions where people hold different information; if everyone has read the same material there is little to surface. These steps are inferred from lab findings, not tested in engineering teams.

### Site

**Overlap:** 

> Low. No existing essay or article_ideas.md entry mentions hidden profiles or Stasser (repo searched). Nearest neighbours: 'The Myth of the Heroic Developer' (knowledge held by one person, the bus factor) covers the risk of that person leaving, while this covers the person being in the room and the fact still not counting. 'The Chair of Memory' covers reasons that never get written down. 'Cut the List, Not the Criticism' is about feedback, not group decisions. It feeds directly into the 'Expertise Trap' entry (2027-01-01) and sits beside the Nemeth dissent item in this outline. Possible link to 'When AI Agents Began Talking to Each Other': Li, Naito and Shirado (ICML 2026, PMLR 306, abstract read) report multi-agent LLMs at 30.1% accuracy on hidden-profile tasks against 80.7% for single agents given complete information.

*Source file: results/Hidden_profiles_Stasser_and_Titus_1985.json*

## Nemeth: devil's advocate versus authentic dissent

### Source

**Source and edition:** 

> Main paper: Nemeth, C., Brown, K., & Rogers, J. (2001). Devil's advocate versus authentic dissent: stimulating quantity and quality. European Journal of Social Psychology, 31(6), 707-720. doi:10.1002/ejsp.58 (abstract read via Crossref and OpenAlex). Companion: Nemeth, C. J., Connell, J. B., Rogers, J. D., & Brown, K. S. (2001). Improving decision making by means of dissent. Journal of Applied Social Psychology, 31(1), 48-58. doi:10.1111/j.1559-1816.2001.tb02481.x (abstract read via OpenAlex). Nemeth's own later accounts of both studies, devil's advocate sections read: Nemeth, C. J. (2010). Minority Influence Theory. IRLE Working Paper 218-10, https://irle.berkeley.edu/wp-content/uploads/2010/05/Minority-Influence-Theory.pdf; and Nemeth, C., & Goncalo, J. (2004). Influence and Persuasion in Small Groups. IRLE Working Paper 102-04, https://irle.berkeley.edu/wp-content/uploads/2004/04/Influence-and-Persuasion-in-Small-Groups.pdf. Book: Nemeth, C. (2018). In Defense of Troublemakers: The Power of Dissent in Life and Business. Basic Books (NOT read; only the author's web page and her interview at https://behavioralscientist.org/stop-playing-devils-advocate-and-other-advice-for-better-decision-making/).

**Date:** Main paper: November 2001 (online 13 November 2001). Companion study: 2001. Book: 2018.

### Content

**What it says:** 

> The main paper asks whether an assigned devil's advocate does for a group what a real dissenter does. It had four conditions: an authentic dissenter, and three devil's advocates whose own view was (a) unknown, (b) known and the same as the position they were told to argue, or (c) known and opposed to it, meaning she really agreed with the majority. The outcome was the quantity and quality of solutions people produced. The abstract reports that the authentic minority was superior to all three forms of devil's advocate. Nemeth's 2010 account adds that the three devil's advocate versions did not differ significantly from one another, and that people exposed to authentic dissent generated more creative solutions than those in any devil's advocate condition. The striking comparison is (b): the person believed the position and used the same arguments as the authentic dissenter, and the only difference was having been asked to play the role. Her 2004 account says she cannot say exactly why this mattered, and suggests that role-play blurs what someone believes and removes the visible courage of dissenting. So the result is about how hearers treat an assigned role, not only about whether the speaker is sincere. The companion study (JASP 2001) used groups of four deliberating a personal injury case, with the minority position and arguments held constant. Against a devil's advocate and a no-dissent condition, authentic dissent produced a greater proportion of original thoughts, more consideration of the opposite position and more direct attitude change. The devil's advocate stimulated 'cognitive bolstering' of the initial position. By the 2004 account, both conditions increased the amount of thinking; what differed was its direction. Sample size: search extracts of the PsycNet record give 94 women aged 18 to 40 for the main paper; I could not open the record to confirm it. Means, test statistics, effect sizes and the exact task were not available.

**Locator and quote:** 

> Main paper, abstract (p. 707): "Results indicated that the authentic minority was superior to all three forms of 'devil's advocate,' again underscoring the value and importance of authenticity and the difficulty in cloning such authenticity by role-playing techniques." Companion paper, abstract (p. 48): "Devil's advocate was found to stimulate cognitive [bolstering] of the initial position" (the OpenAlex text has a scanning error in 'bolstering'). Nemeth 2010, PDF pp. 27-28: "Those exposed to authentic dissent generated more creative solutions than did those in any of the devil's advocate conditions." Nemeth and Goncalo 2004, section II.A (Devil's Advocate): "The only difference was that one was asked to role play the position. While we cannot answer exactly why this difference occurred, some possibilities seem reasonable."

### Evidence

**Verification status:** 

> Primary opened, abstract only, for both 2001 papers. Full text not obtained: onlinelibrary.wiley.com/doi/pdf/10.1002/ejsp.58 returned 403 and OpenAlex lists no open copy. Design details come from the lead author's own working papers (2004, 2010), whose relevant sections were opened. The 2018 book was not opened, so nothing should be quoted from it. The Behavioral Scientist interview was opened.

**Evidence strength:** 

> Peer-reviewed laboratory experiments (two, same lab, same year). The book is a trade book by the lead researcher.

**Conflict of interest:** 

> Yes, moderate. Nemeth sells a trade book built on this finding, and her website has a 'Consulting Services' page listing corporate clients such as Ernst & Young and Woolworths (http://charlannemeth.com/consulting-services/). No conflict statement in the 2001 papers could be checked.

**Caveats:** 

> Small laboratory studies from one group, apparently with women only. The 'authentic' dissenter was, by McIntyre's account, scripted, so the studies show the effect of dissent that is not labelled as role-play, not of naturally occurring dissent. The outcomes are thoughts and solutions generated, not whether a real decision turned out better. The abstract does not say how big the differences were. The mock-jury task and the 'bolstering' result belong to the companion JASP paper, not to the EJSP paper, and the two are often merged. In the main paper the comparison is authentic dissent against devil's advocates; the abstract mentions no group without dissent, so it cannot show that devil's advocacy is useless or worse than silence. The studies do not test experts, engineers, teams with a history, or written and rotating critique roles. The social cost of dissent, which Nemeth acknowledges, is not measured in what was read.

**Counter case:** 

> Assigned critique can still be worth having. Schwenk's 1990 meta-analysis found devil's advocacy beat an expert-based approach with no conflict, and Nemeth and Goncalo (2004) themselves say a number of studies show its potential value against unchallenged recommendations, with mixed results overall. Real dissent cannot be ordered up, so the practical choice is often between an assigned critic and none. Greitemeyer et al. (2009) suggest the role helps when the group already contains real differences. There is also a limit in the other direction: a 2026 study of Dutch police investigators (Nieuwkamp, Maegherman and Bogaard, Journal of Police and Criminal Psychology, doi:10.1007/s11896-026-09847-w, abstract read) found that 63 investigators who regularly worked with devil's advocacy did not differ significantly from 76 who did not on any main outcome, which fits Nemeth's scepticism, though that study was not a comparison with real dissent. If McIntyre is right that Nemeth's studies showed no difference in decision quality, the case for authentic dissent rests on wider thinking, not better decisions.

### Argument

**Claim supported:** 

> Supports 'structure reopens closed questions', but mainly as a warning about which structure: assigning someone to disagree is weaker than finding someone who does disagree. Moderate support, from two small studies by one lab and a conceptually similar result elsewhere. Gives some support to 'discussion closes questions', since a role-played challenge led people to shore up their first view in the companion study. Gives no direct support to 'expertise narrows search' (experts were not studied) or to 'investigation and speed can coexist'.

**Side of balance:** 

> For investigation, through real disagreement inside the discussion. It argues against treating a staged challenge as if the question had been investigated.

**Structural fix:** 

> Look for the real disagreement before the discussion instead of appointing someone to perform it. One way is to have people write down their preferred option and main doubt separately before they hear the expert, then ask whoever differs to make the case. This is an inference: the 2001 studies did not test it, though it fits the Schulz-Hardt work on groups with differing prior preferences. If nobody disagrees, Nemeth's own suggestion in the Behavioral Scientist interview is a serious written case against the decision, as an investment firm does with its 'contra' memo: several days of work, defended under questioning. She calls it 'like a clone of authentic dissent' and 'about as close as you could get'. That is an anecdote, not a test. An assigned devil's advocate remains a fallback, probably better than no challenge at all.

**Leadership action:** 

> Stop counting 'someone played devil's advocate' as proof that a design was challenged. Before a significant decision, collect positions privately, including from people without a stake in the favoured design, and invite the person who actually prefers something else to argue it. Protect that person, because real dissent carries a cost that role-play does not. Avoid introducing a real objection as 'just playing devil's advocate': in the 2001 study the label went with a weaker effect even when the speaker was known to believe the position. When everyone agrees on a costly decision, ask for a written case against it and give the author time to do it properly.

### Site

**Overlap:** 

> Nemeth does not appear in article_ideas.md or in any published essay (text search for 'Nemeth' and 'devil's advocate'). The 'Expertise Trap' entry in article_ideas.md proposes asking 'someone without a stake to name the alternative'; this item qualifies that, since an assigned outsider may be heard as role-playing. Light overlap with 'Cut the List, Not the Criticism' (raising real criticism). In this research folder it pairs with the hidden profiles item, which covers Schulz-Hardt et al. (2006) on differing prior preferences.

### Other info

**Left out as uncertain:**

- replication_status

*Source file: results/Nemeth_devils_advocate_versus_authentic_dissent.json*

## Edmondson: psychological safety and team learning

### Source

**Source and edition:** 

> Edmondson, A. (1999). Psychological Safety and Learning Behavior in Work Teams. Administrative Science Quarterly, 44(2), 350-383. doi:10.2307/2666999. Version read: JSTOR scan on an MIT course page, https://web.mit.edu/curhan/www/docs/Articles/15341_Readings/Group_Performance/Edmondson%20Psychological%20safety.pdf. Google material: (a) Rozovsky, J. (17 November 2015), 'The five keys to a successful Google team', re:Work blog, read in a copy held by the State of Michigan, https://www.michigan.gov/documents/mdhhs/Google-and-Psychological-Safety_684425_7.pdf; (b) Google re:Work guide, 'Understand team effectiveness' (marked 'Originally published 2015'), read live at https://rework.withgoogle.com/intl/en/guides/understand-team-effectiveness.

**Date:** 

> June 1999 (Edmondson); 17 November 2015 (Rozovsky blog post). The re:Work guide says it was originally published in 2015, while its editor's note dates Project Aristotle's release to 2016.

### Content

**What it says:** 

> EDMONDSON 1999. A multimethod field study in one company ('ODI', an office furniture manufacturer). Team psychological safety is defined as a shared belief that the team is safe for interpersonal risk taking. Design: interviews and observation of eight teams; a survey of 53 teams (496 people), returned by 427 people in 51 teams (86%); ratings of each team by outside managers who receive its work (135 of 150 returned); then follow-up interviews with seven high- or low-learning teams. The survey tests are group-level regressions with N = 51. 'Learning behaviour' means seeking feedback, asking for help and information, discussing errors and experimenting. Results: (1) psychological safety went with more learning behaviour, both as the team reported it (B = .76, adjusted R2 = .63) and as outside observers rated it (B = .46, adjusted R2 about .33 to .35). (2) Self-reported learning behaviour predicted observer-rated performance (B = .80, adjusted R2 = .26). (3) Safety had no significant link of its own to performance once learning behaviour was in the model (B = .25, p = .42; learning B = .60, p < .05), so the route to performance runs through what the team does with the safety. (4) Team efficacy, meaning confidence that the team can do the job, added nothing reliable to self-reported learning once safety was controlled (B = .11); for observer-rated learning it stayed significant beside safety (B = .22) and dropped out only in the full model. The abstract states the simpler version. This matters for the essay: a team's confidence in its own ability is not what gets questions asked. (5) Support from the organisation (information, resources, rewards) predicted safety (B = .56, p < .001); leader coaching was borderline (B = .33, p = .06). Six of eight hypotheses were supported.
> 
> The cases are as useful as the regressions. Members of the low-learning Publications Team said the leader 'doesn't want to know if things aren't going well', and one said: 'If I have questions I ask others-but I'm pretty confident in what I do and I do it.' The high-learning Stain Team, when unsure of its own work, brought in outsiders without telling them what the concern was and asked whether they saw a problem.
> 
> GOOGLE, PROJECT ARISTOTLE. An internal company study, never published as a paper. It covered 180 teams (115 engineering project teams, 65 sales pods), more than 250 survey items and over 35 statistical models, with effectiveness measured by executive, team-leader and member ratings plus sales against quota. It reported five dynamics in order of importance: psychological safety, dependability, structure and clarity, meaning, impact. Seniority, individual performance and consensus-driven decision making were among the variables NOT significantly connected with effectiveness at Google. No effect sizes are given. Rozovsky adds that teams adopting a new group norm, such as opening each meeting with a risk taken the previous week, improved 6% on safety ratings; no control group is described.

**Locator and quote:** 

> Definition and boundary, p. 354: 'The term is meant to suggest neither a careless sense of permissiveness, nor an unrelentingly positive affect but, rather, a sense of confidence that the team will not embarrass, reject, or punish someone for speaking up.' Same page: 'Team psychological safety is not the same as group cohesiveness', because cohesiveness can reduce willingness to disagree. Main result, abstract, p. 350: 'learning behavior mediates between team psychological safety and team performance.' Regressions: Tables 4 and 5, p. 367; mediation test, pp. 367-368; Table 6, p. 368. Blind second opinion (Stain Team member 'Matt'), p. 371: 'we'll bring others in without telling them what the issue is to ask them if they see a problem with this part. Second opinion type stuff.' Limits, pp. 378-379: 'The cross-sectional survey design prevented a demonstration of causality'. Survey items: Appendix, pp. 382-383. Google, Rozovsky 2015: 'Who is on a team matters less than how the team members interact, structure their work, and view their contributions' and 'Psychological safety was far and away the most important of the five dynamics we found'.

### Evidence

**Verification status:** 

> Primary opened: full text of Edmondson 1999 available as a scan; the theory, results, cases, discussion, limitations and appendix sections were read, and figures taken from its OCR text layer. Google: re:Work guide opened live; Rozovsky's blog post read in an archived copy because one current re:Work guide address returned 404. Supporting papers: Frazier et al. 2017, Eldor et al. 2023, Buvik and Tkalich 2021 and Lenberg and Feldt 2018 by abstract only, with further detail on Frazier, Eldor and Sanner and Bunderson 2015 from secondary summaries at explore.psychsafety.com. The core.ac.uk copy of Frazier returned an HTML page instead of the PDF, and the WashU page for Sanner and Bunderson was blocked by a bot check. Edmondson and Kerrissey (HBR 2025) is paywalled: read only through a Harvard Chan School news summary and psychsafety.com.

**Evidence strength:** 

> Peer-reviewed field study (cross-sectional survey plus interviews) for Edmondson 1999, later backed by meta-analysis for the link with learning. Google's Project Aristotle is unpublished company research reported in a blog post and guide: treat it as practitioner evidence.

**Replication status:** 

> The association with learning is well supported; no exact replication of the 1999 design was found. Frazier, Fainshmidt, Klinger, Pezeshkan and Vracheva (2017, Personnel Psychology 70(1), 113-165, doi:10.1111/peps.12183) pooled 136 independent samples, over 22,000 individuals and nearly 5,000 groups (abstract). A secondary summary gives group-level corrected correlations of .52 with learning behaviour and .29 with task performance. Sanner and Bunderson (2015, Organizational Psychology Review 5(3), 224-243, doi:10.1177/2041386614565145; secondary summary only) reportedly found the link with learning stronger in knowledge-intensive work (about .64 to .66) than in less knowledge-intensive work (about .34 to .39). In software: Buvik and Tkalich (2021, arXiv 2109.15034, abstract) surveyed 236 people in 43 Norwegian teams and found safety positively related to team reflexivity and to performance directly, which differs from Edmondson's indirect-only route. Lenberg and Feldt (2018, arXiv 1802.01378, abstract) surveyed 217 people in 38 teams: both safety and clear team norms predicted self-assessed performance, and norm clarity was the stronger predictor, by 30%. Dispute: Eldor, Hodor and Cappelli (2023), see counter_case.

**Conflict of interest:** 

> None declared in the 1999 paper. Since then Edmondson has built a public profile on the concept, including The Fearless Organization (2018). According to a secondary summary, the 2025 HBR article discloses that she has done paid consulting for Google and Microsoft, and her co-author Kerrissey for Google; the article itself was not opened. So Google's findings and Edmondson's should not be presented as wholly independent: Google's guide also reproduces her survey items. Google reported on its own teams. Psychsafety.com, used here for summaries, publishes in this field and is not a neutral source.

**Caveats:** 

> One manufacturing company of about 5,000 employees, 51 teams, one point in time. The author says the design cannot show causation, the sample may not represent other organisations, 51 teams is small for multivariate work, and the survey could not conclusively separate psychological safety from related ideas such as trust. The strongest coefficient (.76) is between two scales filled in by the same people; the observer-rated link (.46) is the safer one to cite. She expects learning behaviour to matter less where tasks are tightly specified. The study did NOT measure expertise, overconfidence or whether experts change their minds, and it did not measure performance standards, so 'safety plus high standards' comes from her later writing and not from these data. Nor does it show that safe teams ask the right questions. On Google: no published paper, effect sizes or full method, subjective ratings in three of the four outcome measures, one company; 'not significant' for seniority does not mean seniority never matters, and the guide says as much.

**Counter case:** 

> (1) Safety may not be enough, and more may not always be better. Eldor, Hodor and Cappelli (2023, Organizational Behavior and Human Decision Processes 177, 104255, abstract read) report five studies in which moderate safety climate went with better in-role performance and high levels with declining performance, buffered by collective accountability. Their argument concerns routine tasks, so it bears less on design or investigation work. A detailed critique at psychsafety.com says the paper does not establish a decline at the top end. Treat it as contested. (2) Clear norms may matter more in software teams (Lenberg and Feldt 2018). (3) Measurement: per a secondary summary of Frazier et al., the individual-level correlation with task performance was .40 for subjective ratings but only .07 for objective measures, so part of the performance link may be how people rate teams they like (this was not seen at group level). (4) For this essay specifically, safety lets a person who has a doubt voice it. An expert caught in the trap has no doubt to voice, so safety alone cannot fix it.

### Argument

**Claim supported:** 

> Structure reopens closed questions: moderate support, as a precondition. People need to expect no punishment before they will ask, admit error or challenge. Discussion closes questions: weak to moderate, through cases; one team described going down 'blind alleys' because members 'just wanted to do [the project] and not question it' for fear of management. Investigation and speed can coexist: weak and indirect, since learning behaviour went with better observer-rated performance, though the paper also warns that learning 'consumes time without assurance of results' and may cost efficiency in routine work. Expertise narrows search: no direct support, and it should not be cited for that. The defensible line is: safety is what lets the less certain person speak; it does not make the certain person doubt.

**Side of balance:** 

> Mainly for investigation and research, as the condition that makes questions and admitted errors possible. It offers the start of a deciding rule: learning behaviour pays most where the task is uncertain and success criteria are open, and least where the work is tightly specified.

**Structural fix:** 

> The blind second opinion, from the Stain Team (p. 371): when unsure, show the work to someone outside the team and ask what they see, without saying what worries you. This is a practice reported by one team, not a tested intervention, but it is concrete and carries over to design and code review. Others, with weaker evidence: a standing meeting norm such as each person naming a risk taken last week (Google, 6% rise in safety ratings, no control described); running the seven-item survey as a team and discussing the scores; and, from Edmondson's TEDx talk as summarised by Google, framing work as a learning problem, acknowledging your own fallibility and asking many questions. The 1999 data also point to organisational support (information, access to outside expertise, resources) as a stronger predictor of safety than leader coaching.

**Leadership action:** 

> Separate two questions that are often merged: can people speak up here, and do we hold the work to a high bar? Edmondson and Kerrissey (2025, via secondary summaries) treat safety and accountability as independent dimensions, and both need to be high. In practice: have the most senior engineer state what they are unsure of before asking for views; on a consequential design, ask an outsider for a cold read without naming the concern; respond to a raised problem with thanks and a next step, since people learn from what happened to the last person who spoke. Keep the decision with a named owner, because being heard is not the same as having a veto. Spend this effort on uncertain work and not on routine changes. Google's own training scenario is a fitting illustration: 'Uli', a manager known for technical expertise and very high standards, publicly 'trounced' a well-researched idea, after which 'ideas have since dried up'. It is a role-play scenario, so never present it as a real case.

### Site

**Overlap:** 

> Edmondson 1999 is already cited in two leadership essays: 'The Myth of the Heroic Developer' (safety and saying 'I don't understand this part of the system') and the contextual anchor essay on AI coding agents (raising concerns about agent output). Keep the mention brief here and use what those do not: the blind second opinion and the finding on team confidence. Article_ideas.md also holds 'Everyone does psychological safety, and nobody has shown what works', which covers the weak evidence for practices; do not pre-empt it. 'Cut the List, Not the Criticism' is a neighbour on feedback. Within this research set it pairs with hidden profiles (Stasser and Titus), where facts stay unshared even without fear.

*Source file: results/Edmondson_psychological_safety_and_team_learning.json*

## Consider the opposite and the pre-mortem

### Source

**Source and edition:** 

> (1) Lord, C. G., Lepper, M. R., & Preston, E. (1984). Considering the opposite: A corrective strategy for social judgment. Journal of Personality and Social Psychology, 47(6), 1231-1243. doi:10.1037/0022-3514.47.6.1231. Read: abstract only, PubMed record 6527215, https://pubmed.ncbi.nlm.nih.gov/6527215/. (2) Mitchell, D. J., Russo, J. E., & Pennington, N. (1989). Back to the future: Temporal perspective in the explanation of events. Journal of Behavioral Decision Making, 2(1), 25-38. doi:10.1002/bdm.3960020103. Read: abstract only, via OpenAlex and https://colab.ws/articles/10.1002%2Fbdm.3960020103. (3) Klein, G. (2007). Performing a Project Premortem. Harvard Business Review, 85(9), 18-19, reprint F0709A. Read: the free opening and author note at https://hbr.org/2007/09/performing-a-project-premortem. Supporting: Klein's 2021 account (Psychology Today, https://www.psychologytoday.com/us/blog/seeing-what-others-dont/202101/the-pre-mortem-method, read in full); Nagtegaal, Tummers, Noordegraaf and Bekkers, 'Designing to Debias', 2020 (full text, https://repub.eur.nl/pub/127691/Repub_127691_O-A.pdf); Gandhi, Duke and Schweitzer 2021 poster (full) and 2022 Academy of Management Proceedings abstract, doi:10.5465/ambpp.2022.12186abstract; Keysor, Wojtyna and Veinott 2020 poster (full); Peabody 2017 thesis abstract, doi:10.37099/mtu.dc.etdr/374; Gallop, Willy and Bischoff 2016 abstract, doi:10.1080/19488289.2016.1240118; Jason Collins, course notes on the premortem, https://corporate.jasoncollins.blog/premortem.

**Date:** December 1984 (Lord et al.); 1989 (Mitchell et al.); September 2007 (Klein)

### Content

**What it says:** 

> LORD, LEPPER AND PRESTON 1984 (abstract): two parallel experiments, one on how people assimilate new evidence on social issues, one on how they test hypotheses about someone's personality. People were led to consider the opposite either by explicit instruction or by materials that made the opposite possibility salient. In both experiments this corrected bias more than telling people to be as fair and unbiased as possible. That is the useful result: a specific mental operation beat an exhortation. Sample sizes and effect sizes are not in the abstract and were not verified. MITCHELL, RUSSO AND PENNINGTON 1989 (abstract): two experiments separating two things usually blurred together, whether an event is set in the future or the past, and whether its occurrence is certain or uncertain. In the first, temporal perspective 'showed little influence' while certainty strongly affected explanations: explanations of sure events were longer, held a higher proportion of episodic reasons and were put in the past tense. In the second, certainty changed the type of explanation chosen, not the time spent. So the active ingredient was treating the outcome as certain, not travelling forward in time and looking back. The abstract gives no 30 percent figure and says nothing about reasons being correct. KLEIN 2007: assume the project has already failed, have each person write down why, go round the room starting with the project manager, then strengthen the plan. As quoted by Collins, Klein says the 1989 study found that prospective hindsight 'increases the ability to correctly identify reasons for future outcomes by 30%'. Collins, who cites the original, says it was about 30 percent MORE reasons and that their quality was not assessed. DO THEY CHANGE DECISIONS? Evidence, strongest first. (a) Judgments, yes: Nagtegaal et al. (1,221 UK public managers and employees, survey experiment) asked for two reasons why an anchor was inappropriate. This moved goal estimates and performance ratings away from the anchor in all four comparisons: d = 0.43 and 0.26 on the goal-setting task, d = 0.23 and 0.76 on performance ratings (the 0.76 was for the high anchor, 88.24 down to 81.56). Mussweiler, Strack and Pfeiffer 2000 (abstract) found the same with experts in a real-world setting. (b) Plans, some: Gallop et al. 2016 (abstract; Collins reports 101 experienced programme managers and engineers in teams of 4 to 6, 45 minutes) found premortem teams produced better-quality risks, more quality changes to the plan, and more 'black swan' risks than brainstorming teams. (c) Performance, one small study: Peabody 2017, Experiment 1 (thesis abstract), 52 Army cadets in teams on six timed field exercises, had fewer fouls and less fixation when using the premortem, with no change in planning or execution time. (d) Confidence, yes: Veinott, Klein and Wiggins 2010 (secondary accounts; 178 students judging a university H1N1 plan) found the largest drop in confidence with the premortem. Keysor et al. 2020 Experiment 1 (53 students) agreed, F(2,51) = 4.02, p = .024. (e) Action, null: Gandhi et al. (three preregistered studies plus a pilot, N = 2,345) found the premortem cut overconfidence but produced 'No differences' in taking action to improve results. Roose, Lehman and Veinott 2023 (abstract; ten game teams, 68 members) found teams listed 17.8 reasons for failure on average, many about game complexity, yet 'surprisingly few teams revised their plans to scale back the game design complexity'.

**Locator and quote:** 

> Lord et al. 1984, abstract: 'In both experiments the induction of a consider-the-opposite strategy had greater corrective effect than more demand-laden alternative instructions to be as fair and unbiased as possible.' Mitchell et al. 1989, abstract: 'In the first experiment, temporal perspective showed little influence while outcome uncertainty strongly affected the nature of explanations for events.' Klein 2007, opening paragraph: 'Projects fail at a spectacular rate. One reason is that too many people are reluctant to speak up about their reservations during the all-important planning phase.' Gandhi et al. 2021, poster summary: 'while the premortem debiases overconfidence, it magnifies attribution bias' and 'No differences emerged in taking action to improve results.'

### Evidence

**Verification status:** 

> Primary opened, abstract only, for Lord et al. 1984 and Mitchell et al. 1989; opening paragraph only for Klein 2007 (rest paywalled). Full text not obtained for any of the three. Refused or failed: onlinelibrary.wiley.com/doi/10.1002/bdm.3960020103 (403), academia.edu and researchgate.net copies of Lord et al. (403), citeseerx (connection failed), digitalcommons.mtu.edu for the Peabody thesis (403), idl.iscram.org for Veinott et al. 2010 (503). Full text read: Nagtegaal et al. 2020, both posters, and Klein 2021. Klein's 30 percent sentence, the correction to it, and the Veinott numbers are SECONDARY ONLY. Get the Mitchell full text before printing any statement about what the 30 percent measured.

**Evidence strength:** 

> Mixed. Lord et al. and Mitchell et al.: peer-reviewed lab experiments. Klein 2007: practitioner article by the method's inventor. Consider the opposite has later peer-reviewed experiments behind it, including a large survey experiment with working managers. The premortem rests on a thinner base: one peer-reviewed controlled team study (Gallop et al.), conference papers, posters and a master's thesis.

**Replication status:** 

> No direct preregistered replication of Lord et al. 1984 or Mitchell et al. 1989 was found. Conceptual tests of consider the opposite are mostly positive but uneven. Positive: Mussweiler et al. 2000, PSPB 26(9), 1142-1150; Nagtegaal et al. 2020. Mixed: Greitemeyer 2023, Journal of Applied Social Psychology 53(8), 785-795 (Ns = 262 and 250, COVID-19 beliefs), where it reduced biased assimilation and perceived polarization, while actual attitude change was depolarized by a different strategy, counter explanation; he calls the evidence 'mixed'. Near null: Matern, Baker and Saddawi-Konefka 2025, A&A Practice 19(1), e01902, anaesthesiology residents, no change in technical self-assessment accuracy and a communication gain below the preset threshold. For the premortem, the drop in confidence has recurred across Veinott 2010, Keysor 2020, Gandhi et al., and a 2026 Michigan Tech paper (doi:10.1177/10711813261498843, individual N = 108, group N = 30), though several of these come from the same lab. Group versus individual premortem made no difference in Keysor Experiment 2 (43 students). Peabody Experiment 2 (72 people) found no difference from a worst-case-scenario method in number of reasons or solutions; Experiment 3 (82 people) did find more reasons.

**Conflict of interest:** 

> Klein invented the premortem and has worked through his own firms (Klein Associates in 2007, MacroCognition LLC in 2021); he co-authored the 2010 evaluation. Veinott, its first author, has led much of the later research. None identified for Lord et al. or Mitchell et al.; only abstracts were seen.

**Caveats:** 

> Lord et al. tested judgments about social issues and personality, not professional decisions. Mitchell et al. studied explanations of events, not plans or outcomes. Lower confidence is not the same as better calibration: a sound plan would lose confidence too, and the studies seen here do not score confidence against what then happened. In the 2026 study, confidence recovered once people generated solutions. Most premortem samples are small or are students judging someone else's hypothetical plan, whereas the essay is about experts judging their own. Nagtegaal et al. is a survey with no stakes, and its authors say the next step is real settings. Gandhi et al. tested individuals on personal predictions and goals, not project teams. No study found here shows premortems improving real project outcomes, and none tests whether experts gain more or less than novices.

**Counter case:** 

> Gandhi, Duke and Schweitzer: the premortem lowers overconfidence but steers people to blame causes outside their control (weather, luck) rather than their own choices, and did not lead them to do more about it. For an expert whose own assumption is the risk, that is the wrong direction. Second, the much-repeated 30 percent claim appears to be a misreading, and the 1989 abstract credits certainty, not hindsight, so the popular scientific story for the method is shaky. Third, a list of risks can become a ritual: the game teams named complexity and mostly kept it.

### Argument

**Claim supported:** 

> 'Structure reopens questions': moderate support, and the best direct evidence for the essay's line that structures beat exhortations, because Lord et al. compared the two and the specific instruction won. 'Investigation and speed can coexist': modest support; the manager study needed only two reasons, Klein says a premortem takes 20 to 30 minutes, and cadet teams lost no planning or execution time. 'Expertise narrows search': not tested here. Safe wording: these techniques reliably change judgments and confidence, sometimes change plans, and have not been shown to improve real project outcomes.

**Side of balance:** 

> A rule that decides between them. Both keep the expert's answer on the table and add a short, bounded challenge before commitment, which shows whether fuller investigation is needed.

**Structural fix:** 

> Replace 'any concerns?' with a fixed prompt. (1) Consider the opposite: before a recommendation is accepted, its author writes two reasons it could be wrong. Two was the dose in Nagtegaal et al. (2) Premortem: state that the plan HAS failed, give two minutes of silent individual writing, go round the room one item each with the leader first, then two minutes on actions each person can take. Klein lists asking 'What can go wrong?' as a mistake, which fits the 1989 finding that certainty does the work. (3) An inference from Gandhi et al., not a tested fix: require at least one reason within the team's control, and end with a named change to the plan or an explicit decision to change nothing.

**Leadership action:** 

> Stop telling senior engineers to keep an open mind and ask for the two reasons against, in writing, in the design doc. Run a 20 to 30 minute premortem on decisions that are costly to reverse, and speak first about how your own choice caused the failure. Judge it by what changed in the plan, not by the length of the risk list. Turn the most plausible failure into a question someone investigates. Do not quote the 30 percent figure.

### Site

**Overlap:** 

> No existing essay or article_ideas.md entry uses consider the opposite or prospective hindsight (searched). The pre-mortem appears only in the Gunther Anders research notes (research/gunther-anders-promethean-gap) as a suggested action. Thematic overlap: 'Cut the List, Not the Criticism' (long risk lists and what gets acted on) and the Athena essay (keeping the second option open). Within this research set it pairs with Nemeth on role-played dissent and with the Einstellung items.

*Source file: results/Consider_the_opposite_and_the_premortem.json*

## Chamberlin and Platt: multiple working hypotheses and strong inference

### Source

**Source and edition:** 

> (1) Chamberlin, T. C. (1890). The Method of Multiple Working Hypotheses. Science (old series), 15(366), 92-96. doi:10.1126/science.ns-15.366.92. Version read: the 1965 Science reprint of the 1890 text, Science 148, 754-759 (typographical errors corrected and subheadings added by the editors), https://www.whoi.edu/cms/files/chamberlin65sci_72744.pdf. A shortened, geology-focused version appeared in the Journal of Geology 5, 837-848 (1897); that is the one Platt quotes. (2) Platt, J. R. (1964). Strong Inference. Science, 146(3642), 347-353. doi:10.1126/science.146.3642.347. Version read: https://gwern.net/doc/philosophy/epistemology/1964-platt.pdf (also at https://www.whoi.edu/cms/files/platt64sci_72743.pdf).

**Date:** 

> Chamberlin: 7 February 1890 (read to the Society of Western Naturalists on 25 October 1889; revised 1897; reprinted 1965). Platt: 16 October 1964 (from an address given in September 1963 titled 'The New Baconians').

### Content

**What it says:** 

> CHAMBERLIN. An essay by a geologist, then president of the University of Wisconsin. It presents no data. He describes three methods: the ruling theory, the single working hypothesis, and multiple working hypotheses. His diagnosis is attachment: once someone offers an original explanation that seems satisfactory, affection for it sets in, supporting facts are unconsciously selected and magnified, and contrary ones neglected. The slide runs from premature explanation to tentative theory to adopted theory to ruling theory. He ties this to the pressure on 'the putative wise man' to have an explanation for everything new, which is close to the essay's expertise trap. A single working hypothesis is better but easily turns into a ruling theory. His fix is to bring every rational explanation into view at the start, so the investigator is parent to a family of hypotheses and cannot favour one. A second benefit is that several causes may be true at once: his example is the Great Lakes basins, which he attributes to river valleys, glacial excavation and crustal flexing together. He extends the method to practical affairs, mainly the inquiries that come BEFORE an enterprise, 'rather than to its actual execution'. He is frank about costs: it is hard to put into words, students prefer a simple answer, and in practical affairs it can become vacillation. He says a poorer policy held consistently may beat wavering between better ones, and that a quick decision with some error is often better than a precise one that costs time. PLATT. An essay by a University of Chicago biophysicist, also without systematic data. He claims some fields (molecular biology, high-energy physics) move much faster than others, and that the primary reason is a method, not tractability, talent or money. The method, applied 'formally and explicitly and regularly', is: devise alternative hypotheses; devise a crucial experiment whose outcomes would each exclude one or more of them; run it cleanly; repeat on what remains. He credits Chamberlin with removing the personal conflict from disproof: with single hypotheses, excluding an idea means defeating a person; with several, it becomes a conflict between ideas. Practical aids: half an hour to an hour a day writing the logical tree, alternatives and crucial experiments in a permanent notebook, and 'The Question', which asks what experiment could disprove a hypothesis, or what hypothesis an experiment disproves. He also says Pasteur, entering fields where experts 'knew a hundred times as much', solved in months what they had not, and credits method rather than 'encyclopedic knowledge'. That is assertion, not evidence.

**Locator and quote:** 

> Chamberlin, 1965 reprint, p. 755: "The moment one has offered an original explanation for a phenomenon which seems satisfactory, that moment affection for his intellectual child springs into existence". P. 755: "a premature explanation passes into a tentative theory, then into an adopted theory, and then into a ruling theory." P. 756: "The effort is to bring up into view every rational explanation of new phenomena". P. 758 (under the editors' heading 'Danger of Vacillation'): "a poorer line of policy consistently adhered to may bring better results than a vacillation between better policies" and "Quick decisions, though they may contain a grain of error, are oftentimes better than precise decisions at the expense of time." Platt, p. 350: "whenever each man begins to have multiple working hypotheses, it becomes purely a conflict between ideas." Platt, p. 352: "But sir, what experiment could disprove your hypothesis?" Platt, p. 351: "Beware of the man of one method or one instrument" (he introduces it as paraphrasing an old saying). Wording warning: the 1890 and 1897 Chamberlin texts differ, so quotations taken from Platt's article do not match the 1890 text exactly. Cite the version used.

### Evidence

**Verification status:** 

> Primary opened, full text, for both: Chamberlin via the 1965 reprint of the 1890 text (the 1890 scan itself was not opened), Platt via a scan of the 1964 article. Critiques and tests: Betini et al. 2017 and Beard and Kushmerick 2009 opened in full text on Europe PMC (the latter skimmed). Abstract only: O'Donohue and Buchanan 2001, McDonald 1992, Davis 2006, Tweney et al. 1980, Laughlin et al. 1998. Search excerpt only: Freedman 1992. Fetch refused: O'Donohue and Buchanan PDF (cornerstone.lib.mnsu.edu, 403), Fudge 2014 (journals.biologists.com, 403), and Davis and Freedman PDFs (escholarship.org, 403).

**Evidence strength:** 

> Two essays by practising scientists: influential expert opinion, not empirical studies. The later tests cited under replication_status are peer-reviewed laboratory experiments plus one literature survey.

**Conflict of interest:** 

> No commercial interest found. Neither essay sells a product or service. Platt cites his own 1962 book, The Excitement of Science, for the notebook method.

**Caveats:** 

> Both are arguments from experience and selected cases. Chamberlin's psychology is introspective, though it reads as an early account of what is now called confirmation bias (Betini et al. make that link). Both wrote about scientific research; only Chamberlin discusses practical affairs, briefly. Platt picks winning fields and explains them afterwards, with no comparison of how often slower fields used the method. His 'crucial experiment' assumes clean, mutually exclusive alternatives, whereas Chamberlin stresses that several causes often act together, so the two methods are not the same and can pull apart. In software incidents, which often have several contributing causes, Chamberlin fits better than Platt's either-or tree. The laboratory tests used abstract rule-finding puzzles, generally with non-experts who had no stake or reputation attached to an idea, so they test efficiency at puzzles and not the attachment problem Chamberlin describes. Neither essay shows that experts are more prone to attachment than novices.

**Counter case:** 

> The strongest evidence against is experimental: teaching people Platt's method made rule discovery worse (Tweney et al. 1980), and requiring more hypotheses yielded more implausible ones and no more correct ones, in groups as well as individuals (Laughlin et al. 1998). The strongest conceptual critique is O'Donohue and Buchanan (2001), 'The Weaknesses of Strong Inference', Behavior and Philosophy 29, 1-20. Per the abstract: Platt never shows that successful sciences used the method more; his historical cases do not hold up as examples of it; it neglects the background knowledge used to frame problems; a complete list of alternatives is impossible; and 'critical' experiments are logically inconclusive (the Quine-Duhem problem). Davis (2006), 'Strong Inference: rationale or inspiration?', Perspectives in Biology and Medicine 49(2), 238-250, doi:10.1353/pbm.2006.0022, takes a middle view: the article was 'more an inspirational tract than the development of a formal scientific methodology', and both critics and adherents took it 'far too seriously', though its influence has outlasted its limitations. The background-knowledge point matters for this essay: choosing which alternatives are worth testing takes expertise, so the method depends on experts and cannot replace them. Chamberlin himself supplies the case against over-investigation.

### Argument

**Claim supported:** 

> 'Expertise narrows search': supported as a description of the mechanism (attachment to the first satisfactory explanation), but weakly as evidence, since it is observation by essayists. 'Structure reopens questions': supported as a long-standing proposal; the experimental evidence that listing more hypotheses improves answers is negative or mixed, so the essay should not say it is proven. 'Investigation and speed can coexist': Platt asserts that explicit exclusion is the fastest route; Chamberlin gives the better support by separating the inquiry before a decision (hold several options) from execution (avoid vacillating). Strong as framing and history, weak as proof.

**Side of balance:** 

> For investigation, with a usable rule in Chamberlin for when to stop: keep several explanations open during the inquiry that precedes a commitment, then hold course in execution unless the evidence is strong, because prompt and steady can beat precise and wavering.

**Structural fix:** 

> Before testing or acting on the first explanation, write down at least one or two genuine alternatives that fit the known facts, and for each the observation that would rule it out (Platt's steps 1 and 2). Pick the next check because it separates the alternatives, not because it can confirm the favourite. Ask The Question in reviews: 'what would show this is wrong?' Have hypotheses belong to the list and not to a person, so dropping one is not a defeat. Allow 'more than one of these is true' as an answer. Keep the list short and plausible: Laughlin et al. suggest that quotas mainly add implausible entries. The sources do not give a number; 'one or two alternatives' is an inference for practice.

**Leadership action:** 

> In incident response, debugging and design reviews, ask the expert for their best explanation AND the nearest rival, then for the cheapest check that would tell them apart. Record both in the incident channel or design document before work starts. Apply this to consequential or puzzling questions, not to every routine fix. Once the decision is made, stop reopening it unless a named disconfirming observation turns up. Use experts to generate and prune the alternatives, since that is where their knowledge counts. Ask The Question of your own ideas first: Platt says to apply it 'as much to one's own thinking as to others'' and warns that, asked aloud, it can feel hostile.

### Site

**Overlap:** 

> No existing essay or article_ideas.md entry mentions Chamberlin, Platt or strong inference (searched). Light thematic overlap with 'Cut the List, Not the Criticism' (keep criticism, limit the list), which fits the finding that more hypotheses do not mean better ones, and with Athena (metis, keeping a second option open). Within this research set it sits beside consider-the-opposite and the pre-mortem, the Einstellung studies, and the Honeycomb revert case.

### Other info

**Left out as uncertain:**

- replication_status

*Source file: results/Chamberlin_and_Platt_multiple_working_hypotheses_and_strong_inference.json*

## March 1991: exploration and exploitation

### Source

**Source and edition:** 

> March, J. G. (1991). Exploration and Exploitation in Organizational Learning. Organization Science, 2(1), 71-87. doi:10.1287/orsc.2.1.71. Version read: the publisher's abstract only, via RePEc/IDEAS, https://ideas.repec.org/a/inm/ororsc/v2y1991i1p71-87.html. The model and its findings are described here from open papers that reimplement it: (1) Jo, H.-H. (2024), Exact solutions of the simplified March model for organizational learning, arXiv:2401.03640 (relevant sections read); (2) Rodan, S. (2005), Exploration and exploitation revisited: Extending March's model of mutual learning, Scandinavian Journal of Management, 21(4), 407-428, author's working-paper version, https://www.sjsu.edu/cob/docs/OM-05-003.pdf (relevant sections read).

**Date:** February 1991 (vol. 2, no. 1)

### Content

**What it says:** 

> A theory paper built on computer simulation. It has no human participants and no company data. From the abstract: it considers the relation between 'the exploration of new possibilities and the exploitation of old certainties', and argues that adaptive processes refine exploitation faster than exploration, so they work in the short run and are self-destructive in the long run. It models two situations: mutual learning between an organisation and its members, and competition for primacy (being the best of many, not just good on average). THE LEARNING MODEL, as described by Jo (2024) and Rodan (2005): reality is a list of items, each +1 or -1. Each person, and an organisational 'code' (norms, rules, shared beliefs), holds a belief of +1, 0 or -1 on each item. Each round, people shift toward the code with probability p1 (socialisation), and the code shifts toward the majority view of the people who currently know more than it does, with probability p2. Individuals learn only from the code, never directly from reality. Once everyone agrees, learning stops, right or wrong. FINDINGS, as reported by those papers: (a) SPEED. With everyone learning at the same rate and no turnover, faster socialisation gives lower final knowledge; faster learning by the code gives higher. Jo's explanation: fast socialisation spreads the code's belief whether it is right or wrong, and when it is wrong it wipes out the dissenting correct beliefs. (b) MIXED LEARNERS. A mix of fast and slow learners ends with more knowledge than a uniform group with the same average rate. March used p1 = 0.9 for fast and 0.1 for slow. Slow learners keep different beliefs alive long enough for the code to learn from them. (c) TURNOVER. Replacing people with newcomers who hold random beliefs can raise knowledge, but only under some conditions. Where people adopt the code quickly, knowledge rises and then falls as turnover increases; where they adopt it slowly, turnover only hurts (Jo, citing March's Fig. 4). (d) CHANGE. When reality itself shifts, a group with no turnover converges and then decays, while some turnover keeps it adapting (Jo's reworking of March's Fig. 5; Rodan finds the same direction).

**Locator and quote:** 

> Abstract, p. 71 (publisher's abstract, verified on RePEc): "The paper develops an argument that adaptive processes, by refining exploitation more rapidly than exploration, are likely to become effective in the short run but self-destructive in the long run." Secondary, on speed, Jo (2024), section III.A: "slow socialization allows for longer exploration, resulting in better organizational learning" (Jo's paraphrase, attributed to March; do not quote it as March's words). Secondary, on turnover, Rodan (2005) working paper, p. 23: "in every case some turnover is better than none, and too much is always problematic" (this is Rodan's result from his extended model, not March's). Quotes from the body of March's paper still need checking against a licensed copy.

### Evidence

**Verification status:** 

> Primary opened: abstract only. Full text NOT read. The publisher's PDF (https://pubsonline.informs.org/doi/pdf/10.1287/orsc.2.1.71) returned 403. Third-party course-site copies exist, but one (arken.nmbu.no) failed to load and a further attempt to download such copies was blocked by the session's permission system, so it was not pursued. Model findings are secondary, from Jo (2024) and Rodan (2005). Read March's full text through a library or JSTOR before citing any specific model result to him directly.

**Evidence strength:** 

> Theory paper (peer-reviewed, agent-based simulation). Very influential: Wilden et al. (2018) count about 6,000 Web of Science and more than 20,000 Google Scholar citations. Citations measure influence, not empirical support.

**Replication status:** 

> Mostly upheld, with a documented flaw. (1) Chanda and Miller (2019), Replicating agent-based models: Revisiting March's exploration-exploitation study, Strategic Organization 17, 425, doi:10.1177/1476127018815295 (abstract read) report 'disparities between the text and the program code' behind March's results. Chanda's later preprint (arXiv:2105.05170, appendix read) gives detail: they failed to reproduce March's graphs from the published text, got the original code from March, and found three features that were missing from or at variance with the paper. Removing them strengthened the theoretical findings: they 'actually got accentuated'. (2) Rodan (2005) states that his base model replicated March's 1991 results, then extends it. Low turnover helps, peaking around 1% per period in a static environment; the gain over no turnover averaged 8% in static and 42% in changing environments. He also finds a reversal: once turnover is high enough (above about 3% static, 10% changing), fast socialisation helps instead of hurting. (3) Jo (2024, preprint) derives exact solutions for a simplified version and finds results qualitatively similar to March's figures. (4) Chanda, Ray and McKelvey (2018), M@n@gement 21, 1050, argue the one-continuum view of exploration and exploitation is incomplete and that changing an assumption reversed an important result (known here only through Chanda's preprint). All of these test the simulation, not real organisations.

**Caveats:** 

> It is a simulation: the results follow from the assumptions. Beliefs are independent yes/no items, people learn only from the shared code and not from their own experience or from each other, and newcomers arrive with random beliefs rather than training. The code can also identify who knows more than it does, which real teams often cannot. 'Turnover' in the model costs nothing: no lost relationships, hiring cost or tacit knowledge. Turnover helps only under some conditions, so 'March showed turnover is good' is an overstatement. 'Slow learner' means slow to adopt the house view, not less able. Turnover rates are per simulation step and do not convert to annual attrition. Nothing in the model measures expertise, overconfidence or discussion, so applying it to experts in meetings is the essay's inference. Wilden et al. (2018) note that later research mostly used the paper at the level of whole organisations and neglected its questions about individual learning.

**Counter case:** 

> (1) Exploration can be overdone. Uotila, Maula, Keil and Zahra (2009), Strategic Management Journal 30(2), 221-231, S&P 500 firms (abstract read), find an inverted-U between the relative share of exploration and financial performance, with the best mix depending on the environment (it is moderated by industry R&D intensity). That supports balance but not 'always investigate more'. (2) Balance pays unevenly. Junni, Sarala, Taras and Tarba (2013), Academy of Management Perspectives 27(4), 299-312 (abstract seen in search results only), a meta-analysis, find the link between doing both and performance depends largely on context and is stronger when performance is self-reported. (3) Fast alignment is not bad in itself. In Rodan's extension, strong socialisation helps once enough variety keeps entering, so the fault is lost variety rather than shared conviction.

### Argument

**Claim supported:** 

> Supports 'discussion closes questions' (moderate, by analogy): a group that aligns fast on the prevailing view loses the minority beliefs that could have corrected it. Supports 'structure reopens them' (moderate): variety has to be kept or reintroduced by design through slow adopters, newcomers or partly separate groups. Supports 'investigation and speed can coexist' as a framing, since the paper treats the two as competing for the same resources and needing a balance, but it gives no formula. Weak for 'expertise narrows search': the model has no experts and says nothing about individual psychology. Best use is as the organisation-level counterpart to the individual Einstellung studies.

**Side of balance:** 

> For balance itself, leaning toward protecting investigation, because exploitation wins by default. It offers no rule for deciding case by case.

**Structural fix:** 

> From the model: do not rush everyone to the house view, keep a mix of fast and slow adopters, and let some new people in, more so when the environment is changing. From follow-ups: Fang, Lee and Schilling (2010), Organization Science 21(3), 625-642 (abstract read, also a simulation), find that semi-isolated subgroups with moderate cross-group links perform best because good ideas spread 'without reducing organizational diversity too quickly'. Rodan (2005) suggests asking people or teams to systematically 'rediscover' knowledge the organisation believes it already has. Practical translation (the essay's inference, not tested by these papers): collect independent views before the group discussion, and let two people investigate separately before comparing notes.

**Leadership action:** 

> Treat quick agreement as a cost as well as a benefit. Ask new joiners what looks wrong before they are taught why things are done that way, and write the answers down. Do not read slowness to adopt the team's view as poor performance. Reserve explicit time for investigation, because its payoff is later and less certain and it will lose to known work if left to compete. Spend more of it where the system or market is changing, less where it is stable. Do not use this paper to justify attrition: bring in variety through rotation, secondments or outside reviewers. These steps are inferences from a model, not tested interventions.

### Site

**Overlap:** 

> No existing essay or article_ideas.md entry cites March (searched). Closest is 'The Learning Stopped After Onboarding' (how newcomers absorb the product); March adds the reverse flow, what the team can learn from newcomers before they are socialised. Tension with 'The Chair of Memory', which treats lost people as lost knowledge, while in March's model some turnover helps. Light link to 'Cut the List, Not the Criticism' (keeping dissent) and to Athena (keeping a second option open).

### Other info

**Left out as uncertain:**

- conflict_of_interest

*Source file: results/March_1991_exploration_and_exploitation.json*

## Eisenhardt 1989: fast decisions use more information

### Source

**Source and edition:** 

> Eisenhardt, K. M. (1989). Making Fast Strategic Decisions in High-Velocity Environments. Academy of Management Journal, 32(3), 543-576. doi:10.2307/256434 (also registered as doi:10.5465/256434). Version read: a scan of the journal article, 35 PDF pages, hosted on an Agricultural University of Athens course site, https://oeclass.aua.gr/eclass/modules/document/file.php/5565/Recommended%20reading%286%29.pdf. For the essay, cite the DOI rather than the course copy. Reprinted as chapter 5 of Strategy as Practice (Cambridge University Press), https://www.cambridge.org/core/books/strategy-as-practice/making-fast-strategic-decisions-in-highvelocity-environments/4397236CC78572C22EA205AE1E6B7795.

**Date:** 

> September 1989 (vol. 32, no. 3). The firms were studied around 1984, with performance followed into 1985.

### Content

**What it says:** 

> An inductive multiple-case study of how top management teams made big decisions in EIGHT microcomputer firms (50 to 500 employees), covering TEN decisions: one per firm, except two each at Omicron and Triumph. Data came from interviews with every member of each top team (16 open questions, usually 90 minutes to two hours), questionnaires, and company and industry documents. Firm names are pseudonyms. Four firms were classed as fast (Zap, Forefront, Promise, Triumph: decisions in 1.5 to 4 months) and four as slow (Omicron, Neutron, Alpha, Presidential: 6 to 18 months); the text gives averages of 2.8 and 14 months. The paper offers six PROPOSITIONS, not tested hypotheses. (1) More real-time information goes with faster decisions. Fast teams tracked bookings, cash, inventory, engineering milestones and competitors' moves daily or weekly and averaged 2.5 scheduled operations meetings a week. This is the key qualification: the extra information was NOT forecasts or a special study. Omicron, a slow firm, spent about six months on a forecast of technical trends. (2) More alternatives considered at the same time goes with speed. Table 4: the fast teams' decisions had 4, 3, 3, 4 and 2 alternatives, all simultaneous; every slow decision had 2, and three of the five were taken one after the other. The fast teams looked at more options but analysed each quickly; the slow teams could spend nine months on one. Reasons offered: comparison exposes strengths and weaknesses, people are less attached to any one option, and there is a fallback. (3) Experienced counsellors go with speed. Fast CEOs took advice from the whole team but leaned on one or two of the most experienced people; Triumph's CEO hired a consultant for it. Centralised power on its own showed no pattern with speed. (4) Active conflict resolution goes with speed. The amount of conflict showed no pattern. All four fast teams used 'consensus with qualification': try for agreement with everyone involved, and if it does not come, the CEO (often with the relevant VP) decides. (5) Linking decisions to each other and to budgets and schedules goes with speed. (6) Faster decisions go with better performance in high-velocity settings. Eisenhardt calls the evidence for this last one 'tenuous'. A further finding useful to the essay: slow teams did not stay careful. Under a deadline, Alpha's and Omicron's CEOs made snap choices nobody had seriously analysed or discussed, so skipping investigation was how slow teams sped up, not how fast teams worked.

**Locator and quote:** 

> Abstract, p. 543: "Fast decision makers use more, not less, information than do slow decision makers. The former also develop more, not fewer, alternatives, and use a two-tiered advice process." The qualification, p. 549: "However, that information was not forecasted information. Rather, it was real-time information, especially on a firm's competitive environment and operations." Also p. 555: "real-time information, which gives executives intimate knowledge of their business, may speed decision making, but planning information, which attempts to predict the future, does not." A Promise executive on multiple alternatives, p. 558: this "forces us into hypothesis-testing mode." Breadth over depth, p. 558: "the fast teams pursued several alternatives, analyzed quickly." An Omicron (slow firm) executive, p. 567: "You don't know any more even though you wait." On performance, p. 567: "Admittedly, the evidence is tenuous, because performance can depend upon many factors". Counts of alternatives: Table 4, p. 557. Durations: Table 2, pp. 550-551. Performance: Table 7, p. 568. (Small scanning errors in the text layer have been corrected in these quotes.)

### Evidence

**Verification status:** 

> Primary opened: full text (scanned journal article; Tables 2 and 7 checked on the page images). Tables 3 and 5 were not legible in the text layer and were not checked separately. https://library.alnap.org/system/files/content/resource/files/main/fast.pdf refused the fetch with 403. Of the follow-up work, Clark and Collins (main sections) and Shepherd et al. (main sections) were read in full-text copies; Judge and Miller 1991, Baum and Wally 2003, Forbes 2005 and Kolev et al. 2025 were read as abstracts only; Perlow et al. 2002 as a truncated abstract only.

**Evidence strength:** 

> Peer-reviewed field study: inductive, multiple-case, theory-building, n = 8 firms. It generates propositions and does not test them. Stronger evidence for parts of it comes from later surveys.

**Conflict of interest:** 

> None apparent in the paper, which was funded by the National Science Foundation (grant SES-8813329, p. 543). Eisenhardt later wrote management books, including Simple Rules (2015, with Donald Sull), and a Stanford Engineering profile describes her as a consultant to technology executives, and quotes her on a run of speaking and consulting work after an earlier book, so she later had a commercial interest in this kind of advice. She also wrote a practitioner version of this study, 'Speed and Strategic Choice', California Management Review 32(3), 1990.

**Caveats:** 

> Eight firms and ten decisions in one industry in the mid-1980s, which the author calls 'admittedly an extreme situation' (p. 573). Correlation only: good information habits may cause speed, or well-run firms may have both. Accounts are mostly retrospective and come from the executives involved. The same cases produced the propositions and illustrate them. 'More information' means a standing habit of watching operational data, plus a brisk comparison of options. It does NOT show that stopping to do research makes a decision faster, and the one long forecasting exercise described belongs to a slow firm. 'More alternatives' is a small difference: two to four against two. Omicron considered its alternatives simultaneously and was still slow. It measures speed, and firm results, not whether a given decision was right. Performance is mixed underneath the headline: in 1984 two of the four fast firms, Promise and Triumph, were losing money, though both improved in 1985; Alpha, a slow firm, was 'mixed' rather than failing. These are executive teams making company-level choices, so applying it to engineering teams is an inference. The paper does not study expertise bias at all.

### Argument

**Claim supported:** 

> Investigation and speed can coexist: moderate support, with the strongest part being real-time information and side-by-side alternatives, which a later 66-firm survey also linked to speed. Structure reopens questions: moderate, by inference, since holding several options at once lowers attachment to any one (p. 558). Discussion closes questions: partial and mixed. Presidential's search for consensus stalled for a year, which is discussion failing to close anything, while a clear rule for closing worked. It gives no support to 'expertise narrows search'; if anything the experienced counsellor is a point for expertise, though that part did not hold up in Clark and Collins. Safe wording: 'In a study of eight computer firms, the teams that decided fastest used more information, not less, and compared more options at once.' Do not write 'research speeds up decisions'.

**Side of balance:** 

> A rule that decides between them, leaning to investigation done in advance: keep live information flowing all the time, compare a few options quickly, take experienced advice, then have a named person close the decision.

**Structural fix:** 

> Four practices taken from the paper. (1) Do the looking before the question arrives: a small set of live operational measures reviewed every week, so that a decision starts from current facts. (2) Put at least three options on the table at the same time, 'do nothing' included, and compare them side by side instead of testing a favourite until it fails. (3) Agree the closing rule in advance, 'consensus with qualification': seek agreement, and if it does not come, a named person decides after hearing everyone. (4) Ask an experienced person with no career stake in the answer to act as a sounding board. The first two have later survey support for speed; the last two were not supported in Clark and Collins, so present them as what these four firms did.

**Leadership action:** 

> Stop treating 'do we investigate or do we decide?' as the choice. Keep production, cost and delivery data current and in front of the team, so most questions can be checked in minutes. When an expert proposes an answer, ask for two other live options and compare them in the same meeting or document, with a short time limit. Say at the start who will decide if the team does not agree. Be wary of two warning signs from the slow firms: months of work on a single option, and a sudden snap decision when the deadline lands. Where a mistake would be hard to survive, do not treat speed as a virtue in itself (Shepherd et al.; Forbes).

### Site

**Overlap:** 

> No existing essay or article_ideas.md entry cites Eisenhardt (searched). It would add the 'speed' answer to 'The Expertise Trap' entry (2027-01-01). Light contact with 'Where the Speed Goes' (whether individual speed reaches the team) and 'Patch as Fast as You Can Prove It' (speed limited by proof). The Honeycomb entry (2026-12-30), with its pre-agreed reversal criteria, pairs well with agreeing a closing rule in advance. Athena (keeping a second option open) fits simultaneous alternatives. Little overlap with Measuring Yourself Against the Machine, The Chair of Memory, The Myth of the Heroic Developer or Cut the List, Not the Criticism.

### Other info

**Left out as uncertain:**

- counter_case
- replication_status

*Source file: results/Eisenhardt_1989_fast_decisions_use_more_information.json*

## Reversible and irreversible decisions

### Source

**Source and edition:** 

> (1) Bezos, J. P., 2015 Letter to Shareholders, Amazon.com, Inc. (published April 2016), section 'Invention Machine'. Read as Amazon's PDF: https://s2.q4cdn.com/299287126/files/doc_financials/annual/2015-Letter-to-Shareholders.PDF; also filed with the SEC: https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm. (2) Bezos, J. P., 2016 Letter to Shareholders, Amazon.com, Inc. (published April 2017), sections 'Resist Proxies' and 'High-Velocity Decision Making'. Read as Amazon's PDF: https://s2.q4cdn.com/299287126/files/doc_financials/annual/2016-Letter-to-Shareholders.pdf; web version: https://www.aboutamazon.com/news/company-news/2016-letter-to-shareholders. No DOI or journal. Supporting sources are cited in the fields where they are used.

### Content

**What it says:** 

> PRACTITIONER OPINION, not research: neither letter offers data, a method or a comparison for these claims. 2015 letter: large organisations fall into 'one-size-fits-all' decision making. Type 1 decisions are consequential and irreversible or nearly so (one-way doors) and should be made slowly, with deliberation and consultation. Type 2 decisions are changeable (two-way doors) and should be made quickly by high-judgment individuals or small groups. Bezos says most decisions are not Type 1, and that growing organisations drift into using the heavy process on most decisions, including many Type 2 ones, which costs speed, experimentation and invention. A footnote covers the opposite error: companies that habitually use the light process for Type 1 decisions 'go extinct before they get large', and he concedes 'undoubtedly some survivorship bias'. 2016 letter: four suggestions, introduced with 'We don't know all the answers, but here are some thoughts'. First, never use one process for everything; reversible decisions can use a light one. Second, most decisions should 'probably' be made with 'somewhere around 70%' of the information you wish you had; waiting for 90% is usually slow. This is tied to a condition that is often dropped when it is quoted: 'either way, you need to be good at quickly recognizing and correcting bad decisions'. Third, 'disagree and commit': someone with conviction but no consensus asks the others to gamble with them, and the boss should do it too. His example is an Amazon Studios original he doubted and backed anyway; he stresses that he stated a real disagreement and the team had a chance to weigh it. Fourth, spot true misalignment early and escalate it, because otherwise 'whoever has more stamina carries the decision'. The same letter warns under 'Resist Proxies' that process can become a proxy for the result, and says beta testing and research 'can help you find your blind spots' provided the owner already understands the customer. Two limits on how it can be used: the 70% figure is a rule of thumb, not a measurement, and it is stated for 'most decisions', not for two-way doors specifically. Neither letter explains how to tell which kind of door you are facing.

**Locator and quote:** 

> 2015 letter, 'Invention Machine', PDF p. 5: "Some decisions are consequential and irreversible or nearly irreversible – one-way doors – and these decisions must be made methodically, carefully, slowly, with great deliberation and consultation." And: "Type 2 decisions can and should be made quickly by high judgment individuals or small groups." Footnote 1, same page: "The opposite situation is less interesting and there is undoubtedly some survivorship bias." 2016 letter, 'High-Velocity Decision Making', PDF p. 3: "Second, most decisions should probably be made with somewhere around 70% of the information you wish you had. If you wait for 90%, in most cases, you're probably being slow. Plus, either way, you need to be good at quickly recognizing and correcting bad decisions." On disagree and commit, same page: "It's a genuine disagreement of opinion, a candid expression of my view, a chance for the team to weigh my view, and a quick, sincere commitment to go their way."

### Evidence

**Verification status:** 

> Primary opened: full text of both letters (Amazon PDFs; quotes checked against extracted text). Supporting papers: Gilbert and Ebert 2002 and Frey 1981 opened as full-text PDFs on gwern.net, relevant sections read; Bullens and van Harreveld 2016 abstract only (dare.uva.nl); Pindyck 1990/1991 abstract only, on IDEAS/RePEc, because https://www.nber.org/papers/w3307 refused the fetch with 403. Kennelly 2024 (abseil.io/fast/87) and Habibi 2026 (dev.to) opened, most of each read. The SEC filing index page returned 403, so the 2015 letter's exact filing date was not confirmed.

**Evidence strength:** 

> Practitioner opinion (CEO letters to shareholders). Should be labelled as such in the essay. Adjacent evidence is stronger but answers different questions: economic theory (Pindyck) and small peer-reviewed lab experiments (Gilbert and Ebert; Frey).

**Replication status:** 

> Not applicable to the letters: they make no empirical claim that has been tested, and no study was found that tests the Type 1/Type 2 rule or the 70% figure in organisations. Related research: (a) Theory agrees with the direction of the rule. Pindyck, 'Irreversibility, Uncertainty, and Investment' (Journal of Economic Literature 29(3), 1991, 1110-1148; NBER WP 3307, 1990) treats investments that are largely irreversible but can be delayed, 'allowing the firm to wait for new information' before committing. (b) Experiments show reversibility has a cost. Gilbert and Ebert (2002, JPSP 82(4), 503-514) found people who could swap a photographic print or art poster later liked it less than those who could not, yet 66.3% of 89 students preferred the changeable version (Study 2b). Bullens and van Harreveld's review (2016, Social and Personality Psychology Compass 10(10), 550-560, doi 10.1111/spc3.12268) says prior work links reversible decisions to lower post-choice satisfaction and more regret. (c) Frey (1981, Personality and Social Psychology Bulletin; 97 school students choosing a book) found a stronger preference for supportive information after irreversible choices than reversible ones. That effect is marginal: F(1,84) = 3.44 is reported as p < .05 but is about .07 two-tailed, and the measures on avoiding negative comments and on the rejected book were not significant.

**Conflict of interest:** 

> Yes. Bezos was Amazon's founder, CEO and a major shareholder, writing to shareholders, so the letters also promote the company's culture. He sold no decision-making consultancy. Of the critics, Kennelly writes on Google's Abseil site and Habibi is an independent blogger; no related product was seen on the pages read.

**Caveats:** 

> One executive's account of one very successful company, with no failed cases and no comparison; he admits survivorship bias himself, though only about the footnote claim. The two-way split is a simplification: 'nearly irreversible' already hints at a spectrum. It assumes people can classify the door correctly, and the confident expert is often the person doing the classifying, so the trap can move up a level to 'this is easily undone'. The 70% cannot be measured, since nobody knows the full amount of information they lack; that is the essay's own problem, unknown unknowns. Reversible in principle is not the same as reversed in practice: the rule needs someone to notice the decision was wrong. 'Disagree and commit' can be misused to shut down dissent, and the letter's example is a boss deferring to a team, not a boss overriding one. The lab studies concern prints, posters and books chosen by students, and measure liking or reading preference, not decision quality.

**Counter case:** 

> The strongest objection is that reversibility is neither fixed nor obvious. Saeed Habibi, 'Reversibility Decays: What Bezos's Framework Misses About Technical Decisions' (dev.to, 3 February 2026; practitioner opinion), argues that 'most decisions don't announce which type of door they are', that reversal cost grows as data and dependants accumulate, and that engineers confuse 'technically possible to undo' with affordable. Honeycomb's 25 November 2026 incident, as recorded in article_ideas.md (the report was not reopened here), is a useful complication: a revert was available, but the engineer who had tested the change thought reverting was the riskier move, and the report says the due diligence 'also increased our hesitation to revert it'. The authors no longer believe an earlier revert would have prevented the failure, so it shows hesitation at the door, not a proven cost. A second objection: cheap, fast choices still add up, and a team that never investigates small questions may never learn that one was large. Against this, Chris Kennelly (Abseil Performance Tip 87, 16 October 2024) keeps 'a strong prior that most software decisions are easy to reverse' and lists the exceptions: public APIs, new programming paradigms and data at rest.

### Argument

**Claim supported:** 

> Supports 'investigation and speed can coexist', as a clear and well-known rule rather than as evidence: spend investigation where being wrong is expensive to undo, and decide the rest quickly and watch the result. Strength: weak as proof, strong as a usable framing. It partly supports 'discussion closes questions' through the remark that unresolved disagreement is settled by stamina. It does not address 'expertise narrows search'; it hands Type 2 decisions to 'high judgment individuals', which trusts the expert. For the essay, the inference (ours, not Bezos's) is that an expert's quick answer is fine when it can be cheaply undone and someone is checking, and needs opening up when it cannot.

**Side of balance:** 

> A rule that decides between them: trust quick judgment for reversible decisions, investigate and consult for irreversible ones.

**Structural fix:** 

> From the letters: sort the decision before debating it, and use two processes, a light one owned by an individual or small group and a slow consultative one. State the disagreement, then commit. Escalate real misalignment instead of wearing people down. To repair the gaps, from the practitioner sources: ask what undoing it would actually involve, who would have to agree and whether the cost grows with time (Habibi); turn one-way doors into two-way ones with feature flags, limited visibility for new APIs, small-slice experiments and dark launches (Kennelly); and agree reversal criteria before shipping (a planned Honeycomb fix, per article_ideas.md). Our synthesis: a two-way door only counts as one if somebody has a date and a signal for checking it.

**Leadership action:** 

> Open a design discussion by asking 'what would it take to undo this in six months?' before asking who is right, and have someone other than the proposer answer. If it is cheap to undo, let the person who knows the area decide, and record the signal that would change the decision and when it will be checked. If it is not (public API, stored data format, data deletion, service and team boundaries), do not accept the first expert answer: ask for alternatives and time-boxed research, or spend the effort making it reversible first. When you disagree with the team on a reversible call, say so plainly and back them. Do not quote 70% as a finding, and do not use 'disagree and commit' to end a discussion in which the objection has not been heard.

### Site

**Overlap:** 

> No essay or article_ideas.md entry cites the 2015 or 2016 letters (searched for Bezos, two-way, one-way door, reversib, disagree and commit). Bezos is already quoted on the site, from the 2017 letter on memos, in the thought 'Spec Kit Wrote More Than Anyone Will Read'. Reversibility as a test for oversight already appears in 'Human-Directed Work in an AI-Accelerated Workplace' (governance boundaries by 'authority, consequence, and reversibility') and in one line of 'Measuring Yourself Against the Machine' ('small and reversible, so scale these steps to the change'), so keep this short and link rather than re-argue. Pairs with the Honeycomb revert idea in article_ideas.md and with Athena (keeping the second option open). Light link to 'Cut the List, Not the Criticism' through disagree and commit.

### Other info

**Left out as uncertain:**

- date

*Source file: results/Reversible_and_irreversible_decisions.json*

## Writing decisions down: design docs, RFCs and ADRs

### Source

**Source and edition:** 

> PRACTITIONER SOURCES: (1) Nygard, M. (2011). Documenting Architecture Decisions. Cognitect blog. https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions. (2) Ubl, M. (2020). Design Docs at Google. Industrial Empathy. https://www.industrialempathy.com/posts/design-docs-at-google/. (3) Rust RFC process: README.md and 0000-template.md, current master branch, https://github.com/rust-lang/rfcs. (4) Frazelle, J. and Cantrill, B. RFD 1: Requests for Discussion. Oxide Computer Company, https://rfd.shared.oxide.computer/rfd/0001 (current version), first shared at https://oxide.computer/blog/rfd-1-requests-for-discussion. (5) MADR template, https://adr.github.io/madr/. EMPIRICAL SOURCES: (6) Falessi, D., Cantone, G. and Becker, M. (2006). Documenting Design Decision Rationale to Improve Individual and Team Design Decision Making: An Experimental Evaluation. ISESE'06, pp. 134 onwards, ACM. https://art.torvergata.it/bitstream/2108/57816/1/2006_ISESE_FCB_DocumentingDecisionRationale.pdf. (7) Shahin, M., Liang, P. and Li, Z. (2014). Do Architectural Design Decisions Improve the Understanding of Software Architecture? Two Controlled Experiments. ICPC'14, ACM, doi:10.1145/2597008.2597139. https://typeset.io/pdf/do-architectural-design-decisions-improve-the-understanding-zprf213xxb.pdf. (8) Ahmeti, B., Linder, M., Groner, R. and Wohlrab, R. (2024). Architecture Decision Records in Practice: An Action Research Study. ECSA 2024, Springer LNCS 14889, doi:10.1007/978-3-031-70797-1_22. https://rebekkaa.github.io/files/2024_ECSA.pdf. (9) Buchgeher, G. et al. (2023). Using Architecture Decision Records in Open Source Projects: An MSR Study on GitHub. IEEE Access 11, 63725-63740, doi:10.1109/ACCESS.2023.3287654 (abstract). (10) Garcia de Santana Junior, E. et al. (2026). Architecture Decision Records: Adoption, Impact, and Developer Engagement in Open-Source Software. ICSA 2026 (abstract on the conference site). (11) Hoffmann, J. A., Gaissmaier, W. and von Helversen, B. (2017). Justifying the judgment process affects neither judgment accuracy, nor strategy use. Judgment and Decision Making 12(6), 627-641, doi:10.1017/S1930297500006744.

**Date:** 

> Nygard: 15 November 2011. Ubl: 6 July 2020. Oxide RFD 1: shared publicly 24 July 2020, since revised. Rust RFC README and template: living documents, read 2 January 2027. Falessi et al.: September 2006. Shahin et al.: June 2014. Hoffmann et al.: November 2017. Buchgeher et al.: 2023. Ahmeti et al.: 2024. Garcia de Santana Junior et al.: presented 26 June 2026.

### Content

**What it says:** 

> THE PRACTICES. Nygard proposes short records (one or two pages) kept in the project repository, one per significant decision, with five parts: title, context, decision, status and consequences. Context is to be value-neutral and name the forces in tension; consequences must include the negative ones. A reversed decision stays on file, marked superseded. His problem is the newcomer who meets an old decision and can only blindly accept it or blindly change it. IMPORTANT: his format has NO 'alternatives considered' section and no field for what would change the decision. He expects that 'the time to change old decisions will be clear from changes in the project's context'. Ubl describes Google design docs as informal documents written before coding, stressing trade-offs. 'Alternatives considered' is described as one of the most important sections. He puts a typical larger doc at around 10 to 20 pages and a mini doc at 1 to 3, and says to skip the doc when the solution is not ambiguous. He also suggests authors re-read their docs a year or two later and ask what they would decide differently. The Rust template asks for drawbacks ('Why should we *not* do this?'), rationale and alternatives including the impact of doing nothing, prior art and unresolved questions. A final comment period of ten calendar days must be open before the decision, and can be cancelled if substantial new arguments appear. Oxide's RFD 1 asks writers to document the viable options with benefits and drawbacks, allows timely rather than polished ideas, suggests 3 to 5 business days for comment, and says an RFD generally should not be merged if nobody else has read it. None of these four has an explicit field for what would change the decision. The closest found is the MADR template, whose optional 'More Information' section suggests recording if and when the decision should be revisited. THE EVIDENCE. Falessi et al. (2006): controlled experiment, 50 postgraduate Master's students in ten teams of five, a synthetic hospital project whose requirements had changed and whose original designers had left. Each student handled one decision with documented goals and alternatives and one without. Individually, correct decisions were 86% with the documentation and 64% without (Mann-Whitney p = 0.025). In teams they were 67% and 11% (p = 0.022). Decision time did not differ significantly (individuals 11 vs 10 minutes, teams 17 vs 19). Shahin et al. (2014): two small experiments, 10 experienced participants (6 academics, 4 from industry, mean 5.6 years) and 11 Master's students. Those given decisions and rationale with the architecture document scored better on design correctness in the experienced group (1.95 vs 1.35, p = 0.035, d = 1.63), not significantly among students (1.45 vs 1.00, p = 0.320, d = 0.63), and just significantly overall (p = 0.049, d = 1.04), with no significant time cost. Ahmeti et al. (2024): three months of action research in one company, seven interviews, surveys of six people before and nine after. ADRs helped with documentation culture, knowledge transfer and prioritisation; problems with distributed systems stayed open. Usage studies: Buchgeher et al. report low but growing adoption, with about half of adopting repositories holding only one to five ADRs. Garcia de Santana Junior et al. report that of 5,800 ADRs in a dataset of 921 repositories, about 3,674 (63%) were opened already marked accepted, and that links with project quality metrics were predominantly small correlations.

**Locator and quote:** 

> Nygard, Context: 'Without understanding the rationale or consequences, this person has only two choices', followed by 'Blindly accept the decision' and 'Blindly change it'. Nygard, Decision: 'All consequences should be listed here, not just the "positive" ones.' Ubl, Alternatives considered: 'this section is one of the most important ones as it shows very explicitly why the selected solution is the best given the project goals'. Ubl, When not to write a design doc: 'Writing design docs is overhead.' Rust template, Rationale and alternatives: 'What other designs have been considered and what is the rationale for not choosing them?' Oxide RFD 1, Insights to include: 'Document the viable options (or a subset of options if we can easily rule some out) and the benefits and drawbacks of each option.' Oxide RFD 1, opening, quoting IETF RFC 3: 'there is a tendency to view a written statement as ipso facto authoritative'. MADR, More Information: 'if/when it should be re-visited'. Falessi et al., abstract, p. 134: 'effectiveness significantly improves, while efficiency remains unaltered' (Tables 3 and 4 for the percentages). Garcia de Santana Junior et al., abstract: about 63% 'were opened directly with a status of "accepted" or equivalent, thereby bypassing the deliberative context that ADRs are intended to capture'.

### Evidence

**Verification status:** 

> Primary opened, full text: Nygard, Ubl, Rust README and template, Oxide RFD 1, MADR page. Primary PDFs opened and the relevant design, results and validity sections read: Falessi 2006, Shahin 2014, Ahmeti 2024. Abstract only: Buchgeher 2023 (via the DOAJ API; the JKU page returned 403) and Garcia de Santana Junior 2026 (conference site). Hoffmann 2017: Cambridge page opened through a summarising fetch tool, so re-open it before quoting. Secondary only (search summaries): Tang et al. 2008 and Tang et al. 2018, mentioned under replication_status; Springer, academia.edu and the Utrecht portal refused or redirected the fetch.

**Evidence strength:** 

> Practitioner opinion and process documentation for the four named practices. Beyond that, a thin peer-reviewed base: two small controlled-experiment papers, one single-company action research study, and two repository-mining studies. No study was found that tests whether teams writing design docs, RFCs or ADRs make better decisions in real work, and none that isolates an 'alternatives considered' or 'what would change this' section.

**Caveats:** 

> The practitioner sources describe and advocate; none measures outcomes. Nygard's support is an experience report covering a few months and six to ten developers. The experiments test READING a well-made record when requirements change, not WRITING one, so they support helping the next person reopen a decision, not the claim that writing improves the author's own thinking. In Falessi et al. the subjects were students on paper exercises, and 'correct' meant the most commonly chosen alternative, which the authors judged was also the most useful; the team figures should not be read as real-world error rates. Shahin et al. had 21 participants, an overall p of 0.049, and the first two authors as the graders. Ahmeti et al. rests on perceptions from one company with no control group. The mining studies cover open source only, and an ADR first committed as accepted may have been debated elsewhere (in a call or a pull request), so 63% does not prove that no discussion took place.

**Counter case:** 

> Three arguments. First, a record can be written after the fact to justify a choice already made, in which case it closes the question with more authority. The 63% of ADRs opened as accepted is consistent with that, and Oxide's own document warns, quoting RFC 3, that people treat written statements as authoritative. An expert can also fill an alternatives section with weak options. Second, having to explain your reasoning does not reliably improve judgment: Hoffmann et al. (2017; 144 and 110 participants) found that asking people to justify their judgment process changed neither accuracy nor strategy. Those were individual lab judgment tasks, not design decisions, but they undercut the easy assumption that writing forces better thinking. Third, it costs time. Ubl says so plainly and limits the doc to ambiguous problems, and half of the open source repositories that tried ADRs stopped at five or fewer.

### Argument

**Claim supported:** 

> 'Structure reopens questions': moderate support for the narrow version, that recorded goals, alternatives and rationale help later people decide better when circumstances change, without slowing that decision down. Weak support (practitioner accounts only) for the broader version, that writing alternatives down stops an expert settling on the first good-enough answer. 'Investigation and speed can coexist': modest support, from the unchanged decision times in both experiments (which exclude the time spent writing the record) and from the time-boxed comment windows at Rust and Oxide. It does not bear on 'expertise narrows search' directly.

**Side of balance:** 

> A rule that decides between them. Ubl's test is whether the solution is ambiguous, Rust's is whether the change is substantial, and Nygard's is whether the decision is architecturally significant. Below that line, trust the expert and build; above it, investigate in writing and then decide on a deadline.

**Structural fix:** 

> A one or two page decision record, opened as 'proposed' before the decision is settled, that has: the context and forces; at least two real alternatives plus doing nothing, each with the reason it lost; the drawbacks of the chosen option; the open questions; and a line saying what evidence would change the decision and when to look again. Put it through a fixed comment window (Oxide suggests 3 to 5 business days, Rust uses ten calendar days) with at least one reader other than the author. Supersede old records rather than deleting them. Note on attribution: the alternatives part comes from Google, Rust and Oxide, not from Nygard's ADR format, and the 'what would change this' line is an addition to all four, with only MADR's optional revisit note as a precedent.

**Leadership action:** 

> Set the threshold for when a written record is needed, and keep it high enough that routine work goes ahead on expert judgment. For decisions above it, ask to see the record while its status is still 'proposed', and send it back if the alternatives are straw men or if nothing is listed that would change the author's mind. Ask the most senior person to name the best case for the option they rejected. Close the comment window on time so that investigation does not become delay. When requirements change, start from the old record instead of from memory. As a cheap check on whether the practice is real, count how many records were first committed as already accepted.

### Site

**Overlap:** 

> No existing essay covers this directly. Closest entries in article_ideas.md: 'A strategy needs a list of what must stay true' (assumption register with triggers for reconsidering, which is the 'what would change this decision' line at strategy level) and 'The six-pager was the thinking, not the record of it' (writing as a forcing function, which the evidence here does not establish). It also touches 'The Chair of Memory' (knowledge that cannot be written down), as a limit on what a record can hold, and supplies a concrete fix for the 'Expertise Trap' entry's advice to agree in advance what would change your mind.

### Other info

**Left out as uncertain:**

- conflict_of_interest
- replication_status

*Source file: results/Writing_decisions_down_design_docs_RFCs_and_ADRs.json*

## Incident learning and the expert who will not revert

### Source

**Source and edition:** 

> A group of related sources. (1) Hebert, F., Schryver, M., & Fong-Jones, L. (2026). Incident Report: Ingestion Outage. Honeycomb blog. https://www.honeycomb.io/blog/incident-report-ingestion-outage. (2) Hochstein, L. (2026). Honeycomb Incident - Nov 25, 2026. Surfing Complexity. https://surfingcomplexity.blog/2026/12/27/honeycomb-incident-nov-25-2026/. (3) Hochstein, L. (2025). Fixation: the ever-present risk during incident handling. https://surfingcomplexity.blog/2025/09/20/fixation-the-ever-present-risk-during-incident-handling/. (4) Hochstein, L. (2026). How incidents can teach us about what's already working well. https://surfingcomplexity.blog/2026/05/02/how-incidents-can-teach-us-about-whats-already-working-well/ (text read on the blog's resilience category page). (5) Allspaw, J. (2012). Blameless PostMortems and a Just Culture. Code as Craft, Etsy. https://www.etsy.com/codeascraft/blameless-postmortems/. Version read: Allspaw's own repost, 'Learning from Failure at Etsy', https://www.kitchensoap.com/2013/09/30/learning-from-failure-at-etsy/. (6) Woods, D. D., & Cook, R. I. (1999). Perspectives on Human Error: Hindsight Biases and Local Rationality. In Durso, F. T., et al. (Eds.), Handbook of Applied Cognition (pp. 141-171). New York: Wiley. Version read: 38-page author manuscript, https://how.complexsystems.fail/citations/Perspectives_on_Human_Error.pdf. (7) Cook, R. I. How Complex Systems Fail. https://how.complexsystems.fail/.

**Date:** 

> Honeycomb report 7 December 2026 (incident 25 November 2026); Hochstein posts 20 September 2025, 2 May 2026 and 27 December 2026; Allspaw May 2012, reposted 30 September 2013; Woods and Cook 1999

### Content

**What it says:** 

> HONEYCOMB. US data ingestion had 42 minutes of severe degradation and then 10 minutes of complete unavailability. The on-call engineer had worked on the suspect change (a flag switching the Kafka client library) and had helped test it. Testing ran through six environments over weeks and showed 'only positive evidence'. The engineer was paged overnight, scrutinised the change, investigated for about 70 minutes, and left it on, because a revert might remove capacity the system needed to recover. Paged again at 14:02 UTC, they opened an incident and asked for more eyes on it. TWO MOMENTS MATTER. (a) The wrong alert: expecting a repeat of the night's problem, the engineer was looking at the previous night's alert, still on screen, which seemed to confirm the expectation. The incident commander (IC), newly caught up, noted production impact and pressed for urgency, and that discussion made the engineer see they were reading the wrong alert. (b) The revert: the engineer suspected the change at once but thought reversing it risky; the IC 'had less context and pushed for an expedited reversal'. Ingest degraded sharply at 14:32 and the flag was reverted at 14:50, after evidence pointing to it surfaced. The system stayed degraded, so all ingest was cut off at about 15:13 and restored at 15:23. The authors' explanation: the engineers had an evidence-based mental model, so acting against it needed more contrary evidence; the IC used recency (what changed?) and had a lower threshold. They say both approaches have value, and that they no longer believe an earlier revert would have prevented the failure. The change was a contributing trigger; weeks of CPU optimisation had raised in-flight traffic per instance by nearly 55% and hidden lock contention. HOCHSTEIN. His Honeycomb post explains the technical failure mode only and does not discuss the revert. His 2025 post is the relevant one: being wrong in the moment is unavoidable, but fixation is preventable, by pursuing several diagnostic and mitigation strategies in parallel with people of varied experience. His May 2026 post says that when a real expert misdiagnoses, the review should ask how they reached that conclusion, because it exposes their mental model. WOODS AND COOK. A review chapter. Fixation is failing to revise an assessment that was reasonable at first, by missing, discounting or reinterpreting discrepant evidence. Citing Woods et al. (1987), they report that it usually takes a person with a fresh point of view to break it. On hindsight: people who know the outcome judge the same decision more harshly and overestimate what was foreseeable, even when warned, and the label 'human error' should start an investigation, not end it. ALLSPAW. Engineers who can describe their actions, expectations and assumptions without fear of punishment supply the detail needed to understand the failure; fear produces silence, and latent conditions stay hidden.

**Locator and quote:** 

> Honeycomb, 'The construction of trust': "going through the due diligence of attempting to prove the changeset was safe also increased our hesitation to revert it." Same section: "Diversity of experience with the change being rolled out likely plays a useful role to force a reinterpretation of what is considered normal, surprising, or worth trying." Same section, the necessary caveat: "we no longer believe that flipping the flag earlier would have prevented the system from encountering the failure we saw". Woods and Cook, manuscript pp. 18-19 (not the book's page numbers): "it usually takes a person with a fresh point of view on the situation to break a team or individual out of a fixation (Woods et al., 1987)." Woods and Cook, manuscript p. 4: "the label 'human error' should serve as the starting point for investigating how systems fail, not as a conclusion." Hochstein (2025), 'Fixation' section: "The problem here is not searching for keys, but on searching for keys to the exclusion of other activities." Allspaw, 'A Blameless Post-Mortem': "The action made sense to the person at the time they took it, because if it hadn't made sense to them at the time, they wouldn't have taken the action in the first place." Cook: "Hindsight bias remains the primary obstacle to accident investigation, especially when expert human performance is involved."

### Evidence

**Verification status:** 

> Primary opened: Honeycomb report (full text; diagrams not viewed), Hochstein 2025 fixation post (full text), Hochstein December 2026 post (most of the text, and the whole text searched for revert, trust, hesitation and expertise, with no discussion of the revert), Hochstein May 2026 post (relevant passage), Woods and Cook manuscript (relevant sections), Cook's web text (relevant sections). Allspaw: the Etsy original refused the fetch (403 at https://www.etsy.com/codeascraft/blameless-postmortems/; the Wayback copy was also refused), so his own repost was read in full; he says it was first posted on Code as Craft. Secondary only: Woods et al. (1987), the source of the 'fresh point of view' finding; Allspaw's 2015 Lund thesis (read through Adrian Colyer's summary, https://blog.acolyer.org/2020/01/24/trade-offs-under-pressure-part-2/); Caplan et al. (1991) (read through AHRQ PSNet and Woods and Cook); the hindsight replications (abstracts or abstract excerpts only).

**Evidence strength:** 

> Mixed, and weaker than the cognitive experiments in this folder. Honeycomb: one company's self-analysis of one incident (case study). Hochstein and Allspaw: practitioner opinion. Woods and Cook: scholarly review chapter in an edited handbook, drawing on field and simulator studies. Hindsight and outcome bias, which they rely on, rest on peer-reviewed experiments.

**Replication status:** 

> The Honeycomb explanation is a single case and has not been tested elsewhere. No replication of the 'fresh point of view' finding was found; the original (Woods et al., 1987) was not opened. Hindsight bias: a meta-analysis by Guilbault et al. (2004) found a mean d of 0.39 across 95 studies, and no significant effect from manipulations meant to reduce it (as reported in Wu et al., 2012, Psychological Science 23, 1524, https://sites.pitt.edu/~swwang/papers/Hindsight.pdf). Direct replications of Fischhoff (1975) are split: Chen et al. (2021, Journal of Experimental Social Psychology) succeeded (N = 890, mean d = 0.60), while Seda et al. (preprint, n = 431, doi 10.31219/osf.io/x394e) found no difference in the main comparison and a small pooled effect (d = 0.12), and Pinto (2024) is recorded as failed (FORRT FLoRA Replication Atlas). Outcome bias in experts: Caplan, Posner and Cheney (1991, JAMA 265(15), 1957-60) had anesthesiologists rate 21 pairs of cases that differed only in outcome, and care with severe outcomes was about 30% more likely to be judged substandard (PSNet summary).

**Caveats:** 

> (1) Do not write that the expert refused to revert, or that the outage happened because of it. The engineer suspected the change immediately, asked for other perspectives and had a valid reason for caution, and the authors think the failure would have come anyway. This item's own title overstates the case. (2) The link between testing and hesitation is the authors' interpretation, hedged with 'it appears' and 'likely', and made after the outcome was known, so hindsight bias applies to this account too. (3) The report describes attachment built by testing a change, not expertise in general. The IC was also an expert (an SRE) who simply had less context on this change. (4) Pre-agreed reversal criteria are something Honeycomb says it will consider, not a practice it has shown to work. The article_ideas.md entry (12-30) calls it 'one planned fix', which is slightly too strong. (5) Hochstein's December post cannot be cited for the revert point. (6) Woods and Cook's fixation evidence comes from domains such as nuclear control rooms and anesthesia, not software. (7) Hochstein's fixation example is the Uvalde school shooting, which is a poor fit for this essay's tone. Use the argument, not the example.

**Counter case:** 

> The strongest counter comes from Honeycomb itself: the expert's caution was reasonable, an earlier revert would probably not have saved them, and the IC's suspicion of the latest change pointed at a trigger and not the underlying cause. 'What changed last?' is a shortcut too. Allspaw's study of an Etsy outage (2015 thesis, via Colyer) found it was the first heuristic engineers used, so it can narrow a search as surely as expertise does. Woods and Cook add that constantly switching attention is its own failure ('thematic vagabonding', after Dorner): not every signal matters, and someone has to keep a coherent picture. A fresh view also costs time to brief, and Hochstein concedes that parallel lines of inquiry raise coordination overhead. On learning afterwards, warnings about hindsight bias do little, so calling a postmortem blameless does not by itself make it accurate.

### Argument

**Claim supported:** 

> Structure reopens closed questions: moderate support, and the best practical illustration in this folder. Someone with less investment in the change (the IC) got the expert to look again and notice the wrong alert, which matches Woods and Cook's 'fresh point of view'. Expertise narrows search: moderate but qualified support, since the narrowing came from well-earned evidence about this change, and the expert kept investigating. Investigation and speed can coexist: moderate support from practice, since Honeycomb's IC split the work into three streams (Kafka, the ingest service, the configuration change) and Hochstein recommends parallel strategies. Discussion closes questions: this item argues the opposite, because here it was a discussion between people with different context that reopened the question.

**Side of balance:** 

> For a rule that decides between them. Honeycomb says both the expert's caution and the commander's readiness to revert have value at different times, and points towards agreeing reversal criteria in advance. Woods, Cook, Allspaw and Hochstein lean towards investigation.

**Structural fix:** 

> (1) Write reversal criteria before release: what signal, for how long, means we back out, and re-evaluate them regularly (Honeycomb says it will consider this for certain changes). (2) Separate the person who runs the incident from the person who knows the change best, and give the first one the standing to ask for a revert. Honeycomb is reviewing how it balances incident command and subject expertise. (3) Bring in someone who has not been part of the diagnosis and have them read the live evidence themselves. Woods and Cook suggest designing the team to ensure a fresh view. They also suggest a devil's advocate, but see the Nemeth item in this folder on why assigned dissent is weaker than the real thing. (4) Run mitigation and diagnosis in parallel, so a revert does not wait for the expert to be convinced. (5) In the review, ask the expert how they reached their conclusion and what finally changed it, without penalty, and record what they expected and assumed at the time.

**Leadership action:** 

> Before a risky release, ask the engineer who tested it: 'What would make you turn this off?' Write the answer down and give it to whoever will run the incident. During an incident, do not let the author of the change be the only person deciding whether to keep it, and check first that reverting really is safe, since the expert may know why it is not. Treat thorough testing as a reason to ship, not as a reason to dismiss new evidence. Afterwards, do not treat the expert's hesitation as the failure. Ask what made it sensible at the time, and change the conditions. Make it normal for the less informed person to press the question.

### Site

**Overlap:** 

> Direct overlap with 'Good testing made them slower to back out' in article_ideas.md (12-30), which uses the same report for the same point. If The Expertise Trap uses it at length, that idea should be merged or dropped. 'Software was unpredictable before the model was' uses the same incident for a different point. The Myth of the Heroic Developer already mentions Google's blameless postmortems. Tested on the Wrong Machine covers tests that missed a fault and what can still be undone. Light link to Athena (keeping a second option open). No overlap found with Measuring Yourself Against the Machine or Cut the List Not the Criticism.

### Other info

**Left out as uncertain:**

- conflict_of_interest

*Source file: results/Incident_learning_and_the_expert_who_will_not_revert.json*

## Do coding agents look around before they commit

### Source

**Source and edition:** 

> (1) Mehtiyev, T. and Assunção, W. (2026). Beyond Resolution Rates: Behavioral Drivers of Coding Agent Success and Failure. arXiv:2604.02547v1. https://arxiv.org/abs/2604.02547. (2) Kim, M., Wang, D., Cui, S., Farmahinifarahani, F., Zhuo, T. Y., Garg, S., Ray, B., Mukherjee, R. and Kumar, V. (2026). Coherence Collapse: Diagnosing Why Code Agents Fail After Reaching the Right Code. arXiv:2603.24631v2. https://arxiv.org/abs/2603.24631. NOTE: v1 was titled 'TrajEval: Decomposing Code Agent Trajectories for Fine-Grained Diagnosis'; cite the v2 title (TrajEval is the method's name). (3) Xu, Y., Li, C., Wang, Z., Yang, J. and Chen, T.-H. (2026). ECLoop: An Evidence-Conditioned Execution Layer for Coding Agents. arXiv:2607.28815v2, marked accepted at AAAI 2027 main track. https://arxiv.org/abs/2607.28815. v1 was titled 'Preventing Premature Commitment in Coding Agents with an Evidence-Conditioned Execution Layer'. (4) Konrad, P. M., Adam, T. L., Terrenzi, R. and Ayvaz, S. (2026). Architecture Without Architects: How AI Coding Agents Shape Software Architecture. arXiv:2604.04990v1. https://arxiv.org/abs/2604.04990. ADDED DURING RESEARCH: (5) Gloaguen, T., Mündler, N., Müller, M. N., Raychev, V. and Vechev, M. T. (2026). Coding Agents Don't Know When to Act. arXiv:2605.07769. https://arxiv.org/abs/2605.07769. (6) SWE-Debate: Competitive Multi-Agent Debate for Software Issue Resolution (2025). arXiv:2507.23348. https://arxiv.org/abs/2507.23348. (7) Twist, L. and Zhang, J. M. (2025, v2 2026). A Study of Library Usage in Agent-Authored Pull Requests. arXiv:2512.11589v2, accepted at MSR '26 Challenge Track. https://arxiv.org/abs/2512.11589.

**Date:** 

> Beyond Resolution Rates: 2 April 2026. TrajEval / Coherence Collapse: v1 25 March 2026, v2 26 May 2026. ECLoop: v1 30 July 2026, v2 7 December 2026. Architecture Without Architects: 5 April 2026. Coding Agents Don't Know When to Act: 8 May 2026. SWE-Debate: 31 July 2025. Library usage: 12 December 2025, v2 27 January 2026.

### Content

**What it says:** 

> SHORT ANSWER. There are two questions and the evidence only covers one. EXPLORING THE CODE: agents do look around, often a great deal. How much depends mostly on the model, and weaker ones edit first. CONSIDERING ALTERNATIVE APPROACHES: none of the four papers measures it, and three searches found no study that does. 'Agents don't look around' is therefore wrong as a flat statement, and 'agents don't weigh alternatives' is untested.
> 
> EXPLORING THE CODE. Beyond Resolution Rates analyses 9,374 trajectories from 19 agents (8 frameworks, 14 LLMs) on the 500 Python tasks of SWE-bench Verified. Across the 19 agents, a later first edit goes with a higher resolution rate (rho = +0.68, p < 0.001) and more patching in the first 10 steps with a lower one (rho = -0.78, p < 0.001). Claude 3 Opus edits at step 0 on average; Claude Opus 4.5 waits until about step 9.4. Across the six representative agents plotted, the timing hardly changes with the size of the fix, so the habit belongs to the agent and is not adapted to the task. The model matters more than the framework: agents sharing a recent Claude model agree on 85 to 93% of tasks. Looking was not always enough. On 12 small-patch tasks no agent solved, the best agent found the right file 12 times out of 12 and edited it in 10, and the authors attribute 10 of the 12 failures to architectural judgment, such as patching the symptom and not the cause.
> 
> TrajEval / Coherence Collapse covers 16,758 trajectories, 3 agent architectures and 7 models (GPT-5 family and Qwen3), on SWE-bench Verified and the multilingual PolyBench Verified. It reports over-exploration: agents inspect 8 to 12 times more files and 17 to 25 times more functions than the reference fix touched (v2, Appendix A.2; v1's abstract said 22 times more functions). On SWE-bench Verified, 60 to 69% of capable models' failures on SWE-Agent and OpenHands came after the agent had edited the right functions. In the 914 such SWE-Agent failures the largest theme (39.7%) was 'coherence collapse': the agent reached the right code, then thrashed or overwrote its own progress. In five cases it had written a patch identical to the reference and later destroyed it. On PolyBench, failing to find the right files was much more common (47.0% of SWE-Agent failures, against 19.3%).
> 
> ECLoop defines premature commitment as 'executing an edit or submission before the relevant evidence has been examined'. It is a layer that holds each edit or submission until task-specific evidence, such as having read the callers, appears in the log. On all 500 SWE-bench Verified tasks it raised the solve rate from 56.2% to 68.0% (GPT-5-mini) and 75.8% to 80.6% (MiniMax-M2.5) on mini-swe-agent, and from 40.4% to 50.8% and 74.8% to 79.8% on Codex CLI, all p < 0.001, with 1.4 to 12.1% fewer tokens.
> 
> DO THEY LOOK AROUND WHEN ASKED? Partly. In ECLoop's 100-task control test (GPT-5-mini), the baseline solved 47, putting the checklist in the prompt gave 56, a generic 'investigate more' hold 57, and the evidence-checked hold 68. Coding Agents Don't Know When to Act gave agents 200 tasks whose fix was already in place. They made unnecessary edits in 35 to 65% of cases. Telling GPT-5.4 mini to reproduce the issue first did not help (correct abstention 47.5%, against 60.5% with no extra instruction). Telling it to reproduce and also that doing nothing was acceptable raised this to 88.5% (Sonnet 4.6: 65.0% to 80.5%). On partly fixed issues that same prompt made the agents hold back too often.
> 
> ALTERNATIVE APPROACHES. Architecture Without Architects is a position paper arguing that agents pick frameworks, databases and integrations in seconds and leave no record of why. Its demonstration is three chatbots built with Claude Code from three prompts, run once each, giving 141, 472 and 827 lines of code. The prompts asked for different capabilities, so different systems are unsurprising. It does not test whether the agent considered or offered options. The nearest experimental evidence is SWE-Debate, a system that generates several candidate fault paths and debates them: removing the multiple paths cut its solve rate from 41.4% to 31.4%. Those are alternative places to fix a bug, not alternative designs.

**Locator and quote:** 

> Beyond Resolution Rates, abstract: 'agents that gather context before editing and invest in validation succeed more often, and these strategies are agent-determined rather than task-adaptive.' Section 4.2.2 and Figure 6 for the correlations, Figure 7 for stability by task size, Table 5 for the 12 unsolved tasks; Section 4.1.2: 'In every case, the agent correctly localizes the bug'. TrajEval / Coherence Collapse v2, Appendix A.2: 'Precision is uniformly low across stages and agents, indicating substantial over-exploration: agents inspect 8–12× more files and 17–25× more functions than necessary.' Abstract: 'The dominant failure of capable models is not localization'. Table 1 for failure stages, Table 2 for the taxonomy. ECLoop v2, Introduction: 'We call executing an edit or submission before the relevant evidence has been examined a premature commitment.' Section 4.4: 'the gains come from checking the evidence each task needs, not from making the agent wait.' Tables 1 and 2 for results, Table 5 for controls. Architecture Without Architects, abstract: 'These are architectural decisions, yet almost no one reviews them as such.' Section III: 'The intent is illustration, not experimental proof.' Coding Agents Don't Know When to Act, abstract: 'LLMs fall prey to an action bias: they choose to act even if inaction would be appropriate.' Table 1 for the prompt comparison. SWE-Debate, Table 2 (ablation).

### Evidence

**Verification status:** 

> Primary opened from arXiv PDFs. Main text read for Beyond Resolution Rates, ECLoop v2 and Architecture Without Architects. TrajEval / Coherence Collapse v2: main text through most of Section 4, limitations and the appendix passages quoted; v1 searched for the over-exploration claims only. Coding Agents Don't Know When to Act, SWE-Debate and the library study: abstract or introduction plus the specific results passages quoted, not read in full. No fetch was refused. ECLoop's AAAI acceptance comes from the arXiv comments field, not from the proceedings.

**Evidence strength:** 

> Mostly preprints. Beyond Resolution Rates is a large observational study (preprint). TrajEval / Coherence Collapse is a large observational study with two small intervention tests (preprint). ECLoop is a controlled benchmark experiment, reported as accepted at AAAI 2027, and is the only one of the four that tests a cause. Architecture Without Architects is a position paper with a three-prompt illustration. For exploring code: moderate. For considering alternatives: no direct evidence.

**Replication status:** 

> No independent replication of any of the four was found. Beyond Resolution Rates and TrajEval partly agree: both find that capable agents often reach the right code and still fail. They measure different things and do not directly conflict on exploration: one counts steps before the first edit, the other counts how much of the code viewed was in the final fix. Beyond Resolution Rates disputes earlier work (Majgaonkar et al., arXiv 2511.00197) that treated longer runs as a sign of failure: on the same task, successful agents took about 10% more steps (44.0 against 39.6). ECLoop's result held across two models and two scaffolds within one paper. Its finding that prompting helps less than checking is in line with Coding Agents Don't Know When to Act, where a 'reproduce first' instruction alone did not help GPT-5.4 mini.

**Conflict of interest:** 

> Beyond Resolution Rates, ECLoop and Architecture Without Architects: university authors; ECLoop's authors are evaluating their own tool. TrajEval / Coherence Collapse: eight of nine authors are at AWS AI Labs (the ninth did the work as an intern there), and Amazon sells coding agents; the paper tests GPT-5 and Qwen models and no Amazon model. SWE-Debate's authors also evaluate their own system.

**Caveats:** 

> (1) Almost all of this is bug fixing on well-specified issues in open source repositories, mainly SWE-bench Verified (12 Python projects). There the issue names the problem and tests define success, so choosing between designs barely arises. It says little about greenfield work or architecture. (2) The +0.68 and -0.78 correlations are across 19 agents and do not control for model strength. Newer, stronger models both wait longer and solve more, so the paper does not show that making an agent wait would help. Its within-task controlled comparison is reported for run length, not for first-edit timing. (3) First-edit timing was only measured within the first 10 steps. (4) 'Over-exploration' is measured against the functions changed in the reference fix. Reading callers and tests counts as excess, so the ratio does not show that the reading was wasted. (5) ECLoop checks that evidence was viewed, not that it was understood. Its conditions are written by a language model which may share the agent's blind spots, and the control comparison used 100 tasks and one model. It did not cover feature work. (6) ECLoop does not measure how often premature commitment happens. (7) The architecture demonstration varied the requested capabilities, ran each prompt once and used one tool. (8) The models age quickly; several in Beyond Resolution Rates date from 2023 and 2024. (9) Finding no study of alternatives reflects three web searches, not a systematic review.

**Counter case:** 

> Against 'agents are narrow and do not look around': TrajEval finds them reading 17 to 25 times more functions than the fix touched, and for capable models the main failure comes after they have found the right code. The strongest agents in Beyond Resolution Rates already hold off editing for about nine steps, and the effect of the framework shrinks with each model generation, so the habit may fade as models improve. Against 'agents fall back on a narrow default stack': Twist and Zhang mined 26,760 agent-written pull requests and found 3,988 distinct external libraries, and new dependencies in only 1.3% of pull requests. They call the range 'surprisingly diverse' (in existing projects, where much of the stack is already chosen). On whether extra reading is a fault at all: v1 of TrajEval found that reaching the right code predicted success far better than avoiding excess reading, so over-exploration costs tokens more than it costs results. Against asking for more investigation in general: ECLoop's generic hold did worse than its targeted one while stopping more actions (125 against 74).

### Argument

**Claim supported:** 

> Investigation and speed can coexist: moderately supported for bug fixing. ECLoop solved more tasks with slightly fewer tokens, though on average wall-clock time rose from 1.5 to 1.9 minutes in the one configuration reported. Structure reopens questions: moderately supported, since a check that holds the edit beat the same checklist in the prompt (68 against 56 of 100). Lee's claim that agents are fast but narrowly focused on the problem at hand: partly supported, and it needs rewording. They read widely within the repository. The support is that they stay inside the task as given: they edit code that needs no change, they patch the symptom when the cause is elsewhere, and they do not adapt their approach to the size of the task. The claim that they do not weigh alternative approaches is plausible and untested, so it should be presented as Lee's judgment. Nothing here supports 'expertise narrows search'; that link to coding agents is an analogy.

**Side of balance:** 

> For a rule that decides between them: require specific evidence before a commitment, and not more investigation in general.

**Structural fix:** 

> Put the check at the point of commitment and make it specific. ECLoop's version is to hold the edit until named evidence (callers, related implementations, tests) has been seen, with a limit of three holds so work does not stall. Coding Agents Don't Know When to Act adds that the instruction must say that making no change is an acceptable result. Architecture Without Architects proposes recording prompt choices and agent decisions in ADRs, and flagging changes such as a new database dependency for review; these are proposals and were not tested. A step where the agent must lay out two or three approaches before a person picks one fits Lee's periscope idea, but no source here tests it.

**Leadership action:** 

> Separate two instructions that are easily confused. 'Read the code first' is something stronger agents largely do already. 'Show me other ways to solve this, and what each would cost us later' has to be asked for, and a person should make that choice, because the agent works within the task it was given. Spend that effort on choices that are hard to undo, such as a framework, a data store or a service boundary, and not on every bug fix. Where a check matters, enforce it with a hook or a review gate and do not rely on a line in the prompt. Tell agents that 'no change needed' is a good answer. The first two points are judgment; the last two have some experimental support.

### Site

**Overlap:** 

> None of the four main papers is cited in article_ideas.md, src/ or research/ (searched by arXiv number). Nearby: the essays 'The Contextual Anchor' (contextual-anchor-ai-coding-agents.md), 'Checking Isn't Catching' and 'What It Takes to Trust Agent Output', and the ideas entry 'Half the instructions, followed half the time', which also concerns agents not following process instructions. The Athena essay (keeping the second option open) is the natural callback for alternatives. 'Measuring Yourself Against the Machine' is about engineers judging themselves against agents, so overlap is low.

*Source file: results/Do_coding_agents_look_around_before_they_commit.json*

## Language models and the Einstellung effect

### Source

**Source and edition:** 

> Three named sources. (1) Haq, S., Chhaya, N., Pandey, P. and Bhattacharya, P. (2025). Is your LLM trapped in a Mental Set? Investigative study on how mental sets affect the reasoning capabilities of LLMs. arXiv:2501.11833v1, https://arxiv.org/pdf/2501.11833. (2) Kim, J., Podlasek, A., Shidara, K., Liu, F., Alaa, A. and Bernardo, D. (2025). Limitations of large language models in clinical problem-solving arising from inflexible reasoning. Scientific Reports 15, 39426, doi:10.1038/s41598-025-22940-0, https://www.nature.com/articles/s41598-025-22940-0; preprint arXiv:2502.04381v1. The preprint calls the benchmark M-ARC, the journal version mARC-QA. Cite the journal version. (3) Shidara, K., Prem, P., Kim, J., Podlasek, A., Liu, F., Alaa, A. and Bernardo, D. (2026). Advances in LLM Reasoning Enable Flexibility in Clinical Problem-Solving. arXiv:2601.11866v1, https://arxiv.org/pdf/2601.11866. Found while checking, and needed to answer the 'newer models' and 'code' questions: (4) Chen, W., Zhu, Z., Huang, G. and Wang, W. (2026). MedEinst. arXiv:2601.06636v1. (5) Jang, D. et al. (2025). Reasoning Model is Stubborn. arXiv:2505.17225v1. (6) Zhang, L., Chen, W. et al. Evaluating Harmful Memorization in LLM Code Generation. arXiv:2503.02296v3 (26 October 2026; earlier versions had different titles and a different metric, so cite v3). (7) Vigraham, S. (2026). When Context Hurts. arXiv:2605.04361v1. (8) Xu, Z. et al. (2026). Experience Rot: Experienced Agents Fail Where Novices Succeed. arXiv:2611.20922v1.

**Date:** 

> (1) 21 January 2025. (2) Preprint 5 February 2025; journal version 11 November 2025. (3) 17 January 2026. Supporting: (4) 10 January 2026; (5) 22 May 2025; (6) v3 26 October 2026; (7) 5 May 2026; (8) 16 November 2026.

### Content

**What it says:** 

> SHORT ANSWER. Do models stick to a familiar strategy? Often, yes, on tests built to tempt them. Do newer models still do it? Disputed: one benchmark says the best reasoning models have caught up with physicians, another published the same month says frontier models still fall for the trap about half the time. Does it cover code? None of the three named papers does. Separate work does, on small functions, design discussions and tool calls, but not on a coding agent working in a real repository.
> 
> (1) Haq et al. Twelve school arithmetic problems (six 'complex', six 'shortcut', such as 7+5+9=7+?), three models (Llama-3.1-8B, Llama-3.1-70B, GPT-4o), shown in either order. The result does not show what the title suggests. Seeing the long-method problems first did not generally hurt the shortcut problems: with step-by-step prompting, exact-match scores went from 0.50 to 0.66 for both Llama models and stayed at 0.66 for GPT-4o. The only drop was Llama-3.1-8B without step-by-step prompting, 0.16 to 0, which is one problem out of six. Order never changed the number of steps. The authors call it a mental set because step-by-step prompting made models take three steps where a person needs one, but that is what the prompt asks for.
> 
> (2) Kim et al. 100 author-written multiple-choice medical questions, each with a familiar cue pointing to a wrong answer. Example: a patient with no brain who takes blood thinners; the tempting answer treats a brain bleed. Five physicians averaged 66%. The best models in the journal version were DeepSeek-R1 52%, DeepSeek-V3 50%, Gemini 1.5 Pro 50% and o1 48%; physicians were significantly better than every model (p < 0.05). Models were also overconfident. Physicians were caught too: a majority got 20 of the 100 questions wrong.
> 
> (3) Shidara et al., largely the same team, same 100 questions and the same 66% human score (95% CI 55 to 75). Strong reasoning models at the highest effort setting had closed the gap. Claude 4.1 Opus scored 75.1% (CI 73.8 to 76.3). It, Gemini 2.5 Pro, GPT-5.1 and Grok-4-Fast-Reasoning were not significantly different from physicians. Non-reasoning models still did poorly. On the 20 questions most physicians missed (physician accuracy 36%), Claude 4.1 Opus was confidently right on 55% and confidently wrong on 25%.
> 
> AGAINST THE 'FIXED IN NEWER MODELS' READING. (4) MedEinst tested 17 language models on 5,383 paired cases across 49 diseases, where changing the key evidence flips the diagnosis. Among cases whose ordinary version the model got right, it fell for the altered version 51.87% of the time for GPT-5, 60.90% for Gemini 2.5 Pro and 42.98% for Claude Sonnet 4.5. (5) Jang et al. altered well-known maths problems and puzzles (164 items) so the usual method no longer applied. Turning reasoning on often made models worse: on puzzles Qwen3-32B fell from 67.66% to 37.19% and Claude 3.7 Sonnet from 73.28% to 52.81%. Gemini 2.5 Flash barely moved.
> 
> CODE AND AGENTS. (6) Zhang et al. changed one piece of core logic in 378 MBPP+ and 1,140 BigCodeBench tasks so they looked familiar but needed a different solution. Larger models coped with the easy set: Qwen-2.5-32B showed no drop. On the harder set the drop persisted: Qwen-2.5-32B went from 44.0% to 27.0%, a relative fall of 39%, against about 8% when the prompt was only reworded. Llama-4 Maverick also fell 39.5% in relative terms. Similarity to the old solution was modest (about 0.24 for Llama-4), so not all of this is copying the familiar answer. (7) Vigraham ran teams of five Claude Sonnet 4 agents on ten software design tasks, 20 runs each. Asked to design a rate limiter with no added context, they discussed 3.3% of the known trade-offs and built the standard token bucket; on an LRU cache they covered 54%. He attributes the difference to whether one dominant answer exists in the training data. A list of rejected alternatives raised rate-limiter coverage to 70%. An unrelated document also raised it, by 36 points. On tasks where agents already explored, a previous team's transcript cut coverage, by 22 points on a Kubernetes operator. (8) Xu et al. gave six models a tool task, then silently changed one detail of the tool. Where the documentation was incomplete, success was 63% with no experience, 100% with valid experience and 23% with out-of-date experience. Agents copied their earlier call, often while the new definition was in front of them, and reported success. This paper cites Bilalić et al. 2008 as a human parallel and says it notes 'the resemblance in behaviour only'.

**Locator and quote:** 

> (1) Section 5, Results, p. 4, and Tables 1 and 2: 'these in-context examples do not influence the number of steps needed to reach the final solution.' (2) Journal version, Results: 'Human performance was significantly higher than the performance of each respective LLM (paired bootstrap...)'; scores in the Figure 2 caption. Preprint abstract: 'the Einstellung effect—the fixation of thought arising from prior experience'. (3) Abstract: 'strong reasoning models avoided Einstellung-based traps more often than weaker reasoning models, achieving human-level performance on mARC.' Scores in Section 3 and Figure 2; the human-miss set is on p. 4. (4) Table 1 and Section 5.2. (5) Tables 2 and 3; abstract: 'these models often override clearly stated conditions and default to habitual reasoning trajectories'. (6) Tables 4 and 8; Limitations: the diagnostic 'does not directly evaluate repository-level software engineering settings'. (7) Section 4.1 and Table 1: 'Rate limiter teams discuss virtually no tradeoffs'. (8) Abstract: 'Experienced agents copy their earlier call instead of checking the current interface, even when the tool definition shows the change.' The dash in the quotation from (2) is in the original; do not carry it into site copy.

### Evidence

**Verification status:** 

> Primary opened for all three named papers: full text of (1) and (3); for (2), the preprint main text and the results, limitations and declarations of the Scientific Reports version. Supplementary files for (2) not opened. Supporting papers opened as PDFs and read in part: abstract, main results tables and limitations for (6), (7) and (8); abstract and results for (4) and (5).

**Evidence strength:** 

> Mixed, mostly preprints. (2) is a peer-reviewed benchmark study. (1), (3), (4), (5), (6) and (7) were read as arXiv preprints with no journal reference listed, as was (8), most of whose conditions were preregistered. (1) is too small to carry a claim. All are benchmark or simulation studies, not field studies.

**Conflict of interest:** 

> (1) Two authors are affiliated with Hyperbots Inc; no declaration in the paper. (2) 'The authors declare no competing interests.' (3) Academic authors; no declaration seen. (4) The authors propose their own agent, which scores best on their own benchmark. (7) Single author at Meta. (8) Three authors at eBay. None of those read appears to be selling a product based on the finding.

**Caveats:** 

> The word Einstellung is borrowed. In people it means a method that worked earlier blocks a better one. In (2), (3) and (4) it means a common pattern from training beats the details in the question, and the authors of (2) and (3) say they have not yet validated that their test measures Einstellung. mARC is 100 deliberately odd questions, compared with five physicians, and the authors say such cases are unlikely in practice. It tests wrong answers, not good-enough ones, so it does not match the chess finding that matters most to this essay (a decent first move hiding a better one). The mARC questions and code are public, so newer models may have seen them in training; that is our concern, and (3) does not discuss it. Code evidence: (6) is single functions and older open models, not current frontier ones, and a performance drop can have other causes. (7) is one model, judged by the same model against the author's own list of trade-offs, and it measures what was discussed, not whether the design was good; he says the effect likely does not apply to implementation or debugging. (8) is synthetic services with one change each. None measures whether an agent in a real codebase missed a better approach.

**Counter case:** 

> The strongest case against is the follow-up by the original team: the best reasoning models matched physicians on the same test within about a year, and did better than them on many questions where most physicians went wrong. On that evidence a strong model is a useful check on a stuck human. Larger models also adapted well to altered easy coding tasks. And familiarity usually pays: in Xu et al., valid experience lifted success from 63% to 100%. Against the coding-agent version of the argument, there is no direct test at repository level, so 'agents are narrowly focused' has to rest on other sources or on experience.

### Argument

**Claim supported:** 

> Supports 'expertise narrows search' by analogy only, and moderately: systems that know the common pattern can follow it past evidence in the question. Supports Lee's new angle (the nearest answer wins because it is convenient) best through Vigraham's rate-limiter result and Xu et al., not through the three named papers. Supports 'structure reopens questions' weakly to moderately: naming rejected alternatives widened discussion on the task with a default answer, and checking the result after writing worked, at more than twice the model calls. Does not support 'AI models are trapped in a mental set' as a flat statement, nor 'newer models have solved it'. Safe wording: 'Models can be pulled towards the familiar answer too. The newest ones resist it better on one medical test and still fall for it on another. Nobody I found has tested it on a coding agent in a real codebase.' Do not use Haq et al. as evidence of the effect.

**Side of balance:** 

> A rule that decides between them: use the familiar answer when the situation is the same, and check when something has changed or when one default answer dominates. It leans towards investigation before committing.

**Structural fix:** 

> Before an agent starts on a design choice, have it (or a person) name the alternatives and why each was rejected. Vigraham's cheap diagnostic is to run the task once with no added context and see whether the agents consider any options; if they go straight to one answer, add alternatives, and if they are already exploring, do not hand them the last team's transcript. When reusing a past solution, check the current interface and read back the result: Xu et al. found announcing the change barely helped, while checking the outcome did. Applying these to team practice is our inference.

**Leadership action:** 

> Ask for the options before the code. For a decision that is costly to undo, require a short list of approaches considered, including one the agent did not propose, before implementation starts. Be most suspicious when the agent and the senior engineer agree at once on a textbook answer, since both may be drawing on the same common pattern (our inference). Do not assume a newer model or a higher reasoning setting removes the need, and do not treat 'done' from an agent as evidence that it checked.

### Site

**Overlap:** 

> No essay or article_ideas.md entry uses these papers. Closest: the Expertise Trap entry (2027-01-01), which already cites Bilalić 2008 and Sheridan and Reingold 2013, and the sibling item 'Do coding agents look around before they commit', which should carry the main coding-agent evidence. Near neighbours in article_ideas.md are 'The agent believed the docs over the code' and 'Tell it not to open the file' (agents misled by context). Little overlap with Measuring Yourself Against the Machine; the Athena essay connects through keeping the second option open.

### Other info

**Left out as uncertain:**

- replication_status

*Source file: results/Language_models_and_the_Einstellung_effect.json*

## Cognitive biases in LLM-assisted software development

### Source

**Source and edition:** 

> Zhou, X., Saghi, Z., Sabouri, S., Pandita, R., McGuire, M., & Chattopadhyay, S. (2026). Cognitive Biases in LLM-Assisted Software Development. ICSE '26 (48th IEEE/ACM International Conference on Software Engineering), Rio de Janeiro, pp. 2440-2452. doi:10.1145/3744916.3773104. Version read: arXiv 2601.08045v1, https://arxiv.org/pdf/2601.08045. ICSE publication confirmed on Crossref. Companion sources opened for the 'fewer options' question: (a) Jackson, Cha, Prikladnicki & van der Hoek (2026), The Role of LLMs in Collaborative Software Design, FSE Companion '26, pp. 1783-1792, doi:10.1145/3803437.3806702, read as arXiv 2604.09120v1; (b) Jackson, Liebel, Prikladnicki & van der Hoek (2026), Exploring Creativity in Human-Human-LLM Collaborative Software Design, arXiv 2604.24373v1 (same dataset as a); (c) Zamfirescu-Pereira et al. (2025), Beyond Code Generation (the Pail IDE), CHI '25, doi:10.1145/3706598.3714154, arXiv 2503.06911v1; (d) Exarhakos, Cheng & Guo (2026), EvoGraph, arXiv 2604.18883v1; (e) Gehringer & Bhandari (2026), LLM Conversation Transcripts in Software Engineering, ASEE, https://peer.asee.org/60014.pdf; (f) Chattopadhyay et al. (2020), A Tale from the Trenches, ICSE 2020, https://par.nsf.gov/servlets/purl/10289961.

**Date:** 

> arXiv 12 January 2026; ICSE '26, 12-18 April 2026. Companions: March 2025 (Pail), April 2026 (both Jackson preprints, EvoGraph), July 2026 (FSE Companion).

### Content

**What it says:** 

> DESIGN. 14 people (7 students, 7 professionals) were each watched for one hour on Zoom, thinking aloud while working on their own personal or open-source project with an LLM of their choice, followed by a 15-20 minute interview. Mostly ChatGPT (10) and GitHub Copilot (5); the dominant mode was chat, not autonomous agents. Researchers split the recordings into 2,013 actions, 808 of them involving an LLM, and labelled each action by hand against bias categories. A separate survey of 22 developers on Prolific asked how common and harmful scenario versions of each bias seemed. HOW BIASES WERE OBSERVED: by researcher judgement about what someone did and said, settled by negotiated agreement. No experiment, no comparison group, no randomisation. The 15 categories were built from 239 listed biases (from a mapping study and Wikipedia's list) cut to 90 with a cognitive psychologist. RESULTS. 48.8% of all actions (983 of 2,013) and 56.4% of LLM actions (456 of 808) were labelled biased. Our arithmetic from the same counts gives 43.7% (527 of 1,205) for non-LLM actions. Most frequent in LLM actions: instant gratification (156 actions, 19.3%) and suggester preference, meaning trusting the tool's suggestion because of its source (102, 12.6%). Fixation, defined as anchoring effort on initial assumptions despite new information or contradictory evidence, was labelled on 76 LLM actions across 7 of 14 people. WHAT THE REVERSED-ACTION FIGURES MEAN. A reversed action is one later undone, redone or discarded. It is a proxy for wasted steps, not for a bad design or a defect. 29.5% of LLM actions were reversed (238 of 808) against 22.2% of non-LLM actions (267 of 1,205, our arithmetic). The 43.4% figure is 33 of the 76 fixation-labelled LLM actions: it does not mean 43% of developers fixated, or that 43% of AI work was undone. The other LLM actions were reversed 28.0% of the time (205 of 732, our arithmetic). Being biased in general did not predict reversal within LLM actions (29.8% of biased ones against 29.5% of all); only fixation and familiarity preference showed a significant link, and for familiarity the rate was 28%, slightly below average, so that link is not evidence of more reversals. FEWER OPTIONS? This paper did not test it. It never counted options considered. Fixation here includes things like re-running the same failing cell while blaming the environment, when the file path was wrong. CLOSEST DIRECT EVIDENCE FOUND. Jackson et al.: 18 pairs of US software professionals (36 people, average 11 years' experience) had 90 minutes to design a bicycle-parking app with optional access to ChatGPT 3.5 Turbo. 16 pairs used it. Starting from its answer 'anchored the design early, thus curtailing exploration of alternatives', and 'only three pairs sought alternatives'. This is the nearest thing to the essay's claim, but it is observational with no no-AI control condition. Student transcripts from a software design course (Gehringer & Bhandari, 70 prompts) point the same way: 77% of prompts asked for a direct fix or artefact, and students rarely used the LLM to explore alternatives. NO controlled experiment comparing how many options developers consider with and without AI was found. EVIDENCE THAT AI WIDENS OPTIONS. Pail (11 participants, no control group): an IDE that deliberately generates alternatives and surfaces hidden decisions; every participant found at least one alternative they had not considered that influenced their work, though they struggled to keep up with the information. EvoGraph (20 participants, within-subjects): a branching history made trying and comparing alternatives easier, by self-report, than a linear AI assistant. Jackson et al.'s creativity analysis: of 29 creative elements in the final designs, 9 came directly from the LLM and 5 from human-LLM interplay, against 15 from people. Read together, a plain chat that returns one answer tends to narrow; a tool or prompt built to return several can widen.

**Locator and quote:** 

> Zhou et al., section 7.2: "Fixation (CB6) biases emerged in 76 LLM interactions, with 33 reversed (43.4%), affecting seven participants" and "Developers anchored on initial solutions despite contradictory evidence." Section 3.3 defines reversal actions as "actions that developers need to undo, redo, or discard at a later time". Section 7.1: "Among LLM actions, 456 out of 808 (56.4%) involved at least one cognitive bias". Jackson et al. (arXiv 2604.09120), section 4.3.1: "Using the response as a starting point, while beneficial as pairs 'didn't have to start from scratch' (P16b), anchored the design early, thus curtailing exploration of alternatives. Only three pairs sought alternatives". Jackson et al. (arXiv 2604.24373), section 5.1: "when using an LLM, it is important to consider multiple alternatives before selecting a solution. This reduces the risk of anchoring on the first solution that we observed in this study." Pail (arXiv 2503.06911), introduction: "100% of participants find at least one unconsidered alternative that influenced their design work".

### Evidence

**Verification status:** 

> Primary opened: full text of the main paper (arXiv v1; the ACM version was not compared, and the supplementary materials were not opened). Companions: the FSE Companion paper read in full, the creativity paper read nearly in full, and the relevant sections of Pail, EvoGraph, the ASEE paper and the 2020 ICSE study. The University of Southampton repository copy of the FSE paper refused the fetch (https://eprints.soton.ac.uk/id/eprint/511642/), so the arXiv copy was used.

**Evidence strength:** 

> Peer-reviewed observational field study with a small confirmatory survey (ICSE 2026). Good for showing that fixation happens and what it looks like; weak for how often, and it cannot show that AI causes it. Companions: peer-reviewed exploratory lab study (FSE Companion), peer-reviewed tool study (Pail, CHI), preprints (creativity paper, EvoGraph), education conference paper (ASEE).

**Replication status:** 

> No replication of the 2026 study found. It partly repeats Chattopadhyay et al. (2020), by two of the same authors, which used the same reversal measure on 10 developers before LLMs. The share of actions labelled biased was almost the same (45.72% of 2,084 then, 47.14% of 2,013 now, on the same older categories), which does not suggest developers as a whole became more biased. The reversal results differed sharply: 79.64% of biased actions were reversed in 2020 against 27.08% in 2026, and the overall bias-reversal link was no longer significant (p = 0.058). The authors take this as a sign that the old categories miss LLM-specific biases; it could equally mean the measure is unstable across studies. The Jackson lab finding of early anchoring is independent, convergent support from a different team and method. The two Jackson papers share one dataset and must not be counted twice.

**Conflict of interest:** 

> Low. Four authors are at the University of Southern California, one at the Naval Postgraduate School, and one (Pandita) at GitHub Research, whose employer sells Copilot; the findings do not flatter such tools. Pail has a Google DeepMind co-author, and both Pail and EvoGraph were evaluated by the people who built them.

**Caveats:** 

> (1) Fourteen people, one hour each, with 2,013 actions treated as independent in the chi-square tests. Actions by the same person are related, so the p-values look stronger than they are. (2) The fixation result rests on 33 reversed actions from 7 people. Its reported p is 0.0075; the paper does not state the corrected threshold for the per-category tests, and a Bonferroni correction across all 13 observed categories would need about 0.004, which it would miss (our calculation). (3) Labels were agreed by discussion; no inter-rater figure or blinding to reversal status is reported. Since fixation is defined as persisting against contradictory evidence, some link with later undoing is close to built in. (4) LLM and non-LLM actions are different kinds of work, so the higher rates do not show that the LLM caused the bias. People may reach for it on harder problems. (5) The abstract misstates its own number: it says LLM interactions 'account for 56.4% of these biased actions', but the body shows 56.4% of LLM actions were biased; LLM actions are 46.4% of biased actions (456 of 983). Quote the body, not the abstract. (6) Chat and autocomplete, not coding agents, so it says nothing direct about agents. (7) Reversal is not simply harm: undoing can be healthy correction, and the authors call it a lower bound. (8) Jackson et al. used GPT-3.5 Turbo in 2023-24 on a small greenfield task, had no control, and did not assess design quality. 'Only three pairs sought alternatives' refers to re-asking for a different answer; five pairs used the LLM to explore the solution space in some way, so do not write that only three pairs considered alternatives. (9) The paper does not compare experts with novices, so it is not evidence about expertise.

**Counter case:** 

> The strongest counter is that AI can supply options people would have missed. All 11 Pail users met an alternative they had not considered and that influenced their work, and about half the creative elements in the Jackson designs (14 of 29) involved the LLM. Professionals in that study also rarely took output as given: they checked, edited and cherry-picked it, and reviewing it exposed gaps in their own designs. Cheap code also makes a second prototype affordable, although no measured evidence was found that developers use the saving that way. Second, anchoring predates AI: fixation was among the biases recorded in the 2020 study of developers without LLMs, and the overall biased share then was about the same. Against the counter-case: the widening appears mainly where a tool or an open prompt asked for alternatives, and both pairs who did not use the LLM had creative elements in their designs while 5 of the 16 LLM pairs had none (too few pairs to conclude anything).

### Argument

**Claim supported:** 

> Supports 'the convenient first answer narrows the search', the AI version of 'expertise narrows search', at a moderate to weak level. Safe wording: researchers watching developers work with LLMs saw them anchor on a first answer, and in one design study using the LLM's answer as a starting point cut short the look at alternatives. Not safe: 'AI makes developers consider fewer options', stated as a measured effect. It also gives moderate support to 'structure reopens questions', since tools built to show alternatives did surface new ones. It does not support any claim that experts are more or less prone to this.

**Side of balance:** 

> For investigation: get alternatives on the table before adopting the first workable answer. It does not argue against using AI, only against stopping at its first response.

**Structural fix:** 

> Ask for several approaches with trade-offs before asking for code, and do it in separate sessions so one answer does not colour the next (pair P6 in the Jackson study put a similar prompt into two instances and compared; P18 wiped the history and started again). Write down your own approach first, then compare, as P2 did with its data model. Keep the first prompt broad: the authors suggest that pasting in the full requirements may have encouraged early anchoring. Survey participants in the main paper asked for the same things: multiple solutions shown side by side, clarifying questions when someone keeps returning with the same problem, and easy reverts so trying another route is cheap. These are suggestions from participants and authors; none was tested as a fix for anchoring.

**Leadership action:** 

> Put the look around before the agent starts, not in code review. For work that is costly to undo, ask for two or three approaches and the reason for the choice before any agent writes code, and let small reversible work skip that. In review, ask 'what else did you consider?' rather than only 'does it work?'. Treat a second failed attempt on the same path as the cue to stop and question the starting assumption. Do not track reversal rates as a quality metric: some undoing is people changing their minds for good reason.

### Site

**Overlap:** 

> Nearest is 'Human-directed work in an AI-accelerated workplace', which already says anchoring research shows people adjust too little from an AI's suggestion; this item moves that from lay lab tasks to software developers, so refer back instead of re-explaining. 'The Verification Gap' covers automation bias and 'Checking Isn't Catching' covers checking output after it exists; this is about options never raised before. 'The Contextual Anchor' uses 'anchor' in a positive sense, so avoid that word as a headline term. 2601.08045 is not cited in the leadership essays, article_ideas.md or the research folders. Within this research set it pairs with the Einstellung items (Bilalic et al.) and with the generative AI and design fixation item.

*Source file: results/Cognitive_biases_in_LLMassisted_software_development.json*

## Generative AI and design fixation

### Source

**Source and edition:** 

> Wadinambiarachchi, S., Kelly, R. M., Pareek, S., Zhou, Q., & Velloso, E. (2024). The Effects of Generative AI on Design Fixation and Divergent Thinking. Proceedings of the CHI Conference on Human Factors in Computing Systems (CHI '24), 11-16 May 2024, Honolulu. ACM, 18 pages. doi:10.1145/3613904.3642919. Version read: arXiv 2403.11164v1, https://arxiv.org/pdf/2403.11164. Companion sources are cited under replication_status and counter_case.

**Date:** arXiv 17 March 2024; CHI '24 May 2024. Data collected May 2023 with Midjourney V4.

### Content

**What it says:** 

> Lab experiment, 60 people, 20 per group. Everyone saw an example chatbot avatar, then had 20 minutes to sketch as many different avatars as possible with (a) no support, (b) Google Image Search or (c) Midjourney V4. 277 sketches were scored by raters blind to condition or aims. Fixation was the number of 14 listed features of the example that reappeared in a sketch. Results against no support, from Bayesian models with 89% intervals: FIXATION was higher with Midjourney (estimate .32, interval .11 to .54, Bayes factor 124) and also with image search (.27, .05 to .48, Bayes factor 42). FEWER IDEAS: weak for Midjourney (-.21, interval -.66 to .26, 76% probability of a negative effect) and gone once time spent sketching was allowed for (.10; 38% probability of a negative effect). LESS VARIETY: also weak for Midjourney (-.29, -.74 to .17, 86% probability). LOWER ORIGINALITY: probable but tiny (-.03 on a 0 to 1 scale, from a baseline near .86; 97% probability); the authors themselves call the originality effects 'negligible'. Image search did worse than Midjourney on number of ideas (-.49) and variety (-.39), and slightly better on fixation and originality. So the firm finding is more copying of the example; the 'fewer, less varied, less original' part is directional. Rough conversion of the model estimates (our arithmetic, not the paper's, ignoring random effects): about 24% of the example's features reappeared with no support, 33% with image search and 35% with Midjourney. Process findings: 44% of prompts (52) reused at least one word from the brief; 44% of AI images (206 of 468) were humanoid robots like the example; a sketch's fixation score tracked that of the AI images seen just before it (rho = 0.56, 82 sketches). The authors also describe 'fixation displacement': people got away from the original example but then copied the AI's images instead.

**Locator and quote:** 

> Abstract, p. 1: "Participants who used AI produced fewer ideas, with less variety and lower originality compared to a baseline." Section 4.2 and Table 1: "both stimuli led to more features in common with the example avatar, and GenAI led to even more design fixation than Image Search." Section 4.5: "lower originality than the baseline, but these effects were negligible." Section 4.6.3: fixation "may not be overcome by using AI but may simply be displaced onto the examples that the AI provides." Conclusion: "this time is better spent sketching than seeking inspiration through AI." Limitations: "we make no claims about how these effects might be affected by expertise."

### Evidence

**Verification status:** 

> Primary opened: full text (arXiv version). Also opened in full-text form and read in the relevant sections: Fu et al. CHI 2026, Yin et al. 2025, Holzner et al. 2025, Jackson et al. 2026 (two papers), Inkspire (arXiv 2501.18588). Read through an automated page summary only: Ge and Hou 2025, Sattele and Ortiz 2025. Abstract only: Mahmud et al. 2026, Bordas et al. 2025, de Rooij and Biskjaer 2026, Fehrenbacher and van Pelt 2025, Hou et al. 2025 (publisher page https://pubsonline.informs.org/doi/full/10.1287/isre.2024.0937 refused the fetch with 403).

**Evidence strength:** 

> Peer-reviewed randomised lab experiment (CHI full paper), small (20 per group), plus qualitative analysis. Strong within its setting for fixation on the example, weak for number and variety of ideas.

**Conflict of interest:** 

> None apparent. Funded by University of Melbourne scholarships (Rowden White and Melbourne Research Scholarship). No product or consultancy mentioned in the paper.

**Caveats:** 

> HOW FAR IT TRANSFERS TO PROGRAMMING: not directly. The task was sketching avatars, where 'more different drawings' is the goal and copying can be counted by eye. Software choices have constraints, tests and right or wrong answers, and sticking to a known pattern is often correct. The tool was an image generator, and the authors say effects in text and other modes remain 'to be seen'. What may carry over is the mechanism: people prompt with the words and the example they already have, get back something close to it, and work from that. That is an inference, not a finding. OTHER LIMITS: participants were students from several fields with some visual design experience, few with industry experience, so calling them 'designers' needs the word 'novice'. One 20-minute task, one tool version from 2023 with slow generation, naive users. The example was planted to cause fixation, and the score counts only listed features of it. There was no formal test of Midjourney against image search, and their fixation estimates are close (.32 and .27, standard errors .13 and .14), so the result is partly about looking at examples, not about AI alone. The paper's conclusion says AI did worse than image search on fluency and variety; its own tables show the reverse.

**Counter case:** 

> Strongest: Hou et al. 2025, which includes professional designers in a field setting and reports an ideation gain from GenAI at every level of expertise. Also, Holzner, Maier and Feuerriegel's meta-analysis (arXiv 2505.17241, preprint, 28 studies, 8,214 participants) finds people working with GenAI produce more creative work than people without it (g = 0.27). The same paper finds a large drop in the diversity of ideas (g = -0.86, 95% CI -1.33 to -0.40), though from only 6 effect sizes with very high heterogeneity (I-squared 94%). De Rooij and Biskjaer (Behaviour & Information Technology, 2026, doi 10.1080/0144929X.2026.2726451, 19 studies, 61 effect sizes, abstract) find a 'small but statistically significant' homogenisation effect across users, stronger in constrained ideation tasks, and say this does not mean a loss of creativity. Fair reading: AI can improve the individual answer while narrowing the spread of answers. Further afield, Fehrenbacher and van Pelt (SSRN 5381563, 2025 preprint, abstract) predicted AI would worsen fixation on performance measures and found it reduced it, by helping divergent thinking.

### Argument

**Claim supported:** 

> Supports a side claim for the coding-agents angle: a fast tool can keep you near your starting point unless you deliberately ask for alternatives. Strength: moderate for visual ideation by novices, weak for software. It does not support 'expertise narrows search', since expertise was not tested. For software the closer evidence is Jackson et al. (arXiv 2604.09120, 2026): 18 pairs of software professionals designing an app with optional LLM access. Starting from the LLM's response 'anchored the design early, thus curtailing exploration of alternatives', and only three pairs sought alternatives. It is exploratory, with no group denied the LLM, so it shows the pattern occurs, not that AI causes it. No controlled test of whether developers consider fewer options with an AI assistant was found.

**Side of balance:** 

> For investigation: look at the options before settling on a prompt. The mixed later results argue for a rule about how AI is used (when, and with what request), not for avoiding it.

**Structural fix:** 

> Think first, prompt second: write down two or three approaches before opening the tool, so the first prompt is not just the ticket's wording. Then ask for several distinct options and compare them. The paper suggests timely reminders to consider alternatives, help with reframing the brief in prompts, and rougher, less finished outputs; it tested none of these. Jackson et al. (arXiv 2604.24373, same 18-pair setting) advise considering 'multiple alternatives before selecting a solution', again as a recommendation from observation. Mahmud et al. report that negative ideation helped students transform AI suggestions instead of copying them.

**Leadership action:** 

> For decisions that are costly to reverse, ask for the alternatives considered before an agent starts building, and ask which of them came from a person before the first prompt. In review, treat a polished AI proposal as one option, not as the survey of options. Skip this for routine work, where following the known pattern is fine. Present it as judgement informed by adjacent research, since no study here tests the practice in engineering teams.

### Site

**Overlap:** 

> No existing essay or article_ideas.md entry cites this study or uses the term design fixation (repo searched). It extends the 'The Expertise Trap' entry (2027-01-01) to the coding-agents angle. Within this research set it sits beside the items on LLMs and the Einstellung effect and on cognitive biases in LLM-assisted development, and parallels Bilalic et al. 2008 (a first solution holding attention).

### Other info

**Left out as uncertain:**

- replication_status

*Source file: results/Generative_AI_and_design_fixation.json*
