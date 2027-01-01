---
title: My minimum setup for coding with Claude
date: 2027-01-01
---

My minimum is [claude-setup](https://github.com/leejsinclair/claude-setup), one script that sets up Claude Code the same way on every Linux or WSL computer I use. Much of it is there to catch mistakes, above all the ones you can't undo. The rest tells Claude what good work looks like before it starts writing.

The first part is a command guard, which asks me before a destructive shell command, such as a force push or dropping a database. Claude Code's auto mode already blocks some of these, such as force pushes and production migrations, using a model's judgement. The guard works from a fixed list that includes database and Docker volume commands. It is a safety net, and some things get past it.

Lint, complexity and duplication problems in new code go straight back to Claude to fix. An agent can silence a check as well as satisfy it, so I still read the diff.

Two short rule files cover how code and documentation should be written. For anything bigger than a fix, [Spec Kit](https://github.com/github/spec-kit) takes a feature from specification to plan, tasks and code, and a preset the script adds has the tests written first. I've complained that it [writes more than anyone will read](/thoughts#spec-kit-wrote-more-than-anyone-will-read). I still want the spec.

SonarQube applies fixed rules to the changed files, and a small local model reads the changes for bugs. The script calls both optional because not every computer can run them. If yours can, I count them in.

This is my opinion, and the evidence only goes part of the way. Anthropic's [own guide](https://code.claude.com/docs/en/best-practices) says that in most cases a plain first prompt does the right thing without any setup. A [study of context files](https://arxiv.org/abs/2602.11988) found they don't generally improve task success and add over 20% to inference cost, although agents do follow the instructions in them. And in a [small preprint on AI review](https://arxiv.org/abs/2610.01471), a lightweight second model reviewing on its own scored no higher than a fresh session of the first. I use my local model as an extra reader, but it's a fair caution.

I'd rather pay for the setup anyway. Most days it may change nothing. I want it there on the day Claude is confidently wrong about something that matters.

Take the script as a starting point and [make your own copy](https://github.com/leejsinclair/claude-setup/blob/main/docs/how-to.md#make-your-own-copy). The model, theme and rules in it are my choices, and yours should be yours.
