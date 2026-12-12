# The spec kit wrote more than anyone will read: AI-driven documentation sprawl from spec-driven development tools, and a fix built on a document-centric interface, specs broken into parts, focused planning time and documentation treated as source code

## Contents

1. [Thoughtworks Technology Radar vol 35 (4 Nov 2026): AI-driven documentation sprawl, Agent instruction bloat, Progressive context disclosure, and the GitHub Spec Kit blip](#thoughtworks-technology-radar-vol-35-4-nov-2026-ai-driven-documentation-sprawl-agent-instruction-bloat-progressive-context-disclosure-and-the-github-spec-kit-blip) - Source tier: Consultancy opinion (Thoughtworks Technology Radar, an editorial assessment by Thoughtwork | Evidence type: Opinion grounded in unquantified reports from Thoughtworks project teams
2. [Colin Eberhardt (Scott Logic), Putting Spec Kit through its paces: radical idea or reinvented waterfall? (26 Nov 2025)](#colin-eberhardt-scott-logic-putting-spec-kit-through-its-paces-radical-idea-or-reinvented-waterfall-26-nov-2025) - Source tier: Practitioner post (Eberhardt is Scott Logic's CTO; company blog) | Evidence type: Single-practitioner trial: one developer, one hobby app (KartLog, a SvelteKit/Firestore PW
3. [Brenn Hill, Specification Artifacts in Open-Source Pull Request Workflows Do Not Reduce Defects (ESEM 2026, LIPIcs vol. 394, art. 84)](#brenn-hill-specification-artifacts-in-open-source-pull-request-workflows-do-not-reduce-defects-esem-2026-lipics-vol-394-art-84) - Source tier: Peer-reviewed (conference proceedings, CC-BY 4.0, open access) | Evidence type: Observational study: 88,052 merged PRs across 119 purposively sampled open-source reposito
4. [Markus Eisele, When AI Writes the Code, Specifications Need an Exit Strategy (O'Reilly Radar, 17 Aug 2026)](#markus-eisele-when-ai-writes-the-code-specifications-need-an-exit-strategy-oreilly-radar-17-aug-2026) - Source tier: Practitioner post / opinion essay on an editorial publisher's site (O'Reilly Radar) | Evidence type: Opinion grounded in the author's practitioner experience, supported by citations to other 
5. [Amelia Wattenberger (Augment Code), What spec-driven development gets wrong (20 Feb 2026, updated 18 Jun 2026)](#amelia-wattenberger-augment-code-what-spec-driven-development-gets-wrong-20-feb-2026-updated-18-jun-2026) - Source tier: Vendor blog post (product marketing / practitioner opinion) | Evidence type: Opinion with a single illustrative product walkthrough (a dark-mode toggle task in Intent)
6. [Gloaguen, Mündler, Müller, Raychev, Vechev, Evaluating AGENTS.md (arXiv 2602.11988, Feb 2026)](#gloaguen-mündler-müller-raychev-vechev-evaluating-agentsmd-arxiv-260211988-feb-2026) - Source tier: Preprint (arXiv, not yet peer reviewed as far as the arXiv record shows) | Evidence type: Controlled experiment: four agent/model pairs (Claude Code + Sonnet-4.5, Codex + GPT-5.2, 
7. [GitHub Spec Kit: generated artifacts, spec-driven.md philosophy, and the lean preset](#github-spec-kit-generated-artifacts-spec-drivenmd-philosophy-and-the-lean-preset) - Source tier: Vendor documentation (open-source project and methodology essay published by GitHub) | Evidence type: Vendor documentation and methodology essay (opinion)
8. [Birgitta Böckeler, Understanding Spec-Driven Development: Kiro, spec-kit, and Tessl (martinfowler.com, 2025)](#birgitta-böckeler-understanding-spec-driven-development-kiro-spec-kit-and-tessl-martinfowlercom-2025) - Source tier: Practitioner post (expert opinion on a curated, well-regarded site; not peer-reviewed) | Evidence type: Single-practitioner trial (hands-on tries of three tools on a small bug and a 3-5 point fe
9. [Sean Grove (OpenAI), The New Code (AI Engineer World's Fair, 2025)](#sean-grove-openai-the-new-code-ai-engineer-worlds-fair-2025) - Source tier: Talk (conference keynote-style session, about 21 minutes) | Evidence type: Opinion, illustrated with an OpenAI case (Model Spec and the GPT-4o sycophancy rollback)
10. [OpenSpec (Fission AI): change deltas and current specs](#openspec-fission-ai-change-deltas-and-current-specs) - Source tier: Vendor documentation (open-source project docs) plus consultancy opinion (Thoughtworks Tec | Evidence type: Vendor documentation (OpenSpec) and opinion based on internal team reports (Thoughtworks R
11. [AWS Kiro: specs, Quick Spec and review gates (2026)](#aws-kiro-specs-quick-spec-and-review-gates-2026) - Source tier: Vendor documentation and vendor blog post; one practitioner post (Böckeler, Thoughtworks)  | Evidence type: Vendor documentation; vendor anecdote; single-practitioner trial (Böckeler)
12. [Ink & Switch Patchwork lab notebook and Geoffrey Litt on AI edits as reviewable changes in documents (2024 to 2025)](#ink--switch-patchwork-lab-notebook-and-geoffrey-litt-on-ai-edits-as-reviewable-changes-in-documents-2024-to-2025) - Source tier: Practitioner post (independent research lab notebook and researcher's newsletter; not peer | Evidence type: Single-practitioner trial (small research team dogfooding prototypes, plus interviews with
13. [Workslop: Stanford Social Media Lab and BetterUp Labs (Harvard Business Review, Sept 2025)](#workslop-stanford-social-media-lab-and-betterup-labs-harvard-business-review-sept-2025) - Source tier: Practitioner/business press article (HBR, not peer-reviewed) reporting a vendor-run survey | Evidence type: Survey (online, self-report, cross-sectional)
14. [Jakob Nielsen, How Little Do Users Read? (NN/g, 2008)](#jakob-nielsen-how-little-do-users-read-nng-2008) - Source tier: Consultancy opinion and analysis (NN/g) of a peer-reviewed dataset | Evidence type: Observational study (instrumented browsers in naturalistic use), with Nielsen's own reanal
15. [Kent Beck on spec-driven development and learning during implementation (2025 to 2026)](#kent-beck-on-spec-driven-development-and-learning-during-implementation-2025-to-2026) - Source tier: Practitioner post (social media), quoted by another practitioner | Evidence type: Opinion
16. [Amazon six-page narrative memos and silent reading at the start of meetings](#amazon-six-page-narrative-memos-and-silent-reading-at-the-start-of-meetings) - Source tier: Practitioner post (CEO shareholder letter; company's own description of its practice) | Evidence type: Opinion (executive's description of internal practice, with anecdotal observation; no data
17. [Donald Knuth, Literate Programming (The Computer Journal, 1984)](#donald-knuth-literate-programming-the-computer-journal-1984) - Source tier: Peer-reviewed (journal article) | Evidence type: Single-practitioner trial (author's own experience building TeX, TANGLE and WEAVE in WEB) 
18. [This repository (leesinclair.dev): Spec Kit output measured from git](#this-repository-leesinclairdev-spec-kit-output-measured-from-git) - Source tier: Primary data, self-measured | Evidence type: Single-project measurement (n=1), not a study

## Thoughtworks Technology Radar vol 35 (4 Nov 2026): AI-driven documentation sprawl, Agent instruction bloat, Progressive context disclosure, and the GitHub Spec Kit blip

### Source

- **Citation:** 
> Thoughtworks, Technology Radar Volume 35, published 4 Nov 2026. Blips: 'AI-driven documentation sprawl' (Techniques, Caution, new, https://www.thoughtworks.com/radar/techniques/ai-driven-documentation-sprawl); 'Agent instruction bloat' (Techniques, Caution, last updated 4 Nov 2026, first published 15 Apr 2026, https://www.thoughtworks.com/radar/techniques/agent-instruction-bloat); 'Progressive context disclosure' (Techniques, moved Trial to Adopt in Nov 2026, https://www.thoughtworks.com/radar/techniques/progressive-context-disclosure); 'GitHub Spec Kit' (Languages & Frameworks, Assess, published 15 Apr 2026 in vol 34, flagged 'NOT ON THE CURRENT EDITION', https://www.thoughtworks.com/radar/languages-and-frameworks/github-spec-kit). Also vol 35 'OpenSpec' blip #82 (Tools, moved Assess to Trial).
- **Source tier:** 
> Consultancy opinion (Thoughtworks Technology Radar, an editorial assessment by Thoughtworks' Technology Advisory Board based on its project teams' experience).
- **Access status:** 
> Fully read: all four blip pages fetched and read in full on 2026-12-08, plus the OpenSpec blip text on the vol 35 Tools page, and the Anthropic post the Radar links for the 80% claim.
- **Sponsor and incentive:** 
> Thoughtworks is a software consultancy that sells delivery and AI-adoption services; a Caution on tool-generated documentation and an Adopt on context engineering both fit advisory work. No vendor relationship with Spec Kit or BMAD is stated. The 80% claim comes from Anthropic, which sells Claude Code and the Claude models the claim is about.
- **Evidence type:** 
> Opinion grounded in unquantified reports from Thoughtworks project teams. No numbers, samples or methods are given in the blips. The 80% figure is a vendor statement (Anthropic) about its own evaluations.

### Claims

- **Key claims:** 
> AI-driven documentation sprawl (Caution, new in vol 35): occurs when teams use AI agents and SDD tools 'such as Spec-kit or BMAD' to generate large volumes of Markdown. Polished AI docs 'create an illusion of software quality and rapid progress'. Documentation 'rarely passes through automated quality gates or CI tests', so repositories accumulate 'verbose, unmaintained and contradictory specs that developers lack the time to clean up', a 'big ball of documentation mud'. For agents, outdated ADRs and conflicting specs 'consume valuable context and provide unreliable information' and 'can lead AI tools astray and result in poor code generation'. Recommendation: 'treat Markdown as a first-class artifact, spending deliberate human effort to prune, refine and consolidate generated context files'. Agent instruction bloat (Caution, updated Nov 2026): AGENTS.md guidance, process skills and workflows grow 'long, contradictory and stale', worse when teams import external instruction sets wholesale ('agent skill cognitive surrender'). Fix: first convert instructions into deterministic hooks or checks; then reevaluate instructions against each new model and delete what it no longer needs ('progression testing, rather than regression testing'); progressive context disclosure keeps the rest out of the way. The April 2026 version added that models attend less to content in the middle of long contexts and that research suggests hand-written AGENTS.md files often beat LLM-generated ones. Progressive context disclosure (moved to Adopt): bootstrap the LLM with essential context and let responses or user input trigger loading more; in coding, keep AGENTS.md lean with links to documentation the agent can look up; it reduces token cost and helps counter context rot. GitHub Spec Kit (Assess, April 2026, not re-blipped in vol 35): teams experimented mostly in brownfield; a useful constitution captures scope, domain context, tech versions, standards, repo structure; challenges included instruction bloat leading to context rot, and 'unnecessary defensive checks and overly verbose markdown outputs that increased cognitive load'; customising templates (limiting the number of generated markdown files, reducing console verbosity) helped; experienced engineers with strong clean-code and architecture practice get the most value. OpenSpec (Trial, vol 35): changes are deltas against a persistent source-of-truth spec; 'spec files are Markdown that agents generate prolifically'; archiving change deltas mitigates this, but the persistent spec 'still requires discipline'.
- **Figures:** 
> Rings: AI-driven documentation sprawl = Caution (Techniques, Nov 2026, new). Agent instruction bloat = Caution (Apr 2026 and again Nov 2026). Progressive context disclosure = Adopt (Nov 2026), previously Trial (Apr 2026); the blip page shows only those two entries. GitHub Spec Kit = Assess (Apr 2026, vol 34); vol 35 shows it as 'NOT ON THE CURRENT EDITION'. OpenSpec = Trial (vol 35, moved from Assess in April). 80% figure: the Agent instruction bloat blip says 'Anthropic removed over 80% of Claude Code's system prompt for its latest models with no measurable loss', linking to Anthropic's 'The new rules of context engineering for Claude 5 generation models' (Thariq Shihipar, claude.dev blog, 24 Jul 2026), which says: 'We removed over 80% of Claude Code's system prompt for models like Claude Opus 5 and Claude Fable 5 with no measurable loss on our coding evaluations.' The Radar's wording matches the source, but drops the qualifier 'on our coding evaluations'. No other numbers in the blips.
- **Direct quotes:** 
> 1. Documentation sprawl: 'Because AI can produce polished, professional-looking docs in seconds, the result can create an illusion of software quality and rapid progress.' 2. Documentation sprawl: 'repositories rapidly accumulate verbose, unmaintained and contradictory specs that developers lack the time to clean up, resulting in a chaotic "big ball of documentation mud."' 3. Documentation sprawl: 'Unlike source code, however, documentation rarely passes through automated quality gates or CI tests.' 4. Documentation sprawl: 'teams must treat Markdown as a first-class artifact, spending deliberate human effort to prune, refine and consolidate generated context files' 5. Agent instruction bloat (Nov 2026): 'reevaluate instructions against each new model and delete those it no longer needs; progression testing, rather than regression testing.' 6. Agent instruction bloat: 'Anthropic removed over 80% of Claude Code's system prompt for its latest models with no measurable loss' 7. Progressive context disclosure: 'keep your AGENTS.md lean and provide links to documentation that the agent can look up when needed.' 8. GitHub Spec Kit (Apr 2026): 'Teams did report rough edges, including unnecessary defensive checks and overly verbose markdown outputs that increased cognitive load.' 9. OpenSpec (vol 35): 'spec files are Markdown that agents generate prolifically.'

### Relevance

- **Evidence of sprawl:** 
> Qualitative only. The documentation sprawl blip names Spec-kit and BMAD as sources of 'large volumes of Markdown' and describes repositories accumulating 'verbose, unmaintained and contradictory specs' that developers lack time to clean up. The Spec Kit blip reports 'overly verbose markdown outputs that increased cognitive load'. The OpenSpec blip says agents generate spec Markdown 'prolifically'. No markdown-to-code ratios or counts are given.
- **Human review time:** 
> Not measured. The sprawl blip says developers 'lack the time to clean up' and asks for 'deliberate human effort'; the Spec Kit blip mentions increased cognitive load. No time figures.
- **Effect on agent performance:** 
> The Radar treats this separately from humans and says it hurts: obsolete or contradictory documents 'consume valuable context and provide unreliable information' and 'can lead AI tools astray and result in poor code generation'. Instruction bloat makes it likelier 'important rules are ignored' (Apr 2026), and models attend less to content in the middle of long contexts. Cites research that hand-written AGENTS.md files are often more effective than LLM-generated ones (links arXiv 2601.20404). Cites Anthropic's 80% system-prompt cut with no measurable loss as evidence that less instruction can be as good.
- **Interface modality:** Not addressed. The blips do not discuss chat versus document editors or review GUIs.
- **Granularity mechanism:** 
> Progressive context disclosure (Adopt): essential context first, more loaded on demand, lean AGENTS.md linking out to documentation; skills and MCP tools deferred until used. Spec Kit teams moved reusable guidance into skills and limited the number of generated markdown files. OpenSpec splits work into change deltas against a persistent spec and archives the deltas. Instruction bloat: convert rules to deterministic hooks or checks first. All of this is aimed at the agent's context, not at human attention.
- **Planning time:** 
> Not addressed directly. The Spec Kit blip notes a spec, plan, tasks, coding, review lifecycle 'helped surface issues earlier' in brownfield systems where rework 'stems from unclear intent, hidden assumptions and late discovery of constraints'. The April 2026 Spec Kit blip describes two camps: minimal structure relying on improving agents, versus defined workflows and detailed specifications. No view on how long planning should take.
- **Doc lifecycle stance:** 
> Maintained, pruned artifacts: 'treat Markdown as a first-class artifact' with deliberate human pruning and consolidation. Favourable to spec-anchored living specs (OpenSpec's persistent source-of-truth spec with archived deltas, moved to Trial), with the warning that the persistent spec 'still requires discipline'. Delete instructions a newer model no longer needs.
- **Mitigation offered:** 
> 1. Treat Markdown as a first-class artifact; humans prune, refine and consolidate generated context files. 2. Convert instructions into deterministic hooks or checks. 3. Re-evaluate instructions against each new model and delete what is no longer needed ('progression testing'). 4. Progressive context disclosure: lean AGENTS.md with links, load detail on demand. 5. For Spec Kit, customise templates and instructions to limit the number of generated markdown files and reduce console verbosity; move reusable guidance into skills. 6. Spec-anchored delta workflows such as OpenSpec, with archived change deltas.

### Caveats

- **Counterpoints:** 
> The Radar does not argue for less planning; it keeps Spec Kit in Assess and OpenSpec in Trial and reports that a spec-plan-tasks lifecycle surfaced issues earlier. It also does not propose a document interface for humans: its fix is human curation plus progressive disclosure aimed at the agent's context. Its 'first-class artifact' line supports treating docs like source code (quality gates, pruning), which agrees with Lee's docs-as-source angle, but it frames the cost as maintenance burden, which cuts against generating more of it. The instruction-bloat advice to delete instructions each model generation argues against long-lived, ever-growing documentation.
- **Limitations stated:** 
> No data, sample or method is given; the blips rest on unquantified reports from Thoughtworks teams. Thoughtworks is a consultancy with its own incentives. The Spec Kit blip dates from April 2026 and is marked as not on the current edition. The 80% claim is a vendor's statement about its own models and evaluations; the Radar drops the 'on our coding evaluations' qualifier. The Radar's Spec Kit spelling varies ('Spec-kit' in the sprawl blip, 'GitHub Spec Kit' elsewhere).

### Other info

- **Name:** 
> Thoughtworks Technology Radar vol 35 (4 Nov 2026): AI-driven documentation sprawl, Agent instruction bloat, Progressive context disclosure, and the GitHub Spec Kit blip

## Colin Eberhardt (Scott Logic), Putting Spec Kit through its paces: radical idea or reinvented waterfall? (26 Nov 2025)

### Source

- **Citation:** 
> Colin Eberhardt, 'Putting Spec Kit Through Its Paces: Radical Idea or Reinvented Waterfall?', Scott Logic blog, 26 Nov 2025. https://blog.scottlogic.com/2025/11/26/putting-spec-kit-through-its-paces-radical-idea-or-reinvented-waterfall.html
- **Source tier:** Practitioner post (Eberhardt is Scott Logic's CTO; company blog).
- **Access status:** 
> Fully read: full article HTML downloaded and read on 2026-12-08. The linked git commits and timeline images were not opened.
- **Sponsor and incentive:** 
> Scott Logic is a software consultancy; no sponsor. It sells no SDD tool, so it has no direct incentive either way, though a sceptical, opinionated piece serves its thought-leadership marketing. Tooling used: GitHub Copilot with Claude Sonnet 4.5.
- **Evidence type:** 
> Single-practitioner trial: one developer, one hobby app (KartLog, a SvelteKit/Firestore PWA), re-implementing a feature he had already built and deleted, compared with his usual iterative workflow. Self-timed, not controlled.

### Claims

- **Key claims:** 
> Spec Kit produced 'a sea of markdown documents, long agent run-times and unexpected friction'. Plan-step output 'feels quite excessive' (a 444-line module contract that is 'Ironically ... 4x the length of the actual module itself'). The time went on 'reviewing markdown or waiting for the agent to churn out more markdown' with no 'qualitative benefit to justify the overhead'. His iterative approach (small increments he can 'confidently review in 10 minutes', then functional testing) reached the goal 'much faster, and without any bugs'. He is 'around ten times faster' without SDD. Spec Kit markdown specs lack the formality of code ('Code is law'); much of the content is 'duplicative, and faux context'. Specifications are usually a 'point-in-time tool' that lose value once a feature ships, though architecture and design decisions ('the why') are worth capturing. Spec Kit is a return to waterfall ('drags you right back into the past'). Asking an agent to write '1000s of lines of markdown rather than just asking it to write the code is a misuse of this technology'. Caveats in its defence: Spec Kit is immature; he may be 'using it wrong'; he may not be the target audience (maybe it suits vibe coders or product owners). Conclusion: SDD is 'a radical idea' worth debating but not 'a viable process, at least not in its purest form, as exemplified by Spec Kit'.
- **Direct quotes:** 
> 1. Intro: 'The experience wasn't great, a sea of markdown documents, long agent run-times and unexpected friction.' 2. Plan step: 'It isn't entirely clear whether you are supposed to review the output of the Plan step, but the contents detailed above feels quite excessive.' 3. Spec Kit Process Overview: 'Ultimately a lot of time spent reviewing markdown or waiting for the agent to churn out more markdown. I didn't see any qualitative benefit to justify the overhead.' 4. A Critique of SDD: 'The simple fact is I am a lot more productive without SDD, around ten times faster.' 5. Code is the law: 'Much of the content within the various Spec Kit steps is duplicative, and faux context.' 6. Code is the law: 'Code can give you the 'what', but cannot tell you the 'why'' 7. A return to waterfall?: 'Spec Kit drags you right back into the past!' 8. Are agents better at writing markdown or code?: 'asking an agent to write 1000s of lines of markdown rather than just asking it to write the code is a misuse of this technology.' 9. Parting thoughts: 'For now, the fastest path is still iterative prompting and review, not industrialised specification pipelines.'

### Relevance

- **Evidence of sprawl:** 
> Strongest single illustration in the set. 2,577 lines of markdown for 689 lines of code (about 3.7:1) on feature 1, and 2,262 lines for ~300 LOC (about 7.5:1) on feature 2. A 444-line module contract was four times the length of the module it described. He calls much of it 'duplicative, and faux context', with invented rationale (designing for users 'wearing gloves at the circuit'). He also doubts the Plan output needed reading: '2 hour review (might not have been needed)'.
- **Human review time:** 
> Spec Kit: 3.5 hrs review for feature 1 (as totalled; per-step figures are inconsistent, see figures), ~2 hrs for feature 2, with 2 hours on the Plan output alone. Baseline: 15 min code review plus 9 min functional testing for ~1,000 LOC.
- **Effect on agent performance:** 
> No measured effect. He reports the code quality was 'just fine' but had one obvious bug, and the markdown 'didn't result in a better product'. He argues models are trained mostly on code, so writing code directly is a better use of them, and that foundation-model planning will outpace prompt-template pipelines. Opinion, not measurement.
- **Interface modality:** 
> GitHub Copilot chat with Spec Kit slash-command custom agents; edits to specs were made 'via the chat'. He reviewed generated markdown files and git commits. He does not discuss a document editor or GUI review interface.
- **Granularity mechanism:** 
> Not proposed for specs. His own alternative is granularity by increment: prompt for 'a modest size increment, something I feel I can confidently review in 10 minutes', test functionally, then review the previous step's code while the agent builds the next. He split the Spec Kit work into two features himself.
- **Planning time:** 
> Against long upfront planning: Spec Kit's sequential flow is a return to waterfall, and because 'code is now cheap' it should be thrown away and regenerated rather than planned in markdown. He does credit Harper Reed's lighter workflow (hone the idea in chat, have a reasoning model write a plan, review it, implement) with letting him build larger increments.
- **Doc lifecycle stance:** 
> Specs are 'a point-in-time tool for steering implementation' that lose value once a feature is complete; rejects 'Specification is the law' (spec-as-source). Keeps architecture and design-decision records as valuable.
- **Mitigation offered:** 
> Drop SDD in favour of small iterative prompts with immediate functional testing and code review; capture architecture and design decisions (the 'why') rather than full specs. No Spec Kit configuration fix is offered.

### Caveats

- **Counterpoints:** 
> Cuts against Lee's thesis on several points: he finds no payoff from longer upfront planning, rejects docs-as-source ('Code is law'), sees specs as disposable after shipping, and prefers chat-plus-code iteration. It supports the sprawl diagnosis and the idea that only decisions are worth keeping, which is close to 'split docs so attention goes to the essential parts'. He did no reading or review through a document interface, so it says nothing either way about interface. He admits he may have used Spec Kit wrongly and may not be its target user.
- **Limitations stated:** 
> Stated by author: hobby app, he may be 'using it wrong', he may not be the target audience, Spec Kit is immature. Obvious: n=1, self-timed, re-implementing a feature he had already built (so the baseline had prior knowledge, and the spec was easy to write), different LOC between conditions (689 vs ~1,000), GitHub Copilot with Claude Sonnet 4.5 in late 2025 (older models and an older Spec Kit). Internal arithmetic inconsistencies: per-step stats do not sum to the printed totals and the Tasks block duplicates the Plan block; prose line counts (189) differ from stat lines (161, 230). He says he will report 'tokens consumed' but gives no token figures. Hill (ESEM 2026) summarises this post as 'roughly ten times slower' and 'buggy code', which slightly overstates a single trivial bug.

### Other info

- **Name:** 
> Colin Eberhardt (Scott Logic), Putting Spec Kit through its paces: radical idea or reinvented waterfall? (26 Nov 2025)

### Fields with unverified values (those values omitted above)

- figures

## Brenn Hill, Specification Artifacts in Open-Source Pull Request Workflows Do Not Reduce Defects (ESEM 2026, LIPIcs vol. 394, art. 84)

### Source

- **Citation:** 
> Brenn Hill (Independent Researcher, Germany), 'Specification Artifacts in Open-Source Pull Request Workflows Do Not Reduce Defects: An Empirical Test of Spec-Driven Development Claims', 20th International Symposium on Empirical Software Engineering and Measurement (ESEM 2026), LIPIcs vol. 394, Article No. 84, pp. 84:1 to 84:20, Software Engineering in Practice Track. DOI 10.4230/LIPIcs.ESEM.2026.84. https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.84 . Full version: https://zenodo.org/records/19432099 ; dataset: https://doi.org/10.5281/zenodo.19415187
- **Source tier:** Peer-reviewed (conference proceedings, CC-BY 4.0, open access).
- **Access status:** 
> Fully read: Dagstuhl PDF downloaded and the abstract, introduction, related work, dataset, variables, discussion and threats-to-validity sections read on 2026-12-08. Results tables skimmed; Zenodo full version and dataset not opened.
- **Sponsor and incentive:** 
> Independent researcher; no funding or acknowledgements found in the text. No product to sell. The paper is framed as a test of vendor claims (GitHub Spec Kit, Kiro, GitHub Copilot Academy), so its framing is sceptical of vendors.
- **Evidence type:** 
> Observational study: 88,052 merged PRs across 119 purposively sampled open-source repositories, with within-author fixed effects, propensity score matching on just-in-time risk profiles, SZZ defect tracing and twelve robustness checks. Post-hoc analyses, not pre-registered.

### Claims

- **Key claims:** 
> Tests five hypotheses taken verbatim from SDD vendor claims (fewer defects, less rework, quality of spec predicts outcomes, specs constrain AI change scope). 'None of the five hypotheses are supported.' After propensity score matching, spec'd and unspec'd PRs are 'indistinguishable in defect introduction'. Rework shows no protective effect. Specification quality predicts neither defects nor rework, and specs do not constrain the scope of AI-tagged changes. The raw positive association between specs and defects is 'explained by task complexity: developers spec their hardest work.' Conclusion: 'Specification artifacts proxy for task complexity, not quality improvement.' Critical caveat: what is measured is 'overwhelmingly references to tracking issues and tickets', not SDD tool output, 'which no repository in the sample commits'; so 'SDD tool adoption itself remains untested'. Discussion argues vendors 'conflate directing the AI ... with ensuring quality': 'Direction is not quality.' No SDD vendor has published empirical evidence for its quality claims. The author does 'not argue that thinking about requirements is wasted effort'.
- **Figures:** 
> Sample: 119 open-source repositories, 17 languages, collected 28 Mar to 3 Apr 2026 with a 365-day lookback (PRs roughly Apr 2025 to Apr 2026); 100,247 PRs collected, 12,195 bot PRs excluded, 88,052 analysed. Purposive two-wave sample (43 then 77 repos, one dropped), deliberately enriched for strong specification practice; sample size not fixed in advance. 24,298 of 88,052 PRs (27.6%) classed as spec'd; 97.5% of these via issue or ticket references (GitHub issue #N with linking keyword 46.7%, issue URL 29.8%, ticket ID 21.0%, external doc URL 2.3%), and only 24 PRs (0.1%) via a filled requirements section in the PR body. 25,209 artifacts quality-scored. 103 repos SZZ-covered; 9,754 bug-introducing PRs. 5,989 AI-tagged PRs; median AI tag rate 1.2%. Results: defects after matching -0.6 pp, p = 0.133; rework +1.2 pp, p = 0.001 within-author, +0.5 pp, p = 0.146 matched; spec quality vs defects p = 0.164, vs rework p = 0.860; spec x AI scope interaction p = 0.997. One subgroup (repos with no detected AI use, 3,562 PRs): specs associated with less rework, -3.3 pp, p = 0.014, which fails Bonferroni correction across six subgroup tests. Spec'd PRs add 1.8x more lines, touch 2.3x older files, involve 1.3x more prior developers; their authors have fewer prior commits (median 64 vs 116). AI detection: 98.8% precision, 24.2% recall. SDD output audit: zero matches for .specify/, .speckit/, .kiro/ or spec-kit across all 100,247 PRs' titles, descriptions and changed-file paths, and none in a file-tree audit of all 119 default branches (April and July 2026).
- **Direct quotes:** 
> 1. Abstract (Method): 'What we measure is specification artifacts – overwhelmingly references to tracking issues and tickets – rather than SDD tool output, which no repository in the sample commits.' 2. Abstract (Results): 'None of the five hypotheses are supported.' 3. Abstract (Results): 'The positive raw association between specification artifacts and defects is explained by task complexity: developers spec their hardest work.' 4. Abstract (Conclusion): 'Specification artifacts proxy for task complexity, not quality improvement. SDD tool adoption itself remains untested: no repository in the sample commits such output.' 5. Section 6.2: 'an agent faithfully executing a spec will reproduce every gap, ambiguity, and wrong assumption in that spec. Direction is not quality.' 6. Section 6.3, quoting grafana/grafana's .gitignore: 'Spec-kit files shouldn't be committed without a major design process.' 7. Section 6.3: 'Where these tools are used at all here, their artifacts are deliberately kept out of the repository' 8. Section 6.3: 'We do not argue that thinking about requirements is wasted effort.' 9. Section 7.1: 'should not be read as a measurement of SDD tool adoption – a claim not merely untested here but untestable in this sample'

### Relevance

- **Evidence of sprawl:** 
> Indirect but telling. No repository in a 119-repo sample commits Spec Kit or Kiro output, and three large projects (apache/airflow and apache/spark ignore .kiro/; grafana/grafana ignores .specs with the comment 'Spec-kit files shouldn't be committed without a major design process') deliberately keep it out of version control. That suggests mature projects treat SDD output as disposable or untrustworthy, not as source. No volume or markdown-to-code figures.
- **Human review time:** Not measured.
- **Effect on agent performance:** 
> Within 5,989 AI-tagged PRs, specs affect neither defects (p = 0.424) nor rework (p = 0.399), and do not constrain AI change scope (interaction effectively zero, p = 0.997). But the author cannot tell whether a spec was given to the agent, written afterwards or never read, and 'a genuinely agentic workflow ... is barely represented here'.
- **Interface modality:** Not addressed.
- **Granularity mechanism:** 
> Not addressed as a mechanism. The quality rubric scores specs on the dimensions SDD tools prescribe (requirements, acceptance criteria, architecture, error states), and better-scored specs do not predict better outcomes.
- **Planning time:** 
> Indirect: developers already invest specification effort 'in proportion to task complexity'. The null admits two readings: no effect, or a small protective effect hidden by residual task selection. 'Any protective effect is smaller than this study can detect.' The author explicitly does not claim thinking about requirements is wasted; the test is of artifacts, not of time spent thinking.
- **Doc lifecycle stance:** 
> No stance prescribed. Observes that projects keep SDD tool output out of the repository, i.e. treat it as transient.
- **Mitigation offered:** 
> None for practitioners. Calls on vendors, who 'have the data', to run controlled evaluations, and suggests a pre-registered confirmatory test as the next step.

### Caveats

- **Counterpoints:** 
> Cuts against 'longer planning and docs as source' by finding that specification artifacts (mostly linked issues) do not reduce defects or rework, and that quality-scored specs do not predict outcomes. But it does not test Spec Kit itself, documents written for humans to read, a document interface, or planning time, so it cannot refute Lee's fix; it mainly undercuts vendor quality claims. The no-AI subgroup showing less rework (-3.3 pp) is the one result in favour of specs, flagged as suggestive only. The 'Direction is not quality' argument supports treating specs as steering, not as guarantees.
- **Limitations stated:** 
> Stated by author: construct gap (issue references are not SDD practice; SDD adoption 'untestable in this sample'); artifacts versus process (if the benefit comes from thinking, the measure is too coarse); cannot observe whether agents consumed specs; SZZ misattribution and confounding by indication; LLM-applied quality rubric with limited human validation and a non-random scored subsample; possible control-group contamination (verbal or external specs); AI tagging recall only 24.2%; open-source only, not to be extrapolated to commercial teams; purposive, non-random sample; most PRs predate widespread agentic coding; five hypotheses uncorrected, all analyses post-hoc, sample size not fixed in advance. Obvious: single independent author.

### Other info

- **Name:** 
> Brenn Hill, Specification Artifacts in Open-Source Pull Request Workflows Do Not Reduce Defects (ESEM 2026, LIPIcs vol. 394, art. 84)

## Markus Eisele, When AI Writes the Code, Specifications Need an Exit Strategy (O'Reilly Radar, 17 Aug 2026)

### Source

- **Citation:** 
> Markus Eisele, "When AI Writes the Code, Specifications Need an Exit Strategy", O'Reilly Radar, 17 August 2026. https://www.oreilly.com/radar/when-ai-writes-the-code-specifications-need-an-exit-strategy/ (mirrored at https://oreillyradar.substack.com/p/when-ai-writes-the-code-specifications). Extended and rewritten from Eisele's newsletter The Main Thread and republished with the author's permission.
- **Source tier:** 
> Practitioner post / opinion essay on an editorial publisher's site (O'Reilly Radar). Not peer reviewed. It cites several arXiv preprints and practitioner posts for supporting figures.
- **Access status:** 
> Body read through a fetch tool that returned section headings, short verbatim quotes and summaries (the oreilly.com page itself returned Access Denied to a direct request; the Substack mirror was read via the fetch tool). Not every paragraph was seen verbatim. Cited studies were not opened.
- **Evidence type:** 
> Opinion grounded in the author's practitioner experience, supported by citations to other people's experiments (arXiv preprints on requirements repair, SWT-Bench, TLA+ generation) and practitioner write-ups (Dexter Horthy / HumanLayer on Research-Plan-Implement, Simon Willison, Thariq Shihipar). The 'second system' observation itself is anecdotal, with no data.

### Claims

- **Key claims:** 
> 1) The 'second system': after months of spec-driven agent work a repository can hold a parallel body of Markdown (requirements, research notes, designs, plans, task lists) that drifts from the code, because code changes daily and prose is updated rarely. 2) 'Code is the fact': code is actual behaviour and the ultimate executable specification; durable facts belong in their native artifacts (code, schemas, tests, policies, configuration, telemetry). 3) 'Written words are for the delta': a spec, which he prefers to call a change brief, should describe only the difference between existing and intended functionality. 4) The change brief should contain: intended outcome and non-goals (where necessary); known unknowns and decisions needing human judgment; affected system boundaries and authoritative interface artifacts; functional and nonfunctional constraints that differ from today; acceptance criteria/test scenarios covering the risky path. 5) Specs need an exit strategy: once the change ships most of the brief should be removed; temporary reasoning is discarded and each surviving fact moved to its native artifact. Only a small number of decision records survive, and only when nothing else can hold the rationale (for example, to stop a future team repeating an expensive investigation). 6) 'Context is an engineering budget': large specs burn tokens but the bigger cost is lost attention; agents slowly shift attention away from natural-language specs toward stronger signals in the codebase; a spec that leaves too little room for the repository defeats its purpose. Progressive disclosure is the better fit: a concise AGENTS.md, a few broad stable rules, pointers to deeper material. 7) More generated planning means more material for humans to review and approve, raising reviewer burden; reviewers who read plans but treat generated code as compiler output are reviewing the wrong artifact. 8) Judgment belongs in the workflow: give the agent the outcome and let it judge how much process the task needs (citing Willison); when uncertainty exceeds its authority it should surface the problem and ask. 9) He explicitly does not advocate one-shot prompting or vibe coding; some specifications are still needed. 10) A lighter operating model: start from code and operational evidence; define the delta, boundaries and known unknowns; add research, prototypes, design alignment or stronger verification only where risk requires; read and review the implementation, not just the plan; at release discard temporary reasoning and preserve surviving facts natively.
- **Figures:** 
> All figures are reported from cited sources or are illustrative, not Eisele's own measurements. 'Six months' of spec-driven agent work is an illustrative scenario for the second system. Research-Plan-Implement plans 'could reach 1,000 lines' (from Dexter Horthy's retrospective) and implementations drifted from them. Jia et al. 2025 (arXiv:2505.07270): targeted repair of ambiguous requirements 'improved the results by roughly 31%'. Mündler et al. 2024 SWT-Bench (arXiv:2406.12952): generated tests gave 'double the precision of a software repair agent' when used to filter fixes. Bisharat et al. 2026 (arXiv:2606.05792): 30 models asked to translate natural language into TLA+; best reached 'about 27% syntactic correctness and 9% semantic correctness'. 'Three years' refers to an anecdote about a long-lived bug becoming a de facto contract.

### Relevance

- **Evidence of sprawl:** 
> Describes sprawl qualitatively: a 'second system' of requirements, research notes, designs and task lists accumulating beside the code after months of spec-driven work, updated weeks after the code last changed. Cites Research-Plan-Implement plans reaching about 1,000 lines with implementations drifting from them. Notes that more generated planning produces 'a lot more material to be reviewed and approved'. No markdown-to-code ratio or measurement of whether anyone reads the documents.
- **Human review time:** 
> No measured times. Qualitative claim that generated specs increase the burden on human reviewers, and an anecdote that engineers reviewed long RPI plans while treating generated code 'almost like compiler output'. Contrasts with pre-AI waterfall teams 'reading folders full of paper over the weekend'.
- **Effect on agent performance:** 
> Argues more spec context hurts: tokens cost money but lost attention is the bigger cost; agents drift from natural-language specs toward codebase signals over a session. Recommends progressive disclosure and a concise AGENTS.md. Opinion and experience, not measured in the piece.
- **Interface modality:** 
> Does not discuss chat vs document editor vs GUI. Implicitly favours native engineering artifacts (code, schemas, tests, OpenAPI-style interface definitions, config, telemetry) over prose Markdown, and says humans should review the implementation itself rather than only the plan.
- **Granularity mechanism:** 
> Deltas: the brief describes only the change. Risk-scaled process: add research, prototypes, design alignment or stronger verification only where risk requires. Progressive disclosure for agent context: concise AGENTS.md with build commands, layout and architectural boundaries, plus pointers to deeper material. Decision-focused content: the brief lists known unknowns and decisions needing human judgment, and acceptance tests only for the risky path.
- **Planning time:** 
> Planning should be proportionate to risk and the agent should judge how much process a task needs (citing Willison). Warns that exhaustive upfront plans (1,000-line RPI plans) did not hold, as implementations drifted. Not against planning: change briefs and stronger verification remain for risky changes. No time figures.
- **Doc lifecycle stance:** 
> Temporary brief deleted after shipping. Durable facts migrate to native artifacts (code, tests, schemas, config, telemetry); only a few short decision records survive. Explicitly against prose specs as a permanent copy of the software.
- **Mitigation offered:** 
> The change brief (five-item contents) plus an exit step at release; the five-step 'lighter operating model'; progressive disclosure via a concise AGENTS.md; keeping durable knowledge in native authoritative artifacts; agent judgment about process depth with escalation to a human when uncertainty exceeds its authority; using generated tests and executable checks as verification rather than relying on prose.

### Caveats

- **Counterpoints:** 
> Cuts directly against docs-as-source / spec-as-source: says code is the specification and specs should expire after shipping. Cuts against longer planning: large plans drift and burn attention; process should be scaled to risk. Partly supports split docs (progressive disclosure, small deltas) but routes durable knowledge to code and tests rather than to a document interface. Says review effort belongs on the implementation, not the plan, which undercuts a document-review interface as the main fix.
- **Limitations stated:** 
> Opinion piece; the second-system observation is anecdotal with no data or sample. Figures are borrowed from other studies with different setups (requirements repair, test generation, TLA+), not from measuring spec sprawl. Author works for IBM Research and cites IBM material. Does not name or test specific tools (no mention of Spec Kit, Kiro or Tessl). Modernisation framing reflects enterprise Java experience and may not generalise to small or greenfield projects.

### Other info

- **Name:** 
> Markus Eisele, When AI Writes the Code, Specifications Need an Exit Strategy (O'Reilly Radar, 17 Aug 2026)

### Fields with unverified values (those values omitted above)

- direct_quotes
- sponsor_and_incentive

## Amelia Wattenberger (Augment Code), What spec-driven development gets wrong (20 Feb 2026, updated 18 Jun 2026)

### Source

- **Citation:** 
> Amelia Wattenberger, "What spec-driven development gets wrong", Augment Code blog, 20 February 2026, last updated 18 June 2026. https://www.augmentcode.com/blog/what-spec-driven-development-gets-wrong . Related earlier essay: Amelia Wattenberger, "Why Chatbots Are Not the Future of Interfaces", wattenberger.com, 26 April 2023. https://wattenberger.com/thoughts/boo-chatbots
- **Source tier:** 
> Vendor blog post (product marketing / practitioner opinion). The 2023 essay is a personal practitioner essay.
- **Access status:** 
> Fully read (full page text extracted from the Augment blog HTML). 2023 chatbot essay: title, date and selected quotes read via a fetch tool, not read in full.
- **Evidence type:** 
> Opinion with a single illustrative product walkthrough (a dark-mode toggle task in Intent). No study, data or user research reported.

### Claims

- **Key claims:** 
> 1) Only the code can be fully trusted; design docs, changelogs, READMEs, architecture diagrams and wikis go out of date almost instantly. 2) Keeping a written artifact in sync is a continuous, invisible, unrewarded cost; engineers work in bursts and the update loses to other work. Process, tooling and team values have all failed to fix this because they ask humans to do something they reliably will not do. 3) Spec-driven development is a sound idea (better than pasting prompts into chat) but a spec is a document and suffers the same decay. 4) Stale specs are worse than stale docs because agents execute an outdated plan confidently and do not flag it. 5) Fix: the spec is neither a human nor an agent artifact; both read and write it. A coordinator agent drafts the spec and task breakdown, the human edits and approves before anything runs, agents write back what they found, what changed and constraints they hit, and the human can pause and rewrite part of the spec at any time. 6) Junior-engineer analogy: a good junior updates the ticket when an assumption proves wrong and explains why; the human reviews the update and approves or pushes back. 7) Granularity is the key design problem: agents should surface decisions that change direction, not narrate every line. Too much and the spec becomes noise people learn to ignore; too little and you are guessing. 8) Result: the spec reflects what was built rather than what was planned, and nobody had to remember to update it. 9) Every documentation-first initiative has failed for the same reason; SDD will too unless agents share the maintenance. Related 2023 essay: chat boxes give no affordances, and good tools let users choose when to switch between implementation and evaluation; it is laborious to see what concretely changed in a chat exchange.
- **Direct quotes:** 
> "The only documentation you can 100% trust is the code itself." (opening line). "we keep asking humans to do a thing that humans reliably won't do" (paragraph 3). "But a spec is a document. And we just established what happens to documents." "The spec isn't a human artifact or an agent artifact. Both sides read from it and write to it." "A good junior doesn't narrate every line of code. They surface the decisions that change direction" "Too much and the spec becomes noise you learn to ignore. Too little and you're back to guessing what happened." "Every documentation-first initiative in software has failed for the same reason" "If agents can write code, they can update the plan. Let them." (closing). From the 2023 essay: "Good tools let the user choose when to switch between implementation and evaluation."

### Relevance

- **Evidence of sprawl:** 
> Argues that documentation decays because nobody maintains it, and that a stale spec misleads agents. Does not measure volume of generated documentation or whether anyone reads it. Raises the noise risk directly: an over-verbose agent-updated spec becomes 'noise you learn to ignore'.
- **Human review time:** 
> Not measured. Describes the human role as scanning the drafted spec, adding a missing line, approving, then reviewing code changes grouped by agent and task, and reviewing agent-written spec updates. Frames review as of decisions, not every line.
- **Effect on agent performance:** 
> Claims stale specs hurt agents (they execute an outdated plan confidently and do not flag problems). Does not address whether more spec text helps or hurts model performance. No data.
- **Interface modality:** 
> A shared living-spec document inside a dedicated product (Intent) that both humans and agents edit, with approval before execution, pause-and-rewrite, and code changes grouped by agent and task. Implicitly a document/GUI interface rather than chat; explicitly says SDD is better than pasting prompts into a chat window. Her 2023 essay argues chat is a poor interface because it hides affordances and makes it laborious to see what changed.
- **Granularity mechanism:** 
> Decision-level updates: agents surface only the decisions that change direction (e.g. reusing an existing theme context instead of a new store) rather than narrating every line. Phase gate: human approval of the drafted spec and task breakdown before any agent runs. Task breakdown into subtasks; code review grouped by agent and task.
- **Planning time:** 
> Light upfront planning: describe the goal, let a coordinator draft the spec, scan, edit, approve. The plan is then corrected continuously during execution rather than perfected upfront. No time figures.
- **Doc lifecycle stance:** 
> Living spec, maintained bidirectionally by humans and agents, intended to reflect what was actually built. Not deleted after shipping (no explicit retirement step), but also not hand-maintained by humans.
- **Mitigation offered:** 
> Augment's Intent product: coordinator agent drafts spec and tasks, human approval gate, agents write back discoveries and changed approaches, humans can pause and rewrite, code changes grouped by agent and task. Design principle: agents do their share of documentation maintenance, at decision granularity.

### Caveats

- **Counterpoints:** 
> Supports a document interface and docs maintained alongside code, but places maintenance on agents rather than humans and does not argue for longer planning (planning is light and corrected during execution). Its opening line ('only documentation you can 100% trust is the code itself') concedes code primacy, which cuts against strict docs-as-source. It warns that too much spec detail becomes ignored noise, supporting the sprawl concern. It offers no evidence that the living spec actually stays accurate or gets read.
- **Limitations stated:** 
> No limitations stated by the author. Obvious ones: vendor post promoting the author's own product; single illustrative example; no user study, metrics or comparison with other SDD tools; the 'granularity right' problem is named as unsolved design work; no evidence agent-written updates are accurate or that humans read them.

### Other info

- **Name:** 
> Amelia Wattenberger (Augment Code), What spec-driven development gets wrong (20 Feb 2026, updated 18 Jun 2026)

### Fields with unverified values (those values omitted above)

- figures
- sponsor_and_incentive

## Gloaguen, Mündler, Müller, Raychev, Vechev, Evaluating AGENTS.md (arXiv 2602.11988, Feb 2026)

### Source

- **Citation:** 
> Thibaud Gloaguen, Niels Mündler(-Sasahara), Mark Niklas Müller, Veselin Raychev, Martin Vechev. "Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?" arXiv:2602.11988 [cs.SE]. v1 12 Feb 2026; v2 23 Jun 2026; v3 29 Sep 2026. https://arxiv.org/abs/2602.11988 . ETH Zurich and LogicStar.ai.
- **Source tier:** Preprint (arXiv, not yet peer reviewed as far as the arXiv record shows).
- **Access status:** 
> Fully read: v3 PDF (main text, results tables, limitations, conclusion, and appendix sections on length and file provenance). v1 PDF abstract and key results paragraphs also read to compare wording, which changed between versions.
- **Evidence type:** 
> Controlled experiment: four agent/model pairs (Claude Code + Sonnet-4.5, Codex + GPT-5.2, Codex + GPT-5.1 Mini, Qwen Code + Qwen3-30B-Coder) on SWE-bench Lite (300 tasks, 11 repos) and a new benchmark of 138 tasks from 12 niche Python repos with developer-committed context files (called AGENTbench in v1, CTXbench in v3), under three conditions: no context file, LLM-generated (/init-style) file, developer-written file. One sample per agent per instance; trace analysis with an LLM judge.

### Claims

- **Key claims:** 
> 1) Context files do not generally improve task success rates but increase inference cost by over 20% on average, across LLMs, agents, and both LLM-generated and developer-committed files (v3 abstract). v1 abstract was stronger: context files 'tend to reduce task success rates compared to providing no repository context'. 2) LLM-generated context files lower success slightly (0.5 points on SWE-bench, 2 points on CTXbench on average; drops in 5 of 8 settings), not statistically significant, while adding steps and 20%/23% cost. 3) Developer-written files raise success by 2.4 points on average (not significant, p = 0.21; v1 reported about 4%), and significantly outperform LLM-generated ones (about 7 points, p = 0.038), but also raise steps and cost (up to 19%). They helped every agent except Claude Code. 4) Agents follow the instructions in context files (e.g. uv, repo-specific tools), so the lack of improvement is not an instruction-following failure; following them causes more testing, grepping, reading and writing, and more reasoning tokens. 5) Repository overviews, though recommended by agent vendors and present in almost all generated files, do not help agents find the relevant files any faster. 6) Stronger models do not write better context files; the generation prompt matters little; file length has no clear effect. 7) Recommendation: omit LLM-generated context files for now, contrary to agent developers' advice; human-written files should only contain instructions not already in the README or codebase (specific conventions, non-functional requirements, tooling) and be evaluated before adoption. v1 conclusion: 'unnecessary requirements from context files make tasks harder, and human-written context files should describe only minimal requirements.'
- **Figures:** 
> Benchmarks: SWE-bench Lite, 300 tasks from 11 popular Python repos (no developer context files); CTXbench, 138 instances from 12 niche Python repos, mined from 5,694 PRs; average context file 641 words (24 to 2,003), 9.7 sections. LLM-generated vs none: success -0.5 points (SWE-bench, p = 0.87) and -2 points (CTXbench, p = 0.37); +2.45 and +3.92 steps; cost +20% and +23% (p < 0.001%). Developer vs none (CTXbench): +2.4 points (p = 0.21), +3.34 steps, cost up to +19%. LLM vs developer: developer better by about 7 points on average, p = 0.038 (Cochran-Mantel-Haenszel, two-sided). Example cost per instance, Sonnet-4.5 on SWE-bench: $1.30 none vs $1.51 LLM-generated; GPT-5.2 on CTXbench: $0.38 none, $0.57 LLM, $0.54 developer. Reasoning tokens: LLM files +22% (GPT-5.2) and +10% (GPT-5.1 Mini) on SWE-bench, +14% and +10% on CTXbench; developer files +20% and +2%. Tool adherence: uv used 1.6 times per instance when mentioned vs fewer than 0.01 when not; repo-specific tools 2.5 vs fewer than 0.05. Overviews present in 100% of Sonnet-4.5-generated files, 99% GPT-5.2, 95% Qwen3-30B, 36% GPT-5.1 Mini; 8 of 12 developer files include an overview. Stronger-model-generated files: +2% on SWE-bench, -3% on CTXbench for weaker agents. Over 60,000 public repos contain a context file (citing agents.md). v1 reported developer files at +4% on average.
- **Direct quotes:** 
> "we find that providing context files does not generally improve task success rates, while increasing inference cost by over 20% on average." (v3 abstract). "we find that context files tend to reduce task success rates compared to providing no repository context, while also increasing inference cost by over 20%." (v1 abstract). "repository overviews, although popular and recommended by model providers, are not helpful." (v3 abstract). "We therefore suggest omitting LLM-generated context files for the time being, contrary to agent developers' recommendations" (v3 Section 1). "developer-committed files outperform LLM-generated ones by a significant margin of 7% on average." (v3 Section 1). "We conclude that context files are not effective at providing a repository overview." (Section 4.3). "unnecessary requirements from context files make tasks harder, and human-written context files should describe only minimal requirements." (v1 abstract). "context files don't improve coding agent performance, and should only contain specific additional instructions beyond what is already available in the codebase." (v3 Section 6).

### Relevance

- **Evidence of sprawl:** 
> Indirect. Shows /init-generated context files almost always include repository overviews that add tokens and steps without helping agents find files, and that GPT-5.1 Mini repeatedly searched for and re-read context files already in its context. Developer-written files are shorter and less AI-like than generated ones (Pangram detector). No markdown-to-code ratios and nothing on whether humans read the files.
- **Human review time:** Not measured; the paper evaluates agents only.
- **Effect on agent performance:** 
> Core finding: more context does not help task success and costs more. LLM-generated files slightly hurt (not significant); developer-written files slightly help (not significant); all increase steps, reasoning tokens and cost by roughly 20%. Agents follow the instructions, which drives extra testing and exploration. Length of the file showed no clear dependency with success or cost.
- **Interface modality:** 
> Not addressed (context files are fed to CLI agents as AGENTS.md or CLAUDE.md; no comparison of human interfaces).
- **Granularity mechanism:** 
> Recommends minimal, targeted content: only instructions not already discoverable from the README or codebase (non-standard conventions, specific tooling, non-functional requirements). Finds generic overviews and directory listings useless. Future work suggests 'concise, task-relevant guidance' generated automatically. No progressive-disclosure experiment.
- **Planning time:** 
> Not addressed directly. The paper's task descriptions were deliberately expanded into detailed six-section specifications by an LLM for benchmark fairness, but planning duration was not studied.
- **Doc lifecycle stance:** 
> Not directly addressed. Treats context files as persistent repository artifacts and recommends keeping only short human-written ones with non-obvious instructions; advises against auto-generated ones. Implicitly skeptical of large standing documentation for agents.
- **Mitigation offered:** 
> Omit LLM-generated context files; keep human-written ones minimal and limited to non-standard requirements; rigorously evaluate any context file before deployment; the CTXbench framework is offered for evaluating context file generators.

### Caveats

- **Counterpoints:** 
> Cuts against docs-as-source and against the idea that more written context improves agent output: extra documentation increased cost without significant gains, and generic overviews did nothing. Supports minimal, human-curated guidance rather than longer or generated documents. Partly favourable to human curation: developer-written files beat generated ones by about 7 points. Says nothing about humans reading documents, so it does not speak to a document-review interface.
- **Limitations stated:** 
> Stated: Python only, where tooling knowledge may already be in model parameters; only task resolution measured, not code efficiency or security; open question of how to generate better context files. Obvious: 138 instances across 12 niche repos, one sample per agent per instance, results mostly not statistically significant; task descriptions and tests for CTXbench were LLM-generated (25 of 138 tests manually edited); headline wording softened between v1 (context files 'tend to reduce' success, developer +4%) and v3 ('does not generally improve', developer +2.4%), so cite the version; preprint, not peer reviewed; context files are repository-level instructions, not feature specs, so transfer to SDD spec documents is by analogy.

### Other info

- **Name:** Gloaguen, Mündler, Müller, Raychev, Vechev, Evaluating AGENTS.md (arXiv 2602.11988, Feb 2026)

### Fields with unverified values (those values omitted above)

- sponsor_and_incentive

## GitHub Spec Kit: generated artifacts, spec-driven.md philosophy, and the lean preset

### Source

- **Citation:** 
> GitHub, spec-kit repository (github.com/github/spec-kit), main branch at commit 80556f5 (8 Dec 2026, package version 1.4.10.dev0). Files read: spec-driven.md, README.md, templates/commands/{specify,plan,tasks}.md, templates/*-template.md, presets/lean/{README.md,preset.yml,commands/*.md}, presets/catalog.json.
- **Source tier:** Vendor documentation (open-source project and methodology essay published by GitHub).
- **Access status:** Fully read (repository cloned; files read directly).
- **Sponsor and incentive:** 
> GitHub (Microsoft). Spec Kit is free and MIT-licensed, but promotes spec-driven workflows that run on AI coding agents, including GitHub Copilot.
- **Evidence type:** Vendor documentation and methodology essay (opinion). No measurements.

### Claims

- **Key claims:** 
> spec-driven.md claims SDD 'inverts' the code-spec power structure: specifications are the primary artifact and source of truth, and code is generated output that 'serves' them. It says SDD 'eliminates the gap by making specifications and their concrete implementation plans born from the specification executable', that maintaining software means evolving specifications, that debugging means fixing specifications and plans, and that code and plans are 'continuously regenerated output'. It claims requirement changes become 'systematic regenerations rather than manual rewrites' and that specifications 'stay in sync with code because they generate it' (Living Documentation). Generated artifacts for a full-workflow feature under specs/<NNN-feature>/: spec.md (/speckit.specify), checklists/requirements.md (spec quality checklist created by specify), plan.md, research.md (Phase 0), data-model.md, contracts/ and quickstart.md (Phase 1, from /speckit.plan), and tasks.md (/speckit.tasks); plus the project-wide .specify/memory/constitution.md. Optional commands (clarify, checklist, analyze, converge) add or edit further files. The bundled 'lean' preset ('just the prompt, just the artifact') replaces the five core commands (specify, plan, tasks, implement, constitution) with short self-contained prompts that each produce a single Markdown file (spec.md, plan.md, tasks.md, constitution.md) with 'no boilerplate sections to fill in' and no separate template files, so research.md, data-model.md, contracts/, quickstart.md and the requirements checklist are not produced. Lean specify asks the user for the feature directory instead of creating a numbered branch, and tells the agent to 'Make informed defaults for unspecified details' rather than emit [NEEDS CLARIFICATION] markers.
- **Figures:** 
> spec-driven.md chat-feature example: 'Traditional Approach' totals '~12 hours of documentation work' (PRD 2-3 h, design docs 2-3 h, project setup 30 min, technical specs 3-4 h, test plans 2 h); 'SDD with Commands' is three steps of 5 minutes each, 'In 15 minutes, you have' a spec, plan, contracts, data models and test scenarios. These are illustrative, not measured. Example generates 6 artifacts for one feature (plan.md, research.md, data-model.md, contracts/, quickstart.md, tasks.md) besides spec.md. Size of the full default prompt/template set at commit 80556f5: 2,959 lines across templates (spec-template 131, plan-template 113, tasks-template 252 lines; command prompts specify 349, plan 170, tasks 224, implement 222). Lean preset command prompts are roughly 15 to 40 lines each. Lean preset version 1.0.0, requires speckit_version >=0.6.0, bundled: true.
- **Direct quotes:** 
- "Specifications don't serve code—code serves specifications." (spec-driven.md, The Power Inversion)
- "SDD eliminates the gap by making specifications and their concrete implementation plans born from the specification executable." (spec-driven.md, The Power Inversion)
- "In this new world, maintaining software means evolving specifications." (spec-driven.md)
- "The lingua franca of development moves to a higher level, and code is the last-mile approach." (spec-driven.md)
- "specifications as the central source of truth, with implementation plans and code as the continuously regenerated output." (spec-driven.md)
- "Living Documentation: Specifications stay in sync with code because they generate it" (spec-driven.md, The Power of Structured Automation)
- "Each command produces a single focused Markdown file with no boilerplate sections to fill in." (presets/lean/README.md)
- "Minimal core workflow commands - just the prompt, just the artifact" (presets/lean/preset.yml description)

### Relevance

- **Evidence of sprawl:** 
> The default workflow produces roughly 8 Markdown files plus a contracts/ folder per feature before any code, and the repo frames this volume as a benefit ('No Forgotten Details', 'Comprehensive test scenarios'). The tasks.md prompt now tells the agent to cite data-model.md rather than restate constraints ('Use citations instead of duplicated constraint prose... Do not restate unchanged constraints'), which implicitly acknowledges duplication across artifacts. The lean preset is the project's own answer to 'ceremony': it cuts a feature to three files (spec, plan, tasks). The repo gives no data on whether the artifacts are read or maintained, and no markdown-to-code ratio.
- **Effect on agent performance:** 
> Claimed, not measured: templates act as 'sophisticated prompts that constrain the LLM's output in productive ways', e.g. [NEEDS CLARIFICATION] markers stop the model guessing and constitution gates stop over-engineering. No evaluation of whether more artifacts improve agent output.
- **Interface modality:** 
> Markdown files in the repository, created and edited through slash commands in an AI coding agent (chat plus IDE file view). Review happens by reading the files; tasks can be pushed to GitHub issues (taskstoissues). No dedicated document-review GUI in core.
- **Granularity mechanism:** 
> Phase gates: specify, (clarify), plan (Phase 0 research, Phase 1 design), tasks, (analyze), implement, each with a checklist-style quality gate and constitution check. tasks.md is organised by user story priority (P1, P2...) so each story is an independently testable increment. Presets and per-project overrides let teams change templates; the lean preset collapses each step to one file.
- **Planning time:** 
> spec-driven.md argues upfront specification pays off and is fast with AI (15 minutes in its example). It treats requirement changes as cheap regenerations. No evidence offered.
- **Doc lifecycle stance:** 
> Stated aspiration is spec-as-source: specs are the permanent source of truth and code is regenerated from them. In practice each feature gets its own numbered folder (and by default a branch), which reads as per-change specs (see Böckeler).
- **Mitigation offered:** 
> The lean preset ('just the prompt, just the artifact'): replaces specify, plan, tasks, implement and constitution with short prompts writing one file each and no template boilerplate; installed with 'specify preset add lean'. Also: presets and project-local overrides to adapt templates, a converge command to reconcile code with spec, and citation-over-duplication rules in tasks.md.

### Caveats

- **Counterpoints:** 
> The lean preset is the vendor conceding that the full templates carry 'ceremony' and boilerplate, which cuts against the idea that more structured documentation is better. Lean drops the separate research, data model, contracts and quickstart docs and lets the model 'make informed defaults' rather than forcing clarification, i.e. it trades documentation completeness for speed. The 'source of truth' claim is aspirational: nothing in the tooling regenerates code from specs automatically, and the per-feature folder layout does not maintain a living spec per feature.
- **Limitations stated:** 
> spec-driven.md is a methodology essay with illustrative time figures, not measurements. Vendor source. The lean preset README gives no evidence of effect. The repository moves fast (version 1.4.10.dev0 at time of reading); file lists and prompt sizes reflect commit 80556f5 only.

### Fields with unverified values (those values omitted above)

- human_review_time

## Birgitta Böckeler, Understanding Spec-Driven Development: Kiro, spec-kit, and Tessl (martinfowler.com, 2025)

### Source

- **Citation:** 
> Birgitta Böckeler, 'Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl', martinfowler.com, Exploring Gen AI series, 15 October 2025. https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html
- **Source tier:** Practitioner post (expert opinion on a curated, well-regarded site; not peer-reviewed).
- **Access status:** 
> Fully read (full HTML text fetched; the file-topology diagrams are images and were not read as text).
- **Sponsor and incentive:** 
> Author is a Distinguished Engineer at Thoughtworks, a consultancy that advises clients on AI-assisted delivery. No vendor tie to Kiro (AWS), spec-kit (GitHub) or Tessl.
- **Evidence type:** 
> Single-practitioner trial (hands-on tries of three tools on a small bug and a 3-5 point feature) plus opinion.

### Claims

- **Key claims:** 
> SDD is loosely defined; she proposes three levels: spec-first (spec written first and used for the task at hand), spec-anchored (spec kept after the task for evolution and maintenance of the feature), spec-as-source (spec is the main source file and the human never touches the code). All tools she found are spec-first; maintenance strategy is often vague. Spec-kit's own text aspires to spec-anchored, but because it creates a branch per spec she reads it as spec-first only, a living artifact for a change request rather than a feature. Tessl is the only one aiming at spec-anchored and exploring spec-as-source (1:1 spec-to-code-file mapping, '// GENERATED FROM SPEC - DO NOT EDIT', @generate/@test tags); even at file level she saw non-determinism when regenerating. On volume: spec-kit 'created a LOT of markdown files for me to review', repetitive with each other and with existing code, 'very verbose and tedious to review'; she would 'rather review code than all these markdown files', and an effective SDD tool needs 'a very good spec review experience'. One workflow does not fit all problem sizes: Kiro turned a small bug into 4 user stories and 16 acceptance criteria; spec-kit felt like overkill for a 3-5 point feature and she thinks plain AI-assisted coding would have been as fast and left her more in control. False sense of control: despite all the files and checklists the agent ignored instructions (regenerated existing classes from research notes, creating duplicates) or followed them too eagerly. She is skeptical of lots of upfront spec design, especially verbose, and favours small iterative steps. Separating functional from technical spec was confusing in practice. Spec-as-source recalls model-driven development (MDD), which never took off for business applications; spec-as-source and spec-anchoring might combine the downsides of both: inflexibility and non-determinism. Conclusion: spec-first is valuable, but elaborate tools may amplify review overload and hallucinations ('Verschlimmbesserung').
- **Direct quotes:** 
- "Spec-as-source: The spec is the main source file over time, and only the spec is edited by the human, the human never touches the code." (Definition)
- "It makes me think that spec-kit is still what I would call spec-first only, not spec-anchored over time." (Spec-kit section)
- "spec-kit created a LOT of markdown files for me to review. They were repetitive, both with each other, and with the code that already existed." (Reviewing markdown over reviewing code?)
- "To be honest, I'd rather review code than all these markdown files. An effective SDD tool would have to provide a very good spec review experience." (Reviewing markdown over reviewing code?)
- "the workflow was like using a sledgehammer to crack a nut." (One workflow to fit all sizes?, on Kiro and a small bug)
- "I'm very skeptical that lots of up-front spec design is a good idea, especially when it's overly verbose." (False sense of control?)
- "might end up with the downsides of both MDD and LLMs: Inflexibility and non-determinism." (Spec-anchored and spec-as-source: Are we learning from the past?)
- "ultimately amplifying existing challenges like review overload and hallucinations." (Conclusions)

### Relevance

- **Evidence of sprawl:** 
> Direct first-hand report: spec-kit produced many Markdown files per spec that were repetitive with each other and with existing code, some already contained code, and were tedious to review. Kiro's three files were easier but still far too verbose for a small bug (4 stories, 16 acceptance criteria). She did not measure a markdown-to-code ratio, and she did not maintain the docs over time.
- **Human review time:** 
> Not measured. Qualitative: in the time it took to run and review spec-kit's output she believes she could have implemented the 3-5 point feature with plain AI-assisted coding. She also notes realistic evaluation requires reviewing intermediate artifacts 'with more than just a cursory glance', which is time-consuming.
- **Effect on agent performance:** 
> More context did not guarantee compliance: 'just because the windows are larger, doesn't mean that AI will properly pick up on everything that's in there.' The agent ignored notes that research described existing classes and duplicated them, and over-applied a constitution article.
- **Interface modality:** 
> Kiro runs the three-step workflow inside its VS Code based IDE with UI elements to run tasks one by one and review changes per task, which she found more intuitive. Spec-kit works through slash commands and files in the workspace. She says an effective SDD tool 'would have to provide a very good spec review experience', implying the plain-file experience falls short.
- **Granularity mechanism:** 
> Describes phase gates (Kiro requirements > design > tasks; spec-kit constitution then specify, plan, tasks) and spec-kit's checklists as a 'definition of done' per step, though AI-interpreted with 'no 100% guarantee'. Tessl splits specs per code file. She argues tools must adapt to problem size and support small iterative work packages, which 'almost seem counter to the idea of SDD'.
- **Planning time:** 
> Skeptical that heavy upfront planning pays off; 'small, iterative steps' have historically kept teams in control. She does spend time crafting a spec first in her own work and calls spec-first 'definitely valuable in many situations'. Unclear what problem size SDD suits; large unclear features would need product skills and stakeholder work.
- **Doc lifecycle stance:** 
> Descriptive taxonomy rather than a stance. Classifies spec-kit and Kiro as spec-first (per-change docs), Tessl as aiming at spec-anchored and spec-as-source. Skeptical of spec-as-source and even spec-anchored, citing MDD's history.
- **Mitigation offered:** 
> No tool. Requirements she sets for an effective SDD tool: a very good spec review experience, support for an iterative approach with small work packages, and fit to different problem sizes. Advises learning from past code-from-spec attempts (MDD).

### Caveats

- **Counterpoints:** 
> Cuts against the thesis in several places: she prefers reviewing code over reviewing markdown; doubts long upfront planning; doubts spec-as-source (MDD parallel, non-determinism she observed in Tessl regeneration); found that more documentation did not make the agent follow it. Partially supports the thesis: her call for 'a very good spec review experience' supports a better document interface, and her point that one workflow cannot fit all sizes supports splitting or scaling docs.
- **Limitations stated:** 
> She states that evaluating SDD tools realistically is time-consuming and needs varied problem sizes, greenfield and brownfield; she has many open questions until she hears from people using them over time on real codebases. Obvious limits: one practitioner, a handful of trials, she did not finish the spec-kit implementation, tools observed as of October 2025 (spec-kit has changed since, e.g. a lean preset), Tessl was in beta.

### Fields with unverified values (those values omitted above)

- figures

## Sean Grove (OpenAI), The New Code (AI Engineer World's Fair, 2025)

### Source

- **Source tier:** Talk (conference keynote-style session, about 21 minutes).
- **Access status:** 
> Transcript (full timestamped transcript from the ai.engineer talk page API, labelled an edited transcript; not checked against the video audio).
- **Sponsor and incentive:** 
> Speaker works at OpenAI, which sells models and coding agents that benefit if specifications become the main programming interface; the talk closes with a recruiting call for OpenAI's agent robustness team.
- **Evidence type:** Opinion, illustrated with an OpenAI case (Model Spec and the GPT-4o sycophancy rollback).

### Claims

- **Key claims:** 
> Code is only part of an engineer's value; most is 'structured communication' (talking to users, distilling, planning, sharing, verifying), and that is the bottleneck as models improve. In vibe coding we keep the generated code and throw the prompts away, which is like shredding the source and version-controlling the binary. A written specification is the artifact that aligns humans; without one 'you just have a vague idea'. Code is 'a lossy projection from the specification': like decompiling a binary, it does not carry the intentions and values. A sufficiently robust specification, like source code compiled for several architectures, can produce TypeScript, Rust, servers, clients, documentation, tutorials, blog posts and podcasts. The new scarce skill is writing specifications that fully capture intent and values. OpenAI's Model Spec is an example: a living document that is 'just a collection of Markdown files', human-readable, versioned and changelogged, with clause IDs linked to files of challenging prompts that act as success criteria. During the GPT-4o sycophancy incident the spec served as a 'trust anchor' showing the behaviour was a bug. Specs can be made executable: Deliberative Alignment grades model outputs against the spec and reinforces weights, so the document is 'both training material and eval material'. Specs compose, are testable and could get tooling like type checkers (cross-department conflicts), unit tests and linters for ambiguous language. Advice: start the next AI feature with the specification and success criteria, make it executable, test the model against it. Future IDE as an 'integrated thought clarifier' that surfaces ambiguity.
- **Figures:** 
> 'Code is sort of 10 to 20 percent of the value that you bring. The other 80 to 90 percent is in structured communication.' (2:44; his estimate, no data). Model Spec clause example ID 'SY73' with a matching SY73.md of challenging prompts. Talk length about 21 minutes. No measurements.
- **Direct quotes:** 
- "We keep the generated code and we delete the prompt. And this feels like a little bit like you shred the source and then you very carefully version control the binary." (5:08)
- "Because code itself is actually a lossy projection from the specification." (6:22)
- "If you don't have a specification, you just have a vague idea." (6:22)
- "Code is sort of 10 to 20 percent of the value that you bring. The other 80 to 90 percent is in structured communication." (2:44)
- "the new scarce skill is writing specifications that fully capture the intent and values." (8:28)
- "surprise, surprise, it's actually just a collection of Markdown files." (9:31, on the Model Spec)
- "So the document actually becomes both training material and eval material." (13:43)
- "Whenever you're working on your next AI feature, start with the specification." (19:10)

### Relevance

- **Evidence of sprawl:** 
> None directly. The talk argues for capturing more intent in durable written specs, not about the volume of generated documentation. His Model Spec example is a single curated, human-written document set, not per-feature generated markdown. He does flag that ambiguous language confuses both humans and models and proposes linters for it.
- **Human review time:** Not addressed.
- **Effect on agent performance:** 
> Claims a prompted model with the spec in context 'is going to be somewhat aligned' but the spec 'does detract from the compute available to solve the problem'; training the spec into weights (Deliberative Alignment) avoids that. No figures. This is about model training, not coding agents reading per-feature docs.
- **Interface modality:** 
> Markdown in a Git repository (human-readable, versioned, changelogged, open to non-engineers such as legal and policy). Proposes a future IDE as an 'integrated thought clarifier' that pulls out ambiguity while you write the spec.
- **Granularity mechanism:** 
> Clause-level IDs, each linked to a separate file of challenging example prompts (unit tests for the spec). Specs 'compose' and 'can be shipped as modules'; a type-checker-like tool would catch conflicts between specs from different departments.
- **Planning time:** 
> Not quantified. Argues the upfront communication work (understanding, planning, specifying) is where 80 to 90 percent of value lies and that specs let you 'ship faster and safer'. Asserted, not demonstrated.
- **Doc lifecycle stance:** 
> Permanent source of truth (spec-as-source in spirit): the specification is the source and code is a regenerable, lossy output, like a compiled binary. The Model Spec is described as a living, versioned document with amendments.
- **Mitigation offered:** 
> Not a sprawl fix. Proposes executable specs (graded evals and training against the spec), spec tooling (consistency checker, unit tests via example prompts, ambiguity linters) and an 'integrated thought clarifier' IDE.

### Caveats

- **Counterpoints:** 
> Supports docs-as-source and investing in specification, but his example is one carefully authored, collectively maintained policy document, not a stack of AI-generated per-feature files; nothing in the talk shows generated specs are better than code for review. He concedes natural language struggles with nuance and that 'the world is messy' (cases fall through, requiring precedent). The sycophancy case shows a spec did not prevent a bad release, only helped diagnose it. His executable-spec mechanism is model training at OpenAI, not something an application team can run on its feature docs.
- **Limitations stated:** 
> He acknowledges ambiguity in natural-language specs and that policies miss parts of the distribution. Obvious limits: opinion talk, no data; the 10-20 percent figure is an unsourced estimate; speaker's employer benefits from spec-centric AI development; transcript is an edited version from the conference site, so wording may differ slightly from the audio.

### Fields with unverified values (those values omitted above)

- citation

## OpenSpec (Fission AI): change deltas and current specs

### Source

- **Citation:** 
> Fission AI, OpenSpec repository and docs (README, docs/concepts.md, docs/writing-specs.md, docs/reviewing-changes.md, docs/existing-projects.md), GitHub, v2.3.0, HEAD commit 7413e41 of 3 Dec 2026, https://github.com/Fission-AI/OpenSpec. Plus Thoughtworks Technology Radar blip 'OpenSpec' (Tools), Assess published 15 Apr 2026, moved to Trial Nov 2026 (last updated 4 Nov 2026), https://www.thoughtworks.com/en-us/radar/tools/openspec
- **Source tier:** 
> Vendor documentation (open-source project docs) plus consultancy opinion (Thoughtworks Technology Radar)
- **Access status:** 
> Fully read (repo cloned; docs read from source; Radar blip page text read in full for both the Nov 2026 and Apr 2026 entries)
- **Sponsor and incentive:** 
> OpenSpec is built by Fission AI, which promotes it against GitHub Spec Kit ('Thorough but heavyweight') and Kiro ('locked into their IDE'); the README advertises a beta 'Stores' feature for teams. Thoughtworks is a consultancy that sells delivery and AI-adoption services; it has no stated stake in OpenSpec.
- **Evidence type:** 
> Vendor documentation (OpenSpec) and opinion based on internal team reports (Thoughtworks Radar); no controlled data

### Claims

- **Key claims:** 
> Mechanism: openspec/specs/ is the 'source of truth' describing how the system currently behaves; each proposed change lives in its own folder openspec/changes/<name>/ with proposal.md, an optional design.md, tasks.md and delta specs under specs/. Delta specs describe 'what's changing rather than restating the entire spec' using three sections: '## ADDED Requirements' (new behaviour, appended to the main spec on archive), '## MODIFIED Requirements' (changed behaviour, 'Include the full new version', replaces the existing requirement on archive) and '## REMOVED Requirements' (deleted from the main spec, 'with a line on why'). The CLI and agent contract also parse a RENAMED section, which retitles a requirement in place. Removing a capability's last requirement deletes its spec file only if the change declares retire_capabilities: true; otherwise archive aborts. Archive (/opsx:archive) merges each delta into the main specs and moves the change folder to changes/archive/ with a date prefix (e.g. 2025-01-23-add-dark-mode), keeping proposal, design and tasks as an audit trail; an optional sync step merges deltas without archiving. Stated reasons for deltas: clarity (no mental diffing of a full spec), conflict avoidance between parallel changes, 'Review efficiency. Reviewers see the change, not the unchanged context', and brownfield fit. Brownfield adoption: 'You do not document your whole codebase to start. You write specs only for what you're about to change'; the specs directory 'starts nearly empty and accumulates'. Review: two review moments, after propose (before any code) and after build via /opsx:verify, which reports but does not block archiving; the docs frame the plan review as 'two minutes' and say a typo fix deserves 'a twenty-second skim'. Thoughtworks Radar: OpenSpec entered at Assess (15 Apr 2026), praised for focusing on 'spec deltas rather than defining a complete specification upfront', its propose -> apply -> archive workflow, and being tool agnostic. In Nov 2026 it moved to Trial after 'several of our teams have reported success', citing brownfield fit, 'more predictable agent output and fewer unintended changes compared to bare prompting', and the spec-anchored workflow as its differentiator over GitHub Spec Kit and Kiro. The same Radar volume has a related blip 'AI-driven documentation sprawl' in the Caution ring (Techniques).
- **Figures:** 
> Thoughtworks Radar ring history: Assess (published 15 Apr 2026), Trial (Nov 2026, last updated 4 Nov 2026; the page's PDF link is Volume 35). GitHub repo page at time of reading: about 76.7k stars, 5.3k forks; package version 2.3.0. README claims support for 30+ AI assistants. Docs examples: '300 lines of code' vs a one-paragraph plan; a hypothetical '80,000 lines' existing app and a '40-page spec' avoided by deltas; plan review framed as 'two minutes', a seven-item checklist. No measured review times or markdown volumes are published.
- **Direct quotes:** 
> 1) 'Delta specs describe **what's changing** rather than restating the entire spec.' (docs/concepts.md, Delta Specs) 2) 'Review efficiency. Reviewers see the change, not the unchanged context. Focus on what matters.' (docs/concepts.md, Why Deltas Instead of Full Specs) 3) 'You do not document your whole codebase to start. You write specs only for what you're about to change.' (docs/existing-projects.md, opening) 4) 'Archiving completes a change by merging its delta specs into the main specs and preserving the change for history.' (docs/concepts.md, Archive) 5) 'catching a wrong turn in a one-paragraph plan is nearly free. Catching the same wrong turn in 300 lines of code is not.' (docs/reviewing-changes.md) 6) Thoughtworks Radar Nov 2026: 'Changes are deltas against a persistent source-of-truth spec, so agents can rely on it as a current reference.' 7) Radar Nov 2026: 'The usual caution applies: spec files are Markdown that agents generate prolifically.' 8) Radar Nov 2026: 'OpenSpec's archiving of change deltas mitigates this, but maintaining the persistent spec still requires discipline.'

### Relevance

- **Evidence of sprawl:** 
> The Thoughtworks Trial blip explicitly names sprawl as the standing risk ('spec files are Markdown that agents generate prolifically') and credits archiving of change deltas as a partial mitigation; the same volume lists 'AI-driven documentation sprawl' as a Caution technique. OpenSpec itself does not publish markdown-to-code ratios or reading data. Its design limits what a reviewer must read per change (proposal, deltas, tasks) while the permanent spec grows only through merged deltas; archived change folders still accumulate in changes/archive/.
- **Human review time:** 
> No measurement. The docs assert plan review takes about 'two minutes' with a seven-item checklist, and that trivial changes merit 'a twenty-second skim'; these are vendor framing, not data.
- **Effect on agent performance:** 
> Thoughtworks teams report 'more predictable agent output and fewer unintended changes compared to bare prompting' (self-reported, no numbers). The Radar says the persistent spec lets agents 'rely on it as a current reference'. The Apr 2026 blip also advises re-evaluating the need for SDD tooling as native agent capabilities improve.
- **Interface modality:** 
> Plain Markdown files in the repo, opened in the IDE or editor and driven by slash commands in the user's AI chat (/opsx:propose, /opsx:apply, /opsx:verify, /opsx:archive). Pushback is done either by editing the file directly or by telling the AI in chat. No dedicated GUI, inline-comment or diff viewer; the delta file itself plays the role of a diff.
- **Granularity mechanism:** 
> Requirement-level deltas (ADDED / MODIFIED / REMOVED, plus RENAMED in the parser) against a persistent current spec, one folder per change; a recommended read order (proposal, then deltas, then tasks) that lets the reviewer 'quit earliest if something's wrong'; design.md only for bigger changes; a seven-item review checklist; and explicit right-sizing of review effort by risk (auth, payments, unrecoverable data get the full pass).
- **Planning time:** 
> Advocates short planning: plan review framed as about two minutes, 'There are no phases and nothing is locked', iterate by editing or re-prompting. Argues upfront review pays because fixing a plan is cheaper than fixing 300 lines of code. Thoughtworks frames OpenSpec as lighter than heavier SDD workflows and suggests teams keep re-checking whether SDD tooling is needed at all.
- **Doc lifecycle stance:** 
> Living spec, spec-anchored: openspec/specs/ is the permanent source of truth for current behaviour; change proposals, designs and tasks are temporary working documents that are archived (kept for history, not deleted) once their deltas merge.
- **Mitigation offered:** 
> Ships delta specs so reviewers read only the change; archive that folds deltas into a single current spec and moves change artefacts out of the active area; incremental, change-by-change spec growth for brownfield code instead of a full upfront spec; /opsx:verify for post-build completeness and correctness checks; a short review checklist and risk-based review depth.

### Caveats

- **Counterpoints:** 
> Supports split docs and docs-as-source, but cuts against the 'longer planning' part of the thesis: OpenSpec sells minimal planning ceremony and a two-minute review. Interaction is chat plus raw Markdown files, not a dedicated document interface. Thoughtworks warns that agents still generate Markdown prolifically and that keeping the persistent spec accurate 'still requires discipline'; the archive accumulates every past proposal, design and task list. The Apr 2026 blip notes that native agent capabilities may make SDD tooling unnecessary.
- **Limitations stated:** 
> Vendor documentation with no user studies or metrics; review-time figures are illustrative claims. Thoughtworks' evidence is unquantified reports from its own teams. /opsx:verify does not block archiving. Spec retirement is refused when a spec holds content outside requirements. The project changes quickly (v2.3.0, Dec 2026), so details may shift.

## AWS Kiro: specs, Quick Spec and review gates (2026)

### Source

- **Citation:** 
> Kiro (Amazon Web Services), 'Quick Spec' docs page, kiro.dev, page updated 4 Aug 2026, https://kiro.dev/docs/specs/quick-spec/ ; 'Specs' and 'Feature Specs' docs pages, https://kiro.dev/docs/specs/ and https://kiro.dev/docs/specs/feature-specs/ ; Ankit Sharma (Kiro Product), 'Specs just got faster (and smarter)', Kiro blog, 12 May 2026, https://kiro.dev/blog/faster-smarter-specs/ . Context: Birgitta Böckeler, 'Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl', martinfowler.com, 15 Oct 2025, https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html
- **Source tier:** 
> Vendor documentation and vendor blog post; one practitioner post (Böckeler, Thoughtworks) for context
- **Access status:** 
> Fully read (docs pages and blog post text read from page HTML; relevant Kiro sections of the Böckeler article read)
- **Sponsor and incentive:** 
> Kiro is an AWS product sold on paid plans with credit-based billing; the vendor has an incentive to present Quick Spec as faster 'without losing much' quality. Böckeler works for Thoughtworks, a consultancy with no stake in Kiro.
- **Evidence type:** Vendor documentation; vendor anecdote; single-practitioner trial (Böckeler)

### Claims

- **Key claims:** 
> What Kiro generates: every spec produces three files in .kiro/specs/: requirements.md (user stories and acceptance criteria in EARS notation, 'WHEN [condition/event] THE SYSTEM SHALL [expected behavior]'; bugfix.md for Bugfix Specs), design.md (architecture, sequence diagrams, error handling, testing strategy) and tasks.md (discrete, trackable tasks that can be run individually, all at once, or in parallel waves). Standard Feature Specs run Requirements -> Design -> Tasks (or Design-First), with the user approving each phase before the next. What Quick Spec removes: it 'auto-generates requirements, design, and tasks in a single pass' with 'no approval gates between phases'; the user answers clarifying questions up front (scope, constraints, edge cases) and lands on the task list. It does not remove the artifacts: Quick Spec 'produces the same artifacts as a standard Spec session' and they can be reviewed and edited after the fact; changing a task regenerates only tasks, changing design rebuilds design and tasks, changing scope reruns the pipeline. Vendor statements on the speed/review trade-off: Quick Spec is best for 'Well-understood features where you trust Kiro's output' and 'Rapid prototyping where speed matters more than review'; use standard Feature Specs for unfamiliar territory, when requirements need iteration, 'or when the review gates genuinely add value for your team'; for 'compliance-sensitive domains, high-stakes systems, unfamiliar territory' a standard spec 'with explicit review gates is usually the better fit', while for familiar features 'Quick Spec is faster without losing much'. The May 2026 blog (where the feature is called 'quick plan mode') says the team had assumed the spec flow 'might slow you down a little at the start' and began 'questioning the assumption that structure and quality imply slowness', that step-by-step approval 'can feel like more process than the problem requires', and claims quick plan is 'a faster path to the same outcome, not a shortcut that skips structure'. The same release added an automated 'Analyze Requirements' check (LLM plus automated reasoning) to find ambiguity and contradictions 'that a read-through misses', partly substituting tool checks for human reading.
- **Figures:** 
> Blog anecdote: parallel task execution cut 'full spec implementation times' for large specs 'from over an hour ... to about a quarter of that time' (no sample size). Quick plan questions target 'four dimensions' (scope and constraints, ambiguity, implementation forks, directional decisions). Böckeler (Oct 2025): Kiro turned a small bug into '4 "user stories" with a total of 16 acceptance criteria'. No vendor figures on review time saved or quality lost by skipping gates.
- **Direct quotes:** 
> 1) 'Quick Spec is a session mode that auto-generates requirements, design, and tasks in a single pass.' (Quick Spec docs, intro) 2) 'Rapid prototyping where speed matters more than review' (Quick Spec docs, When to use) 3) 'or when the review gates genuinely add value for your team.' (Quick Spec docs, When to use) 4) 'For features you've built variants of many times, Quick Spec is faster without losing much.' (Quick Spec docs, FAQ) 5) 'we started questioning the assumption that structure and quality imply slowness.' (Kiro blog, 12 May 2026, intro) 6) 'Quick plan is a faster path to the same outcome, not a shortcut that skips structure.' (Kiro blog, quick plan section) 7) Böckeler: 'the workflow was like using a sledgehammer to crack a nut.' (martinfowler.com, Oct 2025) 8) Böckeler: 'Kiro also was way too verbose for the small bug I was asking it to fix.'

### Relevance

- **Evidence of sprawl:** 
> Quick Spec still writes all three documents for every feature, so it reduces human checkpoints, not document volume. Böckeler's trial is the clearest sprawl evidence: a small bug fix produced 4 user stories and 16 acceptance criteria, though she found Kiro's three-file output easier to review than spec-kit's many repetitive files. Kiro has since added Bugfix Specs (bugfix.md) for bug work. No vendor data on whether generated specs are read or maintained.
- **Human review time:** 
> Not measured. Vendor implies the per-phase approval flow costs enough time to feel like 'more process than the problem requires' and replaces it with up-front clarifying questions plus optional after-the-fact review.
- **Effect on agent performance:** 
> Vendor asserts the agent uses the spec artifacts 'as its source of truth during implementation' and that small up-front clarifications 'can save significant implementation time (and tokens!)'. No measured comparison of Quick Spec vs gated specs on output quality.
- **Interface modality:** 
> IDE (also CLI, Web, Mobile) with a chat-driven spec session and the three Markdown files open as editor documents; tasks.md has a task execution UI with live status and a 'Sync Files' action; Mobile shows the three files in a spec view. Review is by reading or editing the files or asking in spec chat; no inline-comment or diff review of spec changes is described.
- **Granularity mechanism:** 
> Phase gates (requirements, design, tasks) in standard Feature Specs, which Quick Spec collapses into one pass; front-loaded clarifying questions replace per-phase approval; partial regeneration so only downstream artifacts are rebuilt after an edit; automated 'Analyze Requirements' to point attention at ambiguities and contradictions; separate spec types (Feature vs Bugfix) to right-size output.
- **Planning time:** 
> Vendor position is that planning time should scale with familiarity and risk: gated, iterative planning for unfamiliar, compliance-sensitive or high-stakes work; a single fast pass for well-understood features. The blog says the original design accepted a slower start for 'a higher quality implementation at the end' and that clarifying up front saves implementation time.
- **Doc lifecycle stance:** 
> Living spec: Feature Specs are 'designed for continuous refinement' and kept in .kiro/specs/ in the repo, synced to tasks as requirements change; no archive or deletion step is described.
- **Mitigation offered:** 
> Quick Spec (no approval gates, same artifacts); targeted regeneration of only affected artifacts; Analyze Requirements (neurosymbolic ambiguity and consistency checking); parallel task execution; Bugfix Specs for smaller fixes; Requirements-First vs Design-First workflows.

### Caveats

- **Counterpoints:** 
> Cuts against the thesis in several ways: the vendor treats human review gates as optional overhead for familiar work and ships a mode that removes them, and it moves checking from human reading to automated analysis. It keeps full document volume rather than splitting into deltas. Supports the thesis in that the vendor still recommends explicit review gates for high-stakes and unfamiliar work and keeps specs as a persistent source of truth in an IDE document view.
- **Limitations stated:** 
> All claims are vendor statements with no study of quality loss from skipping gates; the speed figure is explicitly 'Anecdotally'. Naming is inconsistent across sources ('quick plan mode' in the May 2026 blog, 'Quick Spec' in the Aug 2026 docs). Böckeler's critique predates Quick Spec and Bugfix Specs and is a single small trial.

## Ink & Switch Patchwork lab notebook and Geoffrey Litt on AI edits as reviewable changes in documents (2024 to 2025)

### Source

- **Citation:** 
> Ink & Switch, Patchwork lab notebook (2024 version-control book): '04 · Diff visualizations' (23 Feb 2024), '05 · Edit groups' (29 Feb 2024), '07 · AI bots in version control' (19 Mar 2024), '09 · Version history as chat' (28 Mar 2024), https://www.inkandswitch.com/patchwork/notebook/2024-version-control/ ; Geoffrey Litt, 'Towards universal version control with Patchwork', newsletter (Buttondown), 5 May 2024, https://buttondown.com/geoffreylitt/archive/towards-universal-version-control-with-patchwork ; Geoffrey Litt, 'I changed jobs! and other updates', 23 Nov 2025, https://buttondown.com/geoffreylitt/archive/i-changed-jobs-and-other-updates ; Ink & Switch, 'Universal Version Control' research-area page, https://www.inkandswitch.com/universal-version-control/
- **Source tier:** Practitioner post (independent research lab notebook and researcher's newsletter; not peer reviewed)
- **Access status:** 
> Fully read (all four notebook entries, both Litt newsletters and the research-area page read in full from page HTML)
- **Sponsor and incentive:** 
> Ink & Switch is an independent research lab that says it is 'not shipping a commercial application'; no product to sell. Litt left Ink & Switch in Sept 2025 and now works as a design engineer at Notion, which sells AI document tooling; his Nov 2025 post promotes Notion as 'a substrate for co-creation with AI'.
- **Evidence type:** 
> Single-practitioner trial (small research team dogfooding prototypes, plus interviews with journalists and writers mentioned but not reported); opinion

### Claims

- **Key claims:** 
> 1) AI edits should be staged like a human collaborator's suggestions: in the Patchwork demo a style-guide bot 'makes changes as another collaborator', puts them on a branch which you can 'partially or completely merge', with changes 'highlighted in a diff to help you review', and the history timeline then shows which edits came from the bot (entry 07). 2) Bots that leave comments with edit rationale helped the team decide whether to accept an edit (entry 07). 3) Litt generalises: 'AI tools need a way to stage tentative changes for others to review', and most human-AI interfaces on a shared artifact, from Copilot autocomplete to Generative Fill, can be seen as version control interfaces for 'managing speculative worlds of edits' (May 2024 newsletter). 4) But Litt says the branch-and-review workflow 'is too heavy in many other cases' and that always-on, fast AI may need interfaces like ghost text that go beyond designs for human collaborators. 5) Prose diffs are 'often very noisy', and a high-level summary view is needed; team favourites were hover-to-show-deleted and a minibar (entry 04). 6) AI-generated summaries of each edit were 'a remarkably useful way to understand writing edits at a high level—more successful than any of our other diff visualizations so far' (entry 09). 7) 'Formality on demand': Google Docs suggestion mode and the earlier Upwelling draft layers were judged too formal; edit groups let reviewers add rationale retroactively and revert, without approve/reject of each edit (entry 05). 8) Chat appears as an annotation layer on the version history, not as the main editing surface ('version history as chat'), described as 'like a Git commit message but with less ceremony'. 9) Letting AI do the 'boring meta-work' (branch names, edit descriptions) 'has been more useful than I expected' (Litt). 10) 2025: Litt argues for starting with documents and upgrading them into tools, and calls Notion a place where 'Humans and AIs need a place to work together' (Nov 2025); this is a general stance, not a new study of reviewable AI edits.
- **Figures:** 
> No quantitative results. Dates: notebook entries 23 Feb to 28 Mar 2024; Litt newsletter 5 May 2024; Litt joined Notion Sept 2025 (announced 23 Nov 2025). Team used the timeline view 'for several weeks' and wrote its own posts in Patchwork. Entry 04 notes character counts are the wrong diff metric for prose; word or sentence counts work better.
- **Direct quotes:** 
> 1) 'It puts changes on a branch, which you can choose to partially or completely merge—just like you would suggestions from a human coauthor.' (Notebook 07, 19 Mar 2024) 2) 'Just like human collaborators, AI tools need a way to stage tentative changes for others to review.' (Litt newsletter, 5 May 2024, 'AI + version control') 3) 'But this workflow is too heavy in many other cases, so there's a lot of room to explore other interaction modes.' (Litt, 5 May 2024) 4) 'the brief AI summaries are a remarkably useful way to understand writing edits at a high level—more successful than any of our other diff visualizations so far.' (Notebook 09, 28 Mar 2024) 5) 'They're often very noisy, making it hard to review (e.g. suggested edits in Google Docs).' (Notebook 04, 23 Feb 2024) 6) 'choose the level of structure you want, and avoid needless ceremony.' (Notebook 05, 29 Feb 2024) 7) 'We think concepts from version control can help people work productively with AI' (Notebook 07)

### Relevance

- **Evidence of sprawl:** 
> Not directly about generated documentation volume. Relevant indirectly: the team found raw prose diffs noisy and preferred short AI summaries of edits, which suggests large AI change sets need compression before humans will review them.
- **Human review time:** Not measured.
- **Effect on agent performance:** Not addressed; the work concerns human review of AI edits, not model context.
- **Interface modality:** 
> Document editor with version control: branches, diff highlighting in the full document (hover to show deletions, gutter call-outs), summary diffs (minibar, per-section stats), edit groups with retroactive rationale, and a history timeline mixing AI edit summaries with chat-style notes and slash commands. AI edits arrive as a branch to review and merge, not as chat output. Chat is used only as a lightweight annotation and command layer over history. Litt also notes ghost-text style inline suggestions as a lighter alternative.
- **Granularity mechanism:** 
> Branches as units of AI work that can be partially merged; edit groups that cluster related edits (even non-contiguous ones such as a search-and-replace) into revertable units; AI-written per-edit summaries; summary diff views (minibar, section stats) for a high-level glance before details; 'formality on demand' so structure is added only when needed.
- **Planning time:** Not addressed.
- **Doc lifecycle stance:** 
> Not addressed for specs; the document is the persistent artifact and its full history (including bot edits and rationale) is kept and made legible.
- **Mitigation offered:** 
> Prototyped (not shipped commercially): AI bots as collaborators that propose branches with diffs and rationale comments; edit groups; noise-reducing diff visualisations; AI summaries of edits in a history timeline; bots defined as versioned prompt documents.

### Caveats

- **Counterpoints:** 
> Supports a document interface with staged, diffable AI edits over chat, but Litt himself says the branch-review workflow 'is too heavy in many other cases' and that fast AI may suit lighter modes like ghost text. The edit-groups entry rejects mandatory approve/reject of each edit and doubts that atomic groups are commonly needed for prose. The best-performing aid was an AI summary rather than a fine-grained diff, which cuts against detailed line-by-line review. Work is about prose collaboration, not software specs.
- **Limitations stated:** 
> Early prototypes and lab-notebook notes; tested mainly by the small research team on its own writing; no user study or metrics; interviews mentioned but not reported. The team says it is 'still figuring out' useful groupings and needs more work on how history comments relate to in-document comments. No 2025 Ink & Switch or Litt publication found that extends the AI-edit review findings; the 2025 material is a job-change post with a general pro-document stance, written after Litt joined Notion.

## Workslop: Stanford Social Media Lab and BetterUp Labs (Harvard Business Review, Sept 2025)

### Source

- **Citation:** 
> Kate Niederhoffer, Gabriella Rosen Kellerman, Angela Lee, Alex Liebscher, Kristina Rapuano and Jeffrey T. Hancock, 'AI-Generated "Workslop" Is Destroying Productivity', Harvard Business Review, 22 September 2025 (updated 25 September 2025), https://hbr.org/2025/09/ai-generated-workslop-is-destroying-productivity. Companion BetterUp pages: https://www.betterup.com/workslop and Marielle Leon, 'The hidden costs of workslop', BetterUp blog, 29 September 2025, https://www.betterup.com/blog/hidden-costs-workslop.
- **Source tier:** 
> Practitioner/business press article (HBR, not peer-reviewed) reporting a vendor-run survey, plus vendor marketing pages
- **Access status:** 
> HBR article paywalled: only the opening and author bios were readable. BetterUp landing page and BetterUp blog post fully read. Figures not on BetterUp pages (15.4%, 1h56m) come from search snippets and secondary press (Fast Company, eWeek, The Decoder).
- **Sponsor and incentive:** 
> BetterUp Labs ran the survey with the Stanford Social Media Lab (Jeff Hancock). Four of six authors work for BetterUp (chief scientist Niederhoffer, plus Liebscher and Rapuano) or were linked to it; Kellerman is at BCG. BetterUp sells coaching and its 'Human Transformation Platform', and the blog post pitches that platform as the way to turn AI investment into performance. A problem framed as human collaboration and mindset suits BetterUp's product.
- **Evidence type:** Survey (online, self-report, cross-sectional)

### Claims

- **Key claims:** 
> Workslop is defined as 'AI generated work content that masquerades as good work, but lacks the substance to meaningfully advance a given task.' Its cost falls on the receiver, who must decode, check or redo the work, so the effort is shifted rather than saved. About 40% of US desk workers say they received workslop in the past month; respondents estimate 15.4% of the work they receive qualifies. Each instance takes roughly two hours to deal with, which the authors convert to $186 per employee per month and over $9 million a year for a 10,000-person firm. Receiving workslop damages how recipients see the sender (less creative, capable, reliable, trustworthy). It flows mostly between peers but also up to managers. Proposed remedies: clear AI guidelines, a 'pilot' (agentic, optimistic) mindset rather than a 'passenger' one, and recommitting to collaboration and shared context.
- **Direct quotes:** 
> Definition (BetterUp infographic and HBR via secondary press): 'AI generated work content that masquerades as good work, but lacks the substance to meaningfully advance a given task.' BetterUp landing page: 'AI-generated content that looks good, but lacks substance.' BetterUp blog: 'Employees reported spending an average of 1 hour and 51 minutes dealing with each instance of workslop.' BetterUp blog: 'that wasted effort equates to an "invisible tax" of $186 per month per employee.' HBR opening: 'So much activity, so much enthusiasm, so little return.'

### Relevance

- **Evidence of sprawl:** 
> Indirect but strong analogy: polished-looking generated documents that do not advance the task, and that push the work of reading, verifying and fixing onto the recipient. It says nothing specific about specs or generated markdown in code repositories and gives no generated-text-to-code ratios. Its examples include emails, documents, slide decks and code.
- **Effect on agent performance:** Not addressed. The study is about human recipients only.
- **Interface modality:** 
> Not addressed. Formats named are emails, documents, slide decks and code; no comparison of interfaces.
- **Granularity mechanism:** Not addressed. No mechanism for splitting documents.
- **Planning time:** 
> Not addressed directly. The framing implies that effort saved by the sender becomes effort spent by the receiver, so cheap generation is not the same as productivity.
- **Doc lifecycle stance:** Not addressed.
- **Mitigation offered:** 
> Leadership-level and cultural fixes: set clear guidelines and norms for AI use, model purposeful use; encourage a 'pilot' mindset (high agency, high optimism) over a 'passenger' one; recommit to collaboration through effective prompting, feedback and shared context. BetterUp also pitches its own platform. No tooling or document-format fix.

### Caveats

- **Counterpoints:** 
> The fix it proposes is human (norms, mindset, collaboration), not a document interface, split docs or longer planning. It treats the problem as low-substance output passed to others, which more and longer generated documents could make worse rather than better. Nothing in it supports specs as a permanent source of truth.
- **Limitations stated:** 
> Self-report on all key figures, including the 15.4% share, which is respondents' guess, and the time per instance. Cost figures are modelled from self-reported salaries. Run and published by a vendor with a commercial interest (BetterUp); not peer-reviewed. BetterUp's own materials disagree on sample (1,150 vs 1,004) and time (1h51m, 1h56m, '2 hours'). No sampling method, question wording or margin of error published on the pages read. US desk workers only. HBR article body was paywalled and not read directly.

### Fields with unverified values (those values omitted above)

- figures
- human_review_time

## Jakob Nielsen, How Little Do Users Read? (NN/g, 2008)

### Source

- **Citation:** 
> Jakob Nielsen, 'How Little Do Users Read?', Nielsen Norman Group (Alertbox), 5 May 2008, https://www.nngroup.com/articles/how-little-do-users-read/. Data from Weinreich, Obendorf, Herder and Mayer, 'Not Quite the Average: An Empirical Study of Web Use', ACM Transactions on the Web, 2008.
- **Source tier:** Consultancy opinion and analysis (NN/g) of a peer-reviewed dataset
- **Access status:** Fully read
- **Sponsor and incentive:** 
> NN/g sells usability consulting and training; 'write less' advice is part of its long-standing web-writing guidance. The underlying dataset is academic.
- **Evidence type:** 
> Observational study (instrumented browsers in naturalistic use), with Nielsen's own reanalysis and assumed reading speed

### Claims

- **Key claims:** 
> On an average web page, users have time to read at most 28% of the words in an average visit, and about 20% is more likely. Time on page grows only slowly with word count: roughly 25 seconds plus 4.4 seconds per extra 100 words, so each added 100 words buys about 18 words of reading. Adding text therefore mostly adds text that will not be read. Advice: keep word counts on a strict diet.
- **Figures:** 
> Data: 25 users, browsers instrumented during normal use, collected 2005; 59,573 page views supplied, 45,237 analysed after excluding 10,163 visits under 4 seconds, 2,615 over 10 minutes and 1,558 pages under 20 words. Formula fits pages of 30 to 1,250 words; longer pages were erratic. Time on page about 25 s + 4.4 s per 100 words. Assumed reading speed 250 words per minute (literate users), so 4.4 s = 18 words, i.e. about 18% of added text read. Users can read half the text only on pages of 111 words or less. Average page view had 593 words, giving a 28% ceiling if the whole visit were spent reading; 20% is Nielsen's realistic estimate. He also mentions separate research in which people read about 10% of terms-and-conditions text.
- **Direct quotes:** 
> Summary: 'On the average Web page, users have time to read at most 28% of the words during an average visit; 20% is more likely.' Real-life reading section: 'when you add verbiage to a page, you can assume that customers will read 18% of it.' Percentage section: 'the total time spent on a page is definitely the upper limit of possible reading time.' Length: 'For longer pages, reading became quite erratic.' Closing advice: 'you'd be wise to put your word count on a strict diet.'

### Relevance

- **Evidence of sprawl:** 
> Provides a baseline that readers spend little time per page and that extra words return little reading: about 18% of added text gets read. It does not measure generated documentation, specs or repositories, and its pages are web pages up to 1,250 words, far shorter than a typical multi-thousand-word spec.
- **Human review time:** 
> Time on page about 25 s plus 4.4 s per 100 words for 30 to 1,250 word web pages, from 2005 browsing logs. Not review time for specs.
- **Effect on agent performance:** Not addressed (2008, human readers only).
- **Interface modality:** Web pages in a browser. No comparison of interfaces.
- **Granularity mechanism:** 
> Implicit only: shorter pages get proportionally more of their text read (half the text at 111 words or less). Elsewhere NN/g recommends scannable layout, but this article's mechanism is simply cutting words.
- **Planning time:** Not addressed.
- **Doc lifecycle stance:** Not addressed.
- **Mitigation offered:** Write less: put the word count on a strict diet, since added words are mostly unread.

### Caveats

- **Counterpoints:** 
> Applies to casual web browsing, not to committed readers doing a task. Nielsen notes he deliberately targets 'a small, elite readership with a firm commitment to usability', implying motivated readers behave differently; a developer reviewing a spec they must approve is closer to that case. The finding argues for less text overall, not for a better document interface or splitting long documents.
- **Limitations stated:** 
> Small sample (25 users), above-average intelligence, several university employees; data from 2005. Not an eyetracking study, so reading time is inferred from time on page, which is an upper bound and includes time on layout, navigation and images. Assumed reading speed of 250 wpm. Formula is an average and fits only 30 to 1,250 word pages. Nielsen's article is consultancy commentary, not the peer-reviewed paper itself.

## Kent Beck on spec-driven development and learning during implementation (2025 to 2026)

### Source

- **Citation:** 
> Kent Beck, LinkedIn post, early January 2026, https://www.linkedin.com/feed/update/urn:li:activity:7413956151144542208/ ; quoted in full in Martin Fowler, 'Fragments: January 8', martinfowler.com, 8 January 2026, https://martinfowler.com/fragments/2026-01-08.html
- **Source tier:** Practitioner post (social media), quoted by another practitioner
- **Access status:** 
> LinkedIn post opened (public view; text consistent with Fowler's quote, exact date not shown). Fowler's fragment fully read and the quote taken from its raw HTML.
- **Sponsor and incentive:** 
> None evident. Beck writes and teaches on TDD and XP (paid Substack 'Tidy First?'); an iterative, feedback-first stance fits his established brand.
- **Evidence type:** Opinion

### Claims

- **Key claims:** 
> Beck says the descriptions of spec-driven development he has seen emphasise writing the whole specification before implementation, which assumes nothing learned during implementation would change the spec. He calls that assumption bizarre and says the hope that getting the specification 'right' makes the rest easy is an old, often-repeated story. Fowler agrees, says the learning loop of experimentation is essential to building any worthwhile specification, and suggests the key to using AI in software development is accelerating feedback loops.
- **Figures:** None.
- **Direct quotes:** 
> Beck (via Fowler, 2026-01-08): 'The descriptions of Spec-Driven development that I have seen emphasize writing the whole specification before implementation.' Beck: 'This encodes the (to me bizarre) assumption that you aren't going to learn anything during implementation that would change the specification.' Beck: 'if only we could get the specification "right", the rest of this would be easy.' Fowler: 'the learning loop of experimentation is essential to the model building that's at the heart of any kind of worthwhile specification.'

### Relevance

- **Evidence of sprawl:** None directly. It is a critique of up-front, complete specification rather than of volume.
- **Human review time:** Not addressed.
- **Effect on agent performance:** Not addressed.
- **Interface modality:** Not addressed.
- **Granularity mechanism:** 
> Implied preference for small increments with feedback rather than a whole spec written first; no concrete mechanism given in the post.
- **Planning time:** 
> Argues against long upfront planning: writing the whole spec before implementation assumes nothing will be learned while building. Fowler adds that experimentation is essential to a worthwhile spec and that AI's value lies in faster feedback loops.
- **Mitigation offered:** 
> None concrete in the post. Fowler points to feedback, one of XP's four core values, and to using AI to accelerate feedback loops.

### Caveats

- **Counterpoints:** 
> Directly cuts against 'longer planning' as the fix: more upfront specification does not help if implementation will change it. Also weakens 'docs as source' when the spec is written once up front and not revised.
- **Limitations stated:** 
> Opinion in a short social-media post, no data. Beck criticises SDD 'descriptions I have seen', not a named tool such as Spec Kit, and does not say what should replace it. Exact posting date on LinkedIn not confirmed (Fowler's fragment dates it to on or before 8 January 2026).

### Fields with unverified values (those values omitted above)

- doc_lifecycle_stance

## Amazon six-page narrative memos and silent reading at the start of meetings

### Source

- **Citation:** 
> Jeff Bezos, '2017 Letter to Shareholders' (published April 2018), section 'Six-Page Narratives', Amazon (aboutamazon.com), https://www.aboutamazon.com/news/company-news/2017-letter-to-shareholders
- **Source tier:** Practitioner post (CEO shareholder letter; company's own description of its practice)
- **Access status:** Fully read (relevant 'Six-Page Narratives' and 'Skill' sections read verbatim from the page HTML)
- **Sponsor and incentive:** 
> Written by Amazon's founder and then-CEO to shareholders; incentive to present Amazon's culture and 'high standards' favourably. No product sold that relates to the finding.
- **Evidence type:** Opinion (executive's description of internal practice, with anecdotal observation; no data)

### Claims

- **Key claims:** 
> 1) Amazon does not use slide presentations; it writes 'narratively structured six-page memos' instead. 2) One memo is read silently at the beginning of each meeting, 'in a kind of study hall'. 3) Memo quality varies widely; the best set up the meeting for high-quality discussion. 4) The standard for a great memo is hard to write down as requirements, but readers recognise it consistently ('They know it when they see it'). 5) When a memo is weak, the usual cause is not inability to recognise the standard but a wrong expectation on scope: writers think a high-standards six-page memo can be written in one or two days or a few hours, 'when really it might take a week or more'. 6) Great memos are written and re-written, shared with colleagues asked to improve them, set aside for a couple of days, then edited again with a fresh mind. 7) Results improve by 'teaching scope': a great memo probably should take a week or more. 8) Writing the memo is teamwork: someone on the team needs the writing skill, not necessarily every individual.
- **Figures:** 
> Six pages: the memo length. 'One or two days or even a few hours': the mistaken expectation of writing time. 'A week or more': Bezos's estimate of the realistic time for a great memo. 'A couple of days': how long great memos are set aside before re-editing. No measured data; all figures are the author's stated norms.
- **Direct quotes:** 
> 'We don't do PowerPoint (or any other slide-oriented) presentations at Amazon. Instead, we write narratively structured six-page memos.' (Six-Page Narratives). 'We silently read one at the beginning of each meeting in a kind of "study hall."' (Six-Page Narratives). 'they mistakenly believe a high-standards, six-page memo can be written in one or two days or even a few hours, when really it might take a week or more!' (Six-Page Narratives). 'The great memos are written and re-written, shared with colleagues who are asked to improve the work, set aside for a couple of days, and then edited again with a fresh mind.' (Six-Page Narratives). 'a great memo probably should take a week or more.' (Six-Page Narratives).

### Relevance

- **Evidence of sprawl:** 
> Indirect. The practice is a deliberate guard against unread documents: a hard length cap (six pages), a single document per meeting, and meeting time reserved for everyone to read it silently, so reading is guaranteed rather than assumed. Says nothing about generated documentation or doc-to-code ratios.
- **Human review time:** 
> Reading time is built into the meeting itself (silent reading at the start); no duration is stated. Writing and peer-review time is put at a week or more for a great memo, including colleague review and a couple of days set aside.
- **Effect on agent performance:** Not addressed (2018 letter about human meetings).
- **Interface modality:** 
> Narrative prose document versus slides; Bezos explicitly rejects slide-oriented presentations in favour of full-sentence narrative memos read in a shared meeting. No mention of editors, comments or diffs beyond colleague review of drafts.
- **Granularity mechanism:** 
> Length cap (six pages) and one document per meeting; the narrative structure forces the essential argument onto a bounded page count. Review happens by colleagues before the meeting and collectively during the silent read.
- **Planning time:** 
> Strongly supports longer upfront writing time: a high-standards memo 'might take a week or more', and unrealistic beliefs about scope 'kill high standards'. Claims the payoff is high-quality meeting discussion, but offers no measurement.
- **Mitigation offered:** 
> Replace slides with six-page narrative memos; read the memo silently at the start of the meeting; set realistic expectations that a good memo takes a week or more; write, rewrite, get colleague edits, rest the draft and edit again; teach scope rather than demand individual writing skill.

### Caveats

- **Counterpoints:** 
> The memo is short and bounded (six pages), not a large set of documents, so it argues for concise documents rather than more documentation. It is about human decision meetings, not software specs or code, and makes no claim that documents should be the source for code. The week-long writing time is spent by a skilled human author refining one document, which differs from fast generation of many documents by an agent.
- **Limitations stated:** 
> No data, sample or measurement; anecdotal and self-reported by the company's CEO in a promotional shareholder letter. Bezos himself says the standard for a great memo is 'squishy' and hard to define. Applies to Amazon's culture; generalisability is not tested.

### Fields with unverified values (those values omitted above)

- doc_lifecycle_stance

## Donald Knuth, Literate Programming (The Computer Journal, 1984)

### Source

- **Citation:** 
> Donald E. Knuth, 'Literate Programming', The Computer Journal 27(2):97-111, 1984 (received September 1983). DOI https://doi.org/10.1093/comjnl/27.2.97. Full text read from the author-distributed copy at http://www.literateprogramming.com/knuthweb.pdf (marked 'submitted to THE COMPUTER JOURNAL').
- **Source tier:** Peer-reviewed (journal article)
- **Sponsor and incentive:** 
> Supported in part by the US National Science Foundation (grants IST-8201926 and MCS-8300984) and the System Development Foundation. Knuth is the author of the WEB system and TeX that the paper promotes, though they were not commercial products.
- **Evidence type:** 
> Single-practitioner trial (author's own experience building TeX, TANGLE and WEAVE in WEB) with worked example; opinion

### Claims

- **Key claims:** 
> 1) The time is ripe for significantly better documentation of programs, best achieved by considering programs to be works of literature. 2) Programmers should change attitude: instead of instructing a computer what to do, concentrate on explaining to human beings what we want the computer to do. 3) The literate programmer is an essayist, concerned with exposition and style, introducing concepts in the order best for human understanding. 4) In WEB, one source file produces both a typeset document (WEAVE) and an executable program (TANGLE), so program and documentation are 'consistent with each other'. 5) Programs should be presented in whatever order is best for human comprehension, not a rigid top-down or bottom-up order; this is called perhaps the greatest lesson. 6) WEB programs are more readable than the same program written purely in Pascal, even if well commented. 7) Total time to write and debug a WEB program is no greater than for Algol or Pascal, even with substantially more documentation, because extra commentary time is regained in reduced debugging. 8) Writing in 'expository mode' forces clarity and makes it harder to fool oneself. 9) Typeset documentation is costly to regenerate, so in practice developers work from slightly obsolete hardcopy and read the WEB source when up-to-date information is needed.
- **Figures:** 
> WEB user's manual under ten pages. About six weeks to prepare TANGLE.WEB and WEAVE.WEB; about eight weeks total to create Version 0 of WEB including language design, debugging and a brief manual; then about one enhancement per month for 18 months. Typesetting at an assumed four seconds per page means four minutes for a 60-page document, enough to discourage reprinting more than once or twice a day. A 10-page program can be written and debugged 'in an afternoon and evening'. All from the author's own experience; no controlled measurement.
- **Direct quotes:** 
> 'Let us change our traditional attitude to the construction of programs: Instead of imagining that our main task is to instruct a computer what to do, let us concentrate rather on explaining to human beings what we want a computer to do.' (Section A, Introduction). 'I believe that the time is ripe for significantly better documentation of programs, and that we can best achieve this by considering programs to be works of literature.' (Section A). 'The program and its documentation are both generated from the same source, so they are consistent with each other.' (Section B, The WEB System). 'The extra time I spend in preparing additional commentary is regained because the debugging time is reduced.' (Section L, Economic Issues). 'in whatever order is best for human comprehension' (section on top-down vs bottom-up).

### Relevance

- **Evidence of sprawl:** 
> Knuth notes that the woven document is expensive to regenerate, so 'it is therefore customary to work with hardcopy documentation that is slightly obsolete, and to read the WEB source file itself when up-to-date information is required.' The rendered documentation drifts and readers fall back to the single source. He also concedes many computer scientists will not enjoy WEB and that primitive comment facilities give 'a good excuse for not documenting programs well'. No volume or doc-to-code ratio data.
- **Human review time:** 
> Not measured for reviewers. Author reports total writing plus debugging time no greater than conventional programming despite much more documentation.
- **Effect on agent performance:** Not addressed (1984, predates LLM agents).
- **Interface modality:** 
> Typeset printed document (WEB to TeX) for human reading versus plain source; Knuth anticipates graphic workstations displaying 'selected program sections on demand' by typesetting only sections of current interest rather than producing hardcopy for an entire document.
- **Granularity mechanism:** 
> Program split into small numbered sections (modules), each combining informal TeX commentary, definitions and code, presented in expository order; TANGLE reorders them for the compiler. Proposes on-demand display of only the sections of current interest, an early form of progressive disclosure.
- **Planning time:** 
> Implicit: writing in expository mode clarifies thinking up front and the extra documentation time is paid back by less debugging. No explicit planning-phase guidance.
- **Doc lifecycle stance:** 
> Permanent single source of truth: documentation and code are one source file from which both the document and the program are generated (documentation as source).
- **Mitigation offered:** 
> The WEB system (WEAVE and TANGLE): write one source mixing prose and code, generate both document and program from it so they stay consistent, order the exposition for human readers. Future ideas: unified tangle-and-compile, debugging in terms of WEB source, more modular compilation, and on-demand display of selected sections.

### Caveats

- **Limitations stated:** 
> Author states his experience 'cannot be extrapolated too far', that whenever he hit a problem with WEB he 'simply changed the system' (other users cannot), that his experience is 'highly colored by my own tastes', and warns readers to discount his claims as 'the ravings of a fanatic'. Single practitioner, self-report, no controlled comparison.

### Fields with unverified values (those values omitted above)

- access_status
- counterpoints

## This repository (leesinclair.dev): Spec Kit output measured from git

### Source

- **Citation:** 
> The leesinclair.dev repository itself: specs/ folder (four Spec Kit features) and src/ (Astro, TypeScript and CSS), measured 2026-12-08 with find, wc and git log.
- **Source tier:** Primary data, self-measured
- **Access status:** Fully read (local repository)
- **Sponsor and incentive:** None. The author of the thought owns the repository.
- **Evidence type:** Single-project measurement (n=1), not a study

### Claims

- **Key claims:** 
> Four Spec Kit features (001-leadership-hiring-site, 002-editorial-redesign, 002-visual-redesign-2026, 003-essay-publishing) produced 29 markdown files totalling about 34,550 words. The whole site's source (30 .astro, .ts and .css files under src/) is about 3,100 lines. After the features shipped, git shows one later edit to any spec file: a one-line Node version bump in specs/002-visual-redesign-2026/plan.md on 2026-11-21, made as part of a dependency upgrade. The largest single files are 001 spec.md (5,206 words) and 001 tasks.md (3,503 words, 70 task checkboxes).
- **Figures:** 
> Per feature: 001 = 10 files, 16,263 words, 1,487 lines, 1 commit (2026-08-29); 002-editorial = 2 files, 1,225 words; 002-visual = 9 files, 11,735 words, 2 commits (2026-09-12, then a one-line edit 2026-11-21); 003 = 8 files, 5,327 words, 1 commit (2026-09-07). Total 29 files, ~34,550 words. src/ = 30 files, ~3,096 lines.
- **Direct quotes:** 
> Diff of the only later spec edit: '-**Language/Version**: ... Node.js ≥ 22.12' / '+... Node.js ≥ 22.23'. Commit message: 'Raise Node floor to 22.23.4 for astro 7.4'.

### Relevance

- **Evidence of sprawl:** 
> Roughly 34,550 words of spec sit beside about 3,100 lines of code, and the specs were not revised as the site changed (many essays, a later redesign of essay publishing, Astro upgrades), apart from one version number.
- **Interface modality:** Spec Kit run through Claude Code slash commands (chat/CLI), producing markdown files in the repo.
- **Granularity mechanism:** 
> Spec Kit's fixed set per feature: spec, plan, research, data-model, contracts, quickstart, tasks, plus acceptance results in this repo.
- **Doc lifecycle stance:** In practice, write-once: specs are kept in the repo but not maintained after the feature shipped.
- **Mitigation offered:** 
> None. CLAUDE.md still sends non-trivial features through the Spec Kit cycle; essays and small changes go through other skills.

### Caveats

- **Counterpoints:** 
> Git history may hide drafting and revision done before the first commit of each feature. The specs may still have been useful while the features were built, which this measurement cannot show. Word counts of markdown and line counts of code are different units.
- **Limitations stated:** 
> One project, one author, measured by the author's own tooling. Line count of src/ includes all .astro, .ts, .css and .mjs files under src/.

### Fields with unverified values (those values omitted above)

- effect_on_agent_performance
- human_review_time
- planning_time
