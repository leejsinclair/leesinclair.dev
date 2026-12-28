---
title: They fixed the test and forgot the spec
date: 2026-12-28
---

A spec says a session expires after 30 idle minutes. Somebody changes the code to 15, updates the test to match, and the build goes green. The spec still says 30, and nothing complains. I had this tried on a toy project with OpenSpec, a spec-driven development tool, and its strict validation passed. It checks that the spec is well formed. It doesn't check that it's true.

A [preprint published on Christmas Eve](https://arxiv.org/abs/2612.40537) suggests this happens in real projects too. Samra Mehboob and Yannic Noller at Ruhr University Bochum followed OpenSpec scenarios, the small worked examples inside a spec, and the tests that check them. Where a test was later edited, a jury of language models judged that the edit contradicted its scenario in 10.1% of 2,258 Python and TypeScript cases. The authors checked a sample of those verdicts by hand and confirmed 61%. Take out the false alarms and, by my arithmetic, the figure is nearer 6%, not counting any contradictions the jury missed.

That isn't a crisis. What bothers me is what happened next, which was mostly nothing. Of the flagged scenarios they followed, 69.8% were still unchanged when the data was collected.

The authors also went through the history commit by commit, and flagged 47 scenarios that the code had come to contradict. In 45 of them, the commit that changed the code had also edited the test, but not the scenario. The authors only followed tests that were later edited, which they say may explain some of that. Still, in those 45, somebody, or some agent, was right there.

The study doesn't say which side was correct. Perhaps 15 minutes was the right decision and the spec is out of date. Perhaps 30 was a promise to a customer, and the test has just been taught to accept a bug. The mismatch can't tell you, so someone has to look while they still remember why they made the change.

It matters more once agents are reading the specs. I found no study that hands an agent a stale spec and measures the damage. The nearest evidence is about instruction files, and it isn't reassuring. In [one experiment](https://arxiv.org/abs/2610.30571) on small synthetic projects, Claude Code pointed out that an outdated instruction file conflicted with the code in 79 of 80 runs, and still mostly did what the file said.

The fix the authors suggest is small. Tools should keep a link from each scenario to its tests, and developers should update the scenario in the same commit that contradicts it. A link isn't enough by itself, because it still resolves after someone has edited the test and left the scenario alone. Its value, as the authors say, is that a tool can then ask the question: you changed what this test expects, so does the scenario still hold? I haven't found anyone who has measured whether that helps. But the habit is cheap to try without any tooling. I'd start with a line in the pull request template.

I complained [earlier this month](/thoughts#spec-kit-wrote-more-than-anyone-will-read) that Spec Kit writes more than anyone will read, and said a spec needs the discipline we give code. This is one place to begin. If a commit changes what a test expects, check the spec. If the two now disagree, sort it out in the same diff.
