---
title: "Up Periscope"
date: 2027-01-02
dek: "Coding agents hand you the nearest answer before you have looked around. Come up and see what else is out there before you commit to it."
tldr:
  summary: "We tend to take the nearest answer that works, and a coding agent can now deliver one before anyone has looked around. Agents read plenty of code, but I couldn't find a study that tests whether they question the approach. So raise the periscope before committing: ask for other routes, what was ruled out and what would be hard to undo. Then go fast."
  points:
    - "With a familiar winning line on the board, half of the International Masters in one set of chess experiments found the shorter win. With it removed, all of them did."
    - "In a 2026 study, 18 pairs of software professionals designed an app and 16 of them used ChatGPT. The authors saw its first answer settle designs early and cut short the look at alternatives. There was no comparison group without AI."
    - "Holding an agent's edits until it had seen specific evidence solved 68 of 100 bug-fixing tasks, against 56 with the same checks written in the prompt and 47 with neither."
    - "Save the look around for decisions that are hard to undo. Most tickets don't need it."
references:
  - "Bilalić, M., McLeod, P., & Gobet, F. (2008). Why good thoughts block better ones: The mechanism of the pernicious Einstellung (set) effect. Cognition, 108(3), 652-661. Read as the authors' accepted manuscript."
  - "Bilalić, M., McLeod, P., & Gobet, F. (2010). The mechanism of the Einstellung (set) effect: A pervasive source of cognitive bias. Current Directions in Psychological Science, 19(2), 111-115. Read as the authors' accepted manuscript; source of the results by playing strength, which it summarises from the authors' 2008 paper in Cognitive Psychology, 56, 73-102."
  - "Sheridan, H., & Reingold, E. M. (2013). The Mechanisms and Boundary Conditions of the Einstellung Effect in Chess: Evidence from Eye Movements. PLoS ONE, 8(10), e75796."
  - "Jackson, V., Cha, Y., Prikladnicki, R., & van der Hoek, A. (2026). The Role of LLMs in Collaborative Software Design. FSE Companion 2026. arXiv:2604.09120."
  - "Kim, M., et al. (2026). Coherence Collapse: Diagnosing Why Code Agents Fail After Reaching the Right Code. arXiv:2603.24631v2. Preprint; read in part."
  - "Vigraham, S. (2026). When Context Hurts: The Crossover Effect of Knowledge Transfer on Multi-Agent Design Exploration. arXiv:2605.04361. Preprint; read in part."
  - "Zamfirescu-Pereira, J. D., Jun, E., Terry, M., Yang, Q., & Hartmann, B. (2025). Beyond Code Generation: LLM-supported Exploration of the Program Design Space. CHI 2025. arXiv:2503.06911. Read in part."
  - "Xu, Y., Li, C., Wang, Z., Yang, J., & Chen, T.-H. (2026). ECLoop: An Evidence-Conditioned Execution Layer for Coding Agents. arXiv:2607.28815v2. Listed on arXiv as accepted at AAAI 2027."
  - "Hebert, F., Schryver, M., & Fong-Jones, L. (2026, December 7). Incident Report: Ingestion Outage. Honeycomb."
  - "Stasser, G., & Titus, W. (1985). Pooling of unshared information in group decision making: Biased information sampling during discussion. Journal of Personality and Social Psychology, 48(6), 1467-1478."
  - "Bezos, J. P. (2016). 2015 Letter to Shareholders. Amazon.com."
  - "Chamberlin, T. C. (1890). The Method of Multiple Working Hypotheses. Science, 15(366), 92-96. Read in the 1965 Science reprint."
---

Every team has a local expert. It's the person two desks away who knows the billing code, or the one who always answers first in the channel. We ask them because they're good, and because they're close. Usually that works out. What we get is a sound answer to the question we asked, and we rarely stop to check whether it was the right question.

Coding agents are the closest expert anyone has ever had. They're available at any hour, they don't sigh, and they come back with working code. They also tend to stay inside the problem you hand them. Ask for a cache and you'll probably get a cache, when the better move might have been to fix the query.

The thing can now be built before anyone has looked around. So I think developers need a new habit, or an old one done on purpose: before committing to a path, come up to periscope depth. See where you are and what else is out there, then go back down and move fast.

## The answer that works hides the better one

The best evidence for the problem is from chess, and it's about people who are very good at their job.

Merim Bilalić and colleagues gave strong players a position with two ways to win. One was a famous pattern every trained player knows. The other was shorter and less familiar, and the players were told to find the shortest. With the famous pattern on the board, half of the International Masters found the shorter win, 18% of Masters did, and none of the Candidate Masters. When the position was changed so the famous pattern no longer worked, every one of them found it.

They had the skill. The first answer was in the way.

What bothers me more is that they couldn't tell. In a follow-up with eye tracking, the trapped players said they had gone on looking for something better. Their eyes had mostly stayed on the squares that belonged to the answer they already had. That part involved only five players in each group, so I wouldn't lean on the numbers. But it describes something easy to miss in yourself: feeling you've considered the alternatives when you've only looked at the first answer again.

A later study by Heather Sheridan and Eyal Reingold found where the trap stops. When the familiar move was a blunder, every expert avoided it. When it was good but not the best, 8 of 17 experts took it, the same number as the novices. The authors suggest that a bad move tells you to keep looking, while a decent one gives no such signal.

An agent's code that compiles and passes its tests is a decent move. Nothing about it tells you to keep looking.

Expertise still helps. Sheridan and Reingold's experts chose better moves overall, and in the first study the stronger players resisted the trap better. It just didn't make them safe. Most of us know the Dunning-Kruger effect as a story about people who know too little. This one catches people who know a lot as well.

## Agents search the code, not the route

Agents do look around. One 2026 analysis of more than 16,000 agent runs found them opening 8 to 12 times more files than the known fix touched.

What I couldn't find is a study that tests whether they ask if this is the right way to solve the problem. So treat this as my judgement: a capable agent will often search the repository thoroughly and still not mention that you could have gone a different way, unless someone asks.

There are hints. In one preprint, teams of agents designing a rate limiter discussed 3.3% of the known trade-offs and built the standard solution. Given a list of alternatives that had been rejected, they discussed 70%. (An unrelated document raised the figure too, by less.) It was one model, also acting as its own judge, and it measured what was discussed, not whether the design was any good. On a different task, a cache, the agents covered about half without being given anything. So they can talk about trade-offs. When there's one standard answer, they may not.

The people on the other side of the screen have the same habit. Researchers watched 18 pairs of software professionals design an app, and 16 of the pairs used ChatGPT. Starting from its answer, the authors wrote, "anchored the design early, thus curtailing exploration of alternatives". Only three pairs asked it for a different one, though a few others used it to explore in some way. There was no group working without AI, and the model was an old one, so this shows that it happens, not that AI causes it.

It can go the other way too. One research team built a tool to put alternatives in front of developers, and all 11 people who tried it found at least one they hadn't considered that influenced their work. That was a small study with no comparison group, run by the people who made the tool. With an ordinary chat window or agent, you may only get several options if you ask for them.

## Someone who has just arrived

Talking it through can help, but it doesn't work by itself.

In a 1985 experiment, student groups had to choose the best of three candidates. When everyone had all the facts, 83% of the groups picked the right one. When the facts were split up, so that each person's share pointed the wrong way, 18% did. Between them, those groups had everything they needed, and most still chose the wrong candidate. The authors' explanation is that people bring up what everyone already knows, and what fits the choice they came in with.

Agents add a problem of their own, I think. If everyone in a design discussion has read only the agent's summary, whatever it left out isn't in the room at all.

Honeycomb's report on its November outage has a good example of what a fresh view does. The on-call engineer knew the system and had worked on the change under suspicion. Paged again after a bad night, they expected the same problem, and the alert they were reading seemed to confirm it. It was the previous night's alert, still on the screen. They noticed while talking to the incident commander, who had only just caught up.

The engineer wasn't careless or arrogant. They had asked for more eyes, and it was the conversation that caught the mistake. It didn't prevent the outage, which had deeper causes. It did get them reading the right alert.

## Up, look, down

Telling people to keep an open mind won't do much, because the chess players thought theirs was open. A small, specific check at the moment of commitment has a better chance.

There's some support for that on the agent side. Researchers held an agent's edits until it had looked at the evidence each task needed, such as the code calling the function it was about to change. On 100 bug-fixing tasks it solved 68. Putting the checklist in the prompt got 56, and doing neither got 47. Simply making it investigate more got 57, so about half the gain came from checking something specific. That test used one model, and the authors were testing their own tool.

Bug fixes aren't design decisions, and I can't point to a study showing that the questions below lead to better designs. They're my own list. Before a piece of work that matters, I'd want the answers to these written down:

- What are two other ways to do this, and when would each be the better choice?
- What was ruled out, and why?
- What does this touch that the ticket doesn't mention?
- Which part would be hard to undo?

The agent can draft most of that, and it should. Make it a step the work has to pass, not a line in the prompt, and ask before it writes any code, because once there's a working version on the screen you're one of the chess players. Then give the answers to someone who hasn't been in the conversation and ask what's missing. If they really disagree, so much the better.

## Then dive

A submarine that spends the whole voyage at periscope depth doesn't get far.

Most tickets don't need any of this. Jeff Bezos divides decisions into ones you can walk back through and ones you can't, and says the first kind should be made quickly. It's one chief executive's rule of thumb, with no data behind it, but it's a good way to ration attention. A button label can go straight to the agent. A data model or a public API deserves a look around first. I made a similar case for drawing boundaries by reversibility in [Human-Directed Work in an AI-Accelerated Workplace](/leadership/human-directed-work-ai-accelerated-workplace).

The catch is that the local expert often decides which kind it is. "We can always change it later" is a nearest answer too. Ask what changing it later would involve.

The geologist Thomas Chamberlin worked out the balance in 1890. He wanted investigators to keep several explanations alive at once, so that none of them became a favourite. But he meant that for the inquiry before the work, more than for the work itself, and he warned against dithering: "Quick decisions, though they may contain a grain of error, are oftentimes better than precise decisions at the expense of time."

For leaders, that means making the look around a normal part of the job. If the only thing you praise is how fast the work came back, people will take the nearest answer every time, and they'll be right to. Ask what else they considered. Ask it when the work is good, too, because that's when nobody else will.
