---
title: "Measuring Yourself Against the Machine"
date: 2026-12-17
dek: "Günther Anders's 'Promethean shame', people judging themselves by the standards of the machines they made, is being read again as a lens on AI. Applied to engineers and their coding agents, the evidence mostly shows misjudgement and control, not shame. His other idea, the gap between what a team can make and what anyone on it can understand and answer for, is the bigger risk, and closing it is a leader's job."
tldr:
  summary: "In 1956 the philosopher Günther Anders named 'Promethean shame', people feeling small beside the things they make, and the 'Promethean gap' between what we can make and what we can imagine and answer for. Both are back in circulation now that his book is in English. The shame fits some engineers, but the studies of experienced developers show them misjudging their agents and keeping control of them, which is not what shame predicts. The gap is the better guide. Agent-written code can outrun anyone's understanding of it, and blame then tends to land on whoever approved it. I would stop using agent output as the measure of people, name an owner who can explain each change, make teams picture consequences before high-impact changes ship, and protect the hands-on work that keeps oversight possible."
  points:
    - "Anders traced Promethean shame to a friend who hid his hands at a technology exhibition. Some engineers report something similar: in one interview study, nine of 21 described impostor feelings tied to relying on AI. The wider evidence shows misjudgement and control, not shame."
    - "The Promethean gap is the more useful idea. Anders meant the distance between making and imagining, doing and feeling, knowing and conscience, and he said rank offers no protection from it."
    - "Agents widen that gap. A 2026 trial found people learning a library with AI scored 15.4% lower on a quiz straight afterwards, and Elish shows blame settling on the nearest human when responsibility does not follow control."
    - "Anders refused the excuse of 'mere co-acting'. Leaders can make that practical: one named owner per change, consequence checks scaled to the blast radius, and protected time for hands-on work."
references:
  - "Anders, G. (2025). The Obsolescence of the Human (C. J. Müller, Trans.; C. J. Müller & C. Dries, Eds.). University of Minnesota Press. First published 1956 as Die Antiquiertheit des Menschen, vol. 1. Publisher page read. Lines from this translation are quoted as given in Dawsey's review, not checked in the book."
  - "Anders, G. (1961). Die Antiquiertheit des Menschen, Bd. 1 (unabridged reprint of the 1956 edition). C. H. Beck. Read in a scanned copy: the 1942 diary entry (pp. 23-30), the Introduction (pp. 15-20) and the bomb essay (pp. 262-274). Paraphrases from the German are mine."
  - "Müller, C. J. (2016). Prometheanism: Technology, Digital Culture and Human Obsolescence. Rowman & Littlefield International. Includes Müller's translation of 'On Promethean Shame'. Read only as Google Books search snippets with page numbers."
  - "Eatherly, C., & Anders, G. (1962). Burning Conscience: The Case of the Hiroshima Pilot, Claude Eatherly, Told in His Letters to Günther Anders. Monthly Review Press. Read in a scanned copy: 'Commandments in the Atomic Age' (pp. 11-20) and Letter 57 to President Kennedy (pp. 108-110). The translator is not named in the pages read."
  - "Dawsey, J. (2026). Prometheanism & Human Obsolescence. Against the Current 244. https://againstthecurrent.org/atc244/prometheanism-human-obsolescence/. Read in full."
  - "Budde, P. (2026, December 16). The philosopher who saw the AI crisis coming 70 years ago. Independent Australia. Read in full. Opinion; quotes no Anders text."
  - "Tavantzis, T., Lambiase, S., & Russo, D. (2026). Out of place in my own work: How generative AI displaces software engineers. ESEM 2026, LIPIcs vol. 394, 9:1-9:20. https://doi.org/10.4230/LIPIcs.ESEM.2026.9. Read in full. 21 interviews across 16 organisations."
  - "Becker, J., Rush, N., Barnes, E., & Rein, D. (2025). Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity. arXiv:2507.09089. Relevant sections read. 16 developers."
  - "Huang, R., Reyna, A., Lerner, S., Xia, H., & Hempel, B. (2025). Professional Software Developers Don't Vibe, They Control: AI Agent Use for Coding in 2025. arXiv:2512.14012 (v2). Preprint, read in full. 13 developers observed and 99 surveyed, self-selected."
  - "Shen, J. H., & Tamkin, A. (2026). How AI Impacts Skill Formation. arXiv:2601.20245 (v3, November 2026). Preprint, read in full. 52 participants; Anthropic researchers."
  - "Matthias, A. (2004). The responsibility gap: Ascribing responsibility for the actions of learning automata. Ethics and Information Technology, 6(3), 175-183. Read in full."
  - "Santoni de Sio, F., & Mecacci, G. (2021). Four Responsibility Gaps with Artificial Intelligence: Why they Matter and How to Address them. Philosophy & Technology, 34(4), 1057-1084. Read in full."
  - "Elish, M. C. (2019). Moral Crumple Zones: Cautionary Tales in Human-Robot Interaction. Engaging Science, Technology, and Society, 5, 40-60. Read in full."
  - "Bainbridge, L. (1983). Ironies of Automation. Automatica, 19(6), 775-779. Read in full."
  - "Jonas, H. (1984). The Imperative of Responsibility: In Search of an Ethics for the Technological Age (H. Jonas & D. Herr, Trans.). University of Chicago Press. Relevant pages read in the 1985 paperback scan."
---

On 16 December Paul Budde used his column in Independent Australia to introduce Günther Anders as a philosopher "who saw the AI crisis coming 70 years ago". Anders published the first volume of _Die Antiquiertheit des Menschen_ in 1956, and its first full English translation, _The Obsolescence of the Human_, came out last December. He did not see AI coming. He wrote about the atomic bomb, radio and television. But two of his ideas fit what engineers are going through with coding agents, and one matters far more to the people who lead them.

The first is Promethean shame: people feeling small beside the things they have made, and judging themselves by those things' standards. The second is the Promethean gap: the growing distance between what we can make and what we can picture, feel and answer for.

The shame gets the headlines, but the evidence on engineers mostly points elsewhere. The gap is the bigger risk for a leader. Agents let a team produce more than anyone on it understands, and when something goes wrong the blame tends to land on whoever approved the change.

## 1. The shame fits some engineers, not the evidence as a whole

Anders found the idea in his own diary. On 11 March 1942, in California, he toured an exhibition of technology with a friend he calls T. When the machines started up, T. lowered his eyes, went quiet and hid his hands behind his back, as if embarrassed to have brought such clumsy instruments into such precise company. In Christopher John Müller's 2016 translation, Anders concludes that "T. is ashamed about having naturally grown instead of having been made."

The point that matters for work comes a few pages later. T. has taken the machines' standards as his own, and his feelings follow. He no longer argues that the machine is better. He simply feels smaller. Anders said he was exaggerating on purpose, to make a tendency visible.

Some engineers describe something close to it. Tavantzis, Lambiase and Russo interviewed 21 software practitioners across 16 organisations this year. Nine reported impostor feelings tied to relying on increasingly capable AI tools. One participant felt inferior to the AI "due to the speed of completing tasks". Another said that "relying only on the AI makes you feel a bit less worth than what you actually are". I drew on this study in [Which Part of the Job Did AI Take?](/leadership/which-part-of-the-job-did-ai-take). Its authors read the findings as alienation. The link to Promethean shame is mine.

Look closer, though, and most of what they describe is guilt about relying on the tool, not shame at being outdone by it. Other studies point the same way. In METR's 2025 trial, 16 experienced developers working on their own mature repositories with early-2025 tools took 19% longer with AI, after forecasting it would save them 24%, and afterwards still believed it had saved them 20%. Their error ran the other way: they overrated the tool. A 2025 study that observed 13 professional developers and surveyed 99 more found that they "carefully control the agents through planning and supervision". Its title sums it up: they don't vibe, they control.

So I wouldn't assume a team is ashamed of its agents. The warning I would take from Anders is about the yardstick. T.'s shame starts when the machine's measure becomes his own. A leader who puts agent throughput on a dashboard, or praises whoever ships the most agent-written code, hands the team that measure.

## 2. Output is outrunning understanding

In the introduction to the 1956 volume Anders named the _prometheisches Gefälle_, the Promethean gradient or gap. He listed several gaps: between making and imagining, between doing and feeling, between knowing and conscience, and between the devices we build and the bodies we have. In Müller's 2025 translation, as quoted by the reviewer Jason Dawsey: "We can make hydrogen bombs but are insufficiently able to imagine the consequences of what we produce."

He did not think the gap was a defect in itself. Some distance between our faculties is normal, even useful. The danger comes when it grows so large that they lose sight of each other. Nor does rank protect anyone: in the translation, as Dawsey quotes it, "nobody is immune" to it, "irrespective of personal status and differences in rank". That includes whoever signs off.

In 2004, long before language models, Andreas Matthias described a "responsibility gap" for machines whose behaviour their makers could no longer predict. He saw "an additional layer of machine-generated code that gets between the programmer and his product." Agent-written code is that layer, with one big difference: it can be read before it ships. Whether anyone reads it and understands it comes down to time and skill.

Skill is the weak point. In a 2026 trial by Anthropic researchers, 52 programmers learning an unfamiliar Python library scored 4.15 points lower out of 27 (15.4%) on a quiz straight afterwards if they had used an AI assistant, and they were not significantly faster. I covered the trial in [AI-Assisted Software Engineering](/leadership/ai-assisted-software-engineering). The authors draw the conclusion themselves: people may not have the skills to check and debug AI-written code if using AI stopped them learning those skills in the first place.

Lisanne Bainbridge saw the same trap in industrial automation in 1983. Automated plants were watched by former manual operators who were "riding on their skills, which later generations of operators cannot be expected to have." The gap widens from both ends. Agents produce more while the people checking them practise less.

## 3. Blame moves to the nearest human

When the gap opens, responsibility moves, usually downwards. M. C. Elish calls the result a moral crumple zone: responsibility "may be misattributed to a human actor who had limited control over the behavior of an automated or autonomous system." At Three Mile Island, Air France 447 and the 2018 Uber crash, blame settled on operators while the choices made in design and management stayed out of view. "While control has been effectively distributed," she writes, "responsibility has not scaled accordingly." She also notes the pattern does not appear in every system.

An engineer told to approve agent-written code, without the time to understand it or the authority to slow the queue, is a candidate for that zone. Santoni de Sio and Mecacci, who split the responsibility gap into four, offer a design fix: make sure every relevant action can be traced to at least one person who understands what the system can and can't do and knows they are answerable for it.

Anders was blunter. Writing to President Kennedy in 1961, he said that "morally speaking there is no such a thing as mere 'co-acting'." We answer "not only for our own individual acts, but also for the team acts in which we just participate or are made to participate." In the same letter he warned that a large apparatus tends to strip everyone of responsibility, "not even excluding those who seem to decide upon its use".

That last clause is for leaders. "The agent wrote it" is no excuse for an engineer. "The reviewer passed it" is no excuse for the leader who set the conditions for that review.

## What I would do

Anders's own remedy, set out in the 1956 volume and restated in his 1957 "Commandments in the Atomic Age", was to stretch imagination and feeling until they can grasp what we do: "your task is: to widen your moral fantasy." In 1956 he admitted no one knew if that could work. Hans Jonas, his friend from student days, turned a similar diagnosis into an ethics in 1979. In the preface to the 1984 English edition he put its axiom plainly: responsibility "is a correlate of power and must be commensurate with the latter's scope". Imagining what could go wrong was "an extremely useful first word" for him, not the last.

Neither man was writing about software, and most agent-written changes are small and reversible. So scale what follows to the change.

**Don't make the agent the yardstick.** Measure what people understand and own, not how much agent output carries their name. Leave token counts and usage leaderboards out of performance conversations.

**Name an owner who can explain each change.** For every merged agent-written change, one person should be able to say what it does and why, and accept being answerable for it. Give that person the time to review for understanding and the authority to reject or slow agent work. Without that, you have built a crumple zone. [Who Owns the Review Queue?](/leadership/who-owns-the-review-queue) covers how to keep the load manageable.

**Scale consequence checks to the blast radius.** Before a high-impact change ships, ask the owner who and what it affects, what breaks if it is wrong and how it would be undone. That is moral fantasy as a checklist. Routine changes don't need it. Changes to data, security or money do. If nobody can picture the effects, slow down.

**Protect the hands-on work.** Keep regular work where people write, debug and learn without delegating, especially when they are new to a codebase or library. The skill to oversee an agent is built by doing the work the agent now does.

**Put yourself inside the gap.** Anders said rank gives no immunity, and he named those who decide on the apparatus. If your team ships more than it can understand, that is a condition you set, so it is yours to fix.

Budde's headline overstates what Anders saw, but the narrower claim holds up. Anders described a gap between what we can make and what we can answer for, and he refused to let anyone hide inside it. Coding agents widen that gap. Closing it again is part of leading the team that uses them.
