---
title: "Cut the List, Not the Criticism"
date: 2026-12-28
dek: "Managers are told to be specific in performance reviews. The research on feedback points to something more useful for criticism: raise fewer faults, keep them about the work, and explain why each one matters. Serious problems still get raised."
tldr:
  summary: "Managers are told to be specific in performance reviews. For criticism, the evidence points somewhere more useful: raise fewer faults, keep them about the work and explain why they matter. A few critical comments go with improvement and many go with decline. Hostility does the clearest harm, while respectful criticism does much less. Explaining why makes bad news feel fairer, though it may not improve performance. Serious faults still need raising, and people want more constructive feedback than others expect."
  points:
    - "Raise fewer faults. In a study of 176 managers, those who got a small number of critical comments about their behaviour or tasks saw their ratings improve more than the others, and those who got a large number saw them decline more."
    - "Keep it about the work. In a 2026 working paper on GitHub code reviews, developers who kept coding after toxic feedback wrote 43% less over the next four weeks. Respectful criticism had no significant effect on how much they wrote."
    - "Explain why, but don't expect too much of it. In one company's reviews, explained criticism went with improvement only when employee and supervisor were demographically similar."
    - "Don't go quiet. In one experiment 86% of people chose to receive feedback, but only 48% of their partners chose to give it."
references:
  - "Lampe, J., Schäffer, U., & Schaupp, D. (2026). From Words to Actions: The Impact of Specificity and Causality in Narrative Feedback on Employee Performance Improvement. Contemporary Accounting Research, 43(3), 1777-1803. https://doi.org/10.1111/1911-3846.70067. Method, main results, robustness checks and conclusion read. The theory section, parts of sections 4.4 and 4.5, the endnotes and the online appendix were not."
  - "Smither, J. W., & Walker, A. G. (2004). Are the Characteristics of Narrative Comments Related to Improvement in Multirater Feedback Ratings Over Time? Journal of Applied Psychology, 89(3), 575-581. https://doi.org/10.1037/0021-9010.89.3.575. Abstract read."
  - "Liu, J. (2026, October 31). Managing by Feedback. Working paper. https://jinciliu.github.io/files/JC_Feedback.pdf. Introduction, main results and conclusion read. Not peer reviewed."
  - "Kluger, A. N., & DeNisi, A. (1996). The Effects of Feedback Interventions on Performance. Psychological Bulletin, 119(2), 254-284. https://doi.org/10.1037/0033-2909.119.2.254. Method, results and discussion read."
  - "Shaw, J. C., Wild, E., & Colquitt, J. A. (2003). To Justify or Excuse? A Meta-Analytic Review of the Effects of Explanations. Journal of Applied Psychology, 88(3), 444-458. https://doi.org/10.1037/0021-9010.88.3.444. Abstract read."
  - "Wong, C. (2019). Improving Perceptions of Fairness and Performance through Explanation and Perspective Taking. PhD thesis, University of Waterloo. https://uwspace.uwaterloo.ca/handle/10012/14839. Abstract, explanation results and limitations read. 147 undergraduates in the main analysis."
  - "Abi-Esber, N., Abel, J. E., Schroeder, J., & Gino, F. (2022). 'Just Letting You Know…': Underestimating Others' Desire for Constructive Feedback. Journal of Personality and Social Psychology, 123(6), 1362-1385. https://doi.org/10.1037/pspi0000393. Abstract, Experiments 3 and 5 and limitations read. Gino has been accused of data fabrication in other work; her co-authors say she did not collect or analyse the data for this paper."
  - "Sach, R. J. A. (2013). The Impact of Feedback on the Motivation of Software Engineers. PhD thesis, The Open University. https://doi.org/10.21954/ou.ro.000098d5. Read in part: the participant sections, the scenario and diary summaries, and the recommendations."
---

The usual advice on writing a performance review is to be specific. For criticism, the research on feedback points to something more useful: **raise fewer faults, keep them about the work, and say why each one matters.**

I found no study of how a manager's written review changes a software engineer's performance, so this draws on the closest evidence: mainly annual reviews at an e-commerce company and code reviews on GitHub.

## 1. Raise fewer faults

In 2004 James Smither and Alan Walker published a study of 176 managers who received written comments from their direct reports. Over a year, the ratings of those who got a small number of critical comments about their behaviour or tasks improved more than the other managers' did. The ratings of those who got a large number declined more.

A 2026 study by Jan Lampe, Utz Schäffer and Daniel Schaupp found something related in supervisors' reviews of 1,718 employees at a European e-commerce company. The more often a review named specifics about someone's weaknesses, such as projects, places and dates, the less likely that person was to move up among their peers the next year. Longer weaknesses sections went with less improvement too. The study measured detail and length, and did not count faults.

The authors' explanation is that people faced with many examples of what they did wrong "may attempt too many behavioral changes at once". That is plausible, though they did not observe it.

So how many faults is few? No study I found gives a number. Mine is one or two.

I would not take that as a reason to be vague. If you raise only one fault, the engineer should know exactly what it is and what better would look like. The detail to cut is the second, fifth and ninth example.

## 2. Keep it about the work

Jinci Liu's 2026 working paper covers more than 200 million messages on GitHub, with its causal estimates drawn from teams that assign reviewers automatically. After toxic feedback, such as insults or aggression, developers who kept coding wrote 43% less code over the next four weeks.

Respectful criticism had no significant effect on how much they wrote, and it did much less harm to quality. In Liu's words, "The harm is specific to toxicity rather than to criticism."

Liu's examples show the line. "This is bad code" is criticism. "What's wrong with you to write such bad code?" is toxic.

Avraham Kluger and Angelo DeNisi found something similar in 1996, when they pooled 607 measured effects of feedback on performance. Feedback helped on average, but more than a third of the effects were negative. Whether the feedback was positive or negative did not reliably explain the difference. Feedback that threatened people's self-esteem did much worse than feedback that did not. Their tentative reading is that feedback works better when it keeps attention on the task and worse when it turns attention to the self.

## 3. Say why, and don't expect too much of it

In Lampe's study, criticism that used more causal language, words like "because", went with improvement. The link only showed where supervisor and employee were demographically similar, which the authors treat as a stand-in for credibility. If they are right, an explanation from someone you don't find credible may carry little weight.

Reasons do make bad news feel fairer. A review of 54 samples, about decisions rather than performance reviews, found that explanations had strong effects on how fairly people felt they had been treated, and helped more after an unfavourable outcome. That may not carry over to performance. When one lab experiment with students checked both, explaining a decision raised the sense of fairness but brought no significant gain in later performance.

I would explain anyway. Someone who knows why a fault matters can recognise the next case without you.

## Praise is less settled

Lampe's study backs specific praise: the more specific a review was about strengths, the more likely the employee was to improve. Liu's points the other way. The largest gain in code quality came from positive feedback that was neither specific nor actionable.

They looked at different things, a yearly review and a comment on a pull request, so both may be right. I would make praise specific in a review, where there is room, and not worry about a plain "nice work" on a pull request.

## Still raise the serious ones

The risk is that a manager who dislikes giving criticism hears permission to skip it.

People want constructive feedback more than we think. In one of five experiments by Nicole Abi-Esber and colleagues, pairs of friends, room-mates and partners were offered the chance to exchange feedback. 86% of the receivers chose to get it. Only 48% of the givers chose to give it.

Criticism is also what engineers say they act on. Rien Sach asked 16 of them how they would respond to imagined feedback. Praise mostly affected their job satisfaction. Criticism affected their behaviour in 73% of answers.

Choose what to raise by how much it matters. A serious fault goes in the review however awkward it is.

## What I would do

**List every fault, then cut.** Write them all down privately. Keep the one or two that would change the most if they were fixed. Raise the small ones when they happen, not in the review.

**Test each sentence against the work.** If it describes the person instead of something they did, rewrite it or drop it.

**Give the reason in the same paragraph.** Say what the fault cost and who it affected.

**Check what you left out.** If you cut something because it would be hard to say, put it back.

The list you started with was for you. The review is for the person reading it, and they can only work on so much at once.

_A note on sources: Smither and Walker's paper is paywalled, so I have read only its abstract, which does not say how many comments count as a small number. Both that study and Lampe's show association, not cause: weaker performers may simply attract more criticism. Lampe's covers one company. Its finding about specific criticism is no longer statistically significant when improvement is measured against the person's own past score instead of their peers. Nearly all of Kluger and DeNisi's evidence came from laboratories. Liu's paper has not been peer reviewed._
