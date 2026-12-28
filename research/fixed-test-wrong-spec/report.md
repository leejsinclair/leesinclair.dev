# They fixed the test and left the spec wrong: how often specs come to contradict the code, how long they stay wrong, and whether linking scenarios to tests helps

Research completed 2026-12-28. Eight items, for a thought. Figures below come from the result files in `results/`; section references are there.

## Findings

**One study measures this directly.** Mehboob and Noller (arXiv 2612.40537, 24 December 2026) looked at 257 OpenSpec repositories, 80 of which had a linked test. When a linked test was later edited, a jury of language models judged that the edit contradicted the scenario in 228 of 2,258 Python and TypeScript pairs (10.1%). A manual check of a random sample confirmed 60 of 98 (61% +/- 10%). Multiplying the two gives about 6%. That sum is ours, not the authors'.

**The mismatch often happens while someone is editing the test.** In a separate commit-by-commit check of the code, 47 of 1,092 scenarios were contradicted, and in 45 of the 47 the same commit also edited the test but not the scenario. "The test and the code thus stay consistent, while the specification falls behind." The authors only follow tests whose assertions were later edited, and say this may explain the pattern.

**Most were still not updated months later.** 148 of 212 contradicted scenarios (69.8%) were unchanged at the cutoff. By the authors' estimate, 75% (Python) and 68% (TypeScript) had not been updated after four months. Where a scenario was updated, half of the updates came within 12 days (Python) or 26 days (TypeScript).

**OpenSpec does not notice.** It stores no link from a scenario to its test. In our own toy project (CLI 2.4.2), an archived scenario said 30 minutes and the code and test were then changed to 15. The test passed and `openspec validate --all --strict` exited 0. The optional verify skill was read, not run.

**Agents follow stale instructions, though nobody seems to have tested stale specs.** In Xu and Wu (arXiv 2610.30571), 90.1% of convention choices matched a stale instruction file. Claude Code named the conflict in 79 of 80 runs, and still followed the file in 86.2% of the choices in those runs. In Mehtiyev et al. (arXiv 2611.09802), none of 732 runs edited the instruction file, though they were not asked to.

**The remedy is a suggestion, not a result.** Mehboob and Noller suggest that tools link scenarios to tests and ask about the scenario when an assertion changes, and that developers update both in the same commit. Nobody was found to have tested either. A link alone would miss this case, because it still resolves after the test is edited.

## Corrections to the original idea

- **Title.** "Left the spec wrong" goes further than the study, which says "we do not determine whether the specification or the code is correct". "They fixed the test and forgot the spec" is safer.
- **"Less often than the complaints suggest"** has no support. No source measures how common people think the problem is.
- **"Once wrong they mostly stay wrong"** should be limited to what was observed: most were unchanged about four months later. Tan, Wagner and Treude (arXiv 2212.01479) found that 73.6% of outdated README and wiki references in top-1000 projects were eventually resolved.
- **The remedy** needs both parts: the link, and a prompt when the assertion changes.

## Do not write

- That 10.1% of specs are wrong. The denominator is pairs whose linked test was later edited.
- That 81.5% of specs are never updated (Agarwal et al., arXiv 2608.25202). Most of those files are finished change records, and the authors say commit counts "cannot show spec decay".
- That agents follow stale specs 90% of the time. The figure is for instruction files in synthetic projects.
- That no tool checks for this. The three examined (OpenLore, spec-as-source, spectra-cli) do not make this specific check, though OpenLore can flag mapped code that changes without its spec.
- That stale specs cause bugs. The comment study (arXiv 2409.10781) shows association only, and its tables disagree with each other.

## Limits

- The central figures rest on one five-page preprint, four days old. Its repositories come from Agarwal et al.'s SpecMine dataset, so the two are not independent.
- The code contradictions had a lower confirmation rate than the test ones: 25 of 45 in the check at cutoff (53% weighted). The 45 of 47 figure is therefore not hand-verified case by case.
- The study does not report whether people or agents made the edits.
- The evidence on agents is from preprints, and one of them (Sheikh, arXiv 2612.33355) had a non-significant main test (p = 0.25).
- Zampetti et al. (2020) was read in abstract only. Leave out its 37% figure unless the full text is opened.

## Sources in detail

1. [Mehboob and Noller, Spec Decay in OpenSpec](#1-mehboob-and-noller-spec-decay-in-openspec) - Core study | Direct on specs: OpenSpec scenarios, their tests and code in open-source repositories.
2. [Agarwal et al., Spec-Driven Development as Prescribed and as Practiced](#2-agarwal-et-al-spec-driven-development-as-prescribed-and-as-practiced) - Spec evidence | Direct on specs for revision counts, retention habits and practitioner reports.
3. [Gherkin feature files and code co-change studies](#3-gherkin-feature-files-and-code-co-change-studies) - Analogue | Analogue.
4. [Wen et al. 2019, code-comment inconsistencies](#4-wen-et-al-2019-code-comment-inconsistencies) - Analogue | Analogue.
5. [Code comment inconsistency and bug introduction](#5-code-comment-inconsistency-and-bug-introduction) - Consequence | Analogue.
6. [Effect of outdated or wrong specs on coding agents](#6-effect-of-outdated-or-wrong-specs-on-coding-agents) - Consequence | Analogue.
7. [OpenSpec archive and verify workflow](#7-openspec-archive-and-verify-workflow) - Remedy | Direct on how the tool works (source, docs and a hands-on check).
8. [Scenario-to-test linking and spec drift tools](#8-scenario-to-test-linking-and-spec-drift-tools) - Remedy | Tool documentation and source code only for the three SDD tools.

## 1. Mehboob and Noller, Spec Decay in OpenSpec

### Basic info

**Name**

Spec Decay in OpenSpec: An Empirical Study of Spec-Code Contradictions

**Author or owner**

Samra Mehboob and Yannic Noller, Ruhr University Bochum, Germany

**Date**

arXiv v1 submitted 24 December 2026 (only version). Repositories cloned 3 November 2026, which is the data cutoff. Repositories chosen from SpecMine v1.0, a July 2026 snapshot.

**Source type**

Preprint, 5 pages, cs.SE. No venue, submission or acceptance is stated in the PDF or on the arXiv page.

**Funding or interest**

No funding, acknowledgement or conflict-of-interest statement in the paper. Both authors are academics; no tie to OpenSpec (Fission AI) is stated.

### Claim

**Summary**

The authors follow tests written alongside OpenSpec scenarios through later commits. When such a test is later edited, the edit contradicts the scenario in about one pair in ten, according to a jury of three language models; a manual check of a sample confirmed about 61% of those reports. Most contradicted scenarios were still unchanged at the cutoff. When a scenario was eventually touched, it was deleted more often than rewritten. The paper suggests tools keep scenario-to-test links and developers update the scenario in the same commit.

**Key figures**

- 257 OpenSpec repositories: 79 Python, 26 Java, 152 TypeScript (Section III Data; Table I). Only 80 had a linked test (Section III, D); 74 Python and TypeScript repositories had pairs judged for RQ1 (Table II).
- 118,715 scenarios in archived changes (our sum of 33,144 + 2,602 + 82,969); 9,627 candidate tests (our sum); 2,461 tests linked to a scenario (1,157 + 123 + 1,181) (Table I; Section I).
- RQ1, headline: 228 of 2,258 Python and TypeScript scenario-test pairs with a later test edit judged contradicted, 10.1%. Python 73/748 (9.8%), TypeScript 155/1,510 (10.3%) (Abstract; Table II; 228 is in Section IV).
- Java: 0 of 66 pairs contradicted. The 66 pairs are NOT in the 2,258 denominator. Including them gives 228/2,324 = 9.8% (our arithmetic) (Section IV RQ1; Table I).
- 37 of 74 Python and TypeScript repositories with such edits had at least one contradicted pair (Table II).
- Manual check, RQ1: 60 of 98 labelled contradictions confirmed, 61% +/- 10%, weighted by language. Python 38/62, TypeScript 22/36, both 61% (Section IV; Table II).
- Manual check, RQ2: 25 of 45 confirmed, 53% +/- 10% weighted (unweighted 55.6%). Python 15/22 (68%), TypeScript 10/23 (43%) (Section IV; Table II).
- Second rater labelled 41 of the 143 cases (29%); Cohen's kappa 0.61 (Section III Validation; Table II).
- 20 pairs the jury called consistent were also labelled; no contradiction found (Section IV RQ1).
- Placebo false-positive rate for RQ1: 0/733 Python, 5/1,456 TypeScript, 0.2% overall (Table II).
- RQ2: at cutoff the code contradicts 76 of 981 scenarios still in the main spec with a runnable original test, 7.7%. Commit by commit: 47 of 1,092, 4.3%. In 45 of those 47, the commit that changed the code also edited the test but not the scenario (Section IV RQ2; Table II).
- RQ3: 148 of 212 followed RQ1 pairs (69.8%) unchanged at cutoff; Python 53/69 (76.8%), TypeScript 95/143 (66.4%). Dropping the 34 pairs rejected in the manual check: 122 of 178 (68.5%) (Section IV RQ3; Table II).
- RQ3: of the other 64 pairs, 36 scenarios were deleted (56.3%) and 28 rewritten; 20 rewrites matched the edited test (31.3% of 64; 9.4% of 212) (Sections I and IV; Table II).
- RQ3, Kaplan-Meier estimate: four months after the contradicting test edit, 75% in Python and 68% in TypeScript not updated. Of those updated, half were updated within 12 days (Python) and 26 days (TypeScript) (Section IV RQ3; Fig. 3).
- Kind of contradiction: 62% different behavior, 33% only a name (identifier, file path or label), 5% jurors disagree (Section IV RQ1).
- 177 of 228 contradicted pairs (77.6%) were already contradicted at the first test edit after archiving (Section IV RQ1).
- Our arithmetic, NOT the authors': 10.1% x 61% = about 6.2% of pairs.

**Exact quotes**

- Abstract: "In Python and TypeScript, the jury reports scenario–test contradictions in 10.1% of 2,258 pairs with a later test edit and scenario–code contradictions in 7.7% of 981 checked scenarios; in Java, it reports no scenario–test contradictions."
- Abstract: "Based on a manual check of 143 reported contradictions, we estimate that 61% of the scenario–test and 53% of the scenario–code contradictions are real."
- Abstract: "Of the pairs with a scenario–test contradiction, 69.8% still had an unchanged scenario at our data cutoff. Our results suggest that SDD tools should link scenarios to their tests and prompt developers to update a scenario in the same commit that contradicts it."
- Section III, Validation: "The first author labels a random sample of 98 of the contradictions reported for RQ1 (43%) and 45 of those reported at the cutoff for RQ2 (59%)."
- Section IV, RQ2: "The test and the code thus stay consistent, while the specification falls behind."
- Section VI: "A contradiction does not show that a developer made a mistake, because we do not determine whether the specification or the code is correct."
- Section VII, lead-in: "Based on our results, we make the following suggestions:"
- Section VII, C1: "SDD tool builders should keep a link from each scenario to the tests that check it. When a later change edits an assertion in one of these tests, the tool can then ask whether the scenario must be updated as well."
- Section VII, C2: "Developers using SDD should update or remove a scenario in the same commit whose test edit or code change contradicts it."

### Evidence

**Method and sample**

Repository mining. From SpecMine v1.0 (470,795 specification files, 73,030 public GitHub repositories) the authors took OpenSpec repositories with at least 10 stars, neither forks nor archived, whose main language is Python, Java or TypeScript: 257. For each scenario in an added or modified requirement they collected test functions added or edited in the same OpenSpec change. They kept as candidates only tests whose assertions were edited after the change was archived (t0) while the change's requirements stayed unchanged. LINKING: OpenSpec records no scenario-to-test link, so it was inferred. Three open-weight models (DeepSeek V4.1 Flash, GLM-5.3-Flash, GPT-OSS-120B, temperature 0) each named the scenarios an assertion checks and quoted the assertion; answers whose quote was not in the test were discarded; a link needed two of three jurors. RQ1 judged every later commit editing a linked test, capped at 500 tests and 500 edits per repository. RQ2 reran the original test after later commits touching the code it covers (at most 30 commits per scenario) and at the cutoff. RQ3 tracked the scenario's text with Kaplan-Meier estimates. WHO MADE THE EDITS: not reported. The paper does not separate agent from human commits; it only says an agent or a developer may make such a change.

**How contradiction was judged**

RQ1: a pair is contradicted if at least two of three models judge that a later test edit contradicts the scenario, having seen the scenario, the commit message and the test and code changes. Commits are skipped if the requirement had changed since t0 or a pending change was about to update it. RQ2: the original test must fail on an assertion and two jurors must judge that the failure contradicts the scenario. Accuracy: the first author labelled a random sample of 98 of the 228 RQ1 contradictions and confirmed 60 (61% +/- 10%). The sample was drawn from REPORTED contradictions and was heavier in Python (62 of 73) than TypeScript (36 of 155), so the authors weighted by language. It therefore measures precision, not how many contradictions were missed. Misses were checked on only 20 pairs called consistent, with none found (our calculation: this still allows a miss rate up to about 14% at 95% confidence). Kappa was 0.61 on 41 double-labelled cases from RQ1 and RQ2 combined.

**Persistence of drift**

Reported. 148 of 212 followed pairs (69.8%) had an unchanged scenario at the cutoff, or 68.5% after removing the 34 pairs rejected by hand. Observation time varies by pair, so the time-based estimate is the better one for duration: four months on, 75% (Python) and 68% (TypeScript) not updated. Updates that happen tend to come early (median 12 and 26 days among those updated). Only 20 of 64 updates rewrote the scenario to match the test; 36 deleted it. For 60.4% of unchanged pairs in Python and at least 40.0% in TypeScript, a later OpenSpec change edited the specification but not the contradicted scenario. For RQ2, 40 of 47 scenarios (85.1%) stayed unchanged.

**Which side was right**

Not determined, and the authors say so (Section VI). RQ2 describes the specification as falling behind, but that is about which artefact moved, not which was correct.

**Limitations**

Stated: the jury can link a test to the wrong scenario or call a harmless edit a contradiction; it can miss contradictions; RQ2 sees only what a linked test catches; only tests whose assertions were later edited are followed, which may explain why RQ2 contradictions coincide with test edits; rates may not hold for scenarios whose tests are never edited, for other SDD tools or for industrial projects. Also visible: about four in ten reported contradictions were not confirmed; most labels come from one author, and the second rater is not identified; the 69.8% still includes unlabelled false positives; pairs are not independent, since one scenario or repository can supply several; only 80 of 257 repositories had a linked test; Java has just 66 pairs, so zero is weak evidence (our calculation: compatible with a true rate up to about 4%); data are available only on request, although the introduction lists a dataset as a contribution; not peer reviewed as far as stated.

**Counter evidence**

Within the paper: about 90% of pairs with a later test edit were not judged contradicted; 39% of sampled reports were rejected; a third of contradictions were only stale names; half the Python and TypeScript repositories with such edits had none; Java had none. Some teams do repair specs in bulk: the paper cites two sync commits (epam/ai-dial-chat and rozx/Tsukuyomi). It also cites Hill (ESEM 2026), who found in 119 repositories that specification artifacts are not associated with fewer defects. No outside critique was searched for; the preprint is four days old.

### Relevance

**Evidence directness**

Direct on specs: OpenSpec scenarios, their tests and code in open-source repositories.

**Remedy and its evidence**

Two suggestions: (C1) tool builders keep a link from each scenario to its tests so the tool can ask about the scenario when an assertion is edited; (C2) developers update or remove the scenario in the same commit. Both are recommendations only. Nothing was built, trialled or compared, and no repository with stored links was studied. The support is indirect: most contradictions persist, and in 45 of 47 RQ2 cases the contradicting commit already edited the test. The study inferred links with a model jury at research time, which shows links can be approximated, not that keeping them reduces decay.

**Use in the thought**

SUPPORTS: when a linked test was later edited, contradictions were a minority; once present, most stayed for months; by construction every RQ1 contradiction arose in a commit that edited the test and left the scenario alone. DOES NOT SUPPORT: a rate for all specs or all scenarios (the denominator is pairs whose linked test was later edited); that the spec was the wrong side, so 'left the spec wrong' in the working title overclaims and 'left the spec contradicting the test' is safer; that agents made the edits; that linking works. '61% confirmed' must be described as 61% of a random sample of reported contradictions. THE 'NEARER 6%' FIGURE: multiplying is reasonable because the 98 were randomly drawn from the reported contradictions and both languages came out at 61%. Label it as our arithmetic (about 6.2%, roughly 5% to 7% from the +/- 10% margin alone). It corrects for false alarms only and assumes no missed contradictions, so it is not a full prevalence estimate. Do not say 'specs go wrong less often than people claim' on this source alone: it measures no perceived rate. Say 'updated', not 'fixed', for the 64 changed scenarios, since more were deleted than rewritten. A third of contradictions were naming only, so do not imply all were behavioral.

### Sources

**Urls**

- https://arxiv.org/pdf/2612.40537
- https://arxiv.org/abs/2612.40537

**Access status**

- https://arxiv.org/pdf/2612.40537: v1 read in full (5 pages, including tables; Fig. 3 read through its caption and text, not measured)
- https://arxiv.org/abs/2612.40537: metadata and submission history read
- Works cited by the paper (SpecMine, Hill, the example commits) were not opened; they are reported here as the paper describes them

## 2. Agarwal et al., Spec-Driven Development as Prescribed and as Practiced

### Basic info

**Name**

Spec-Driven Development as Prescribed and as Practiced (arXiv 2608.25202), which also releases the SpecMine dataset

**Author or owner**

Shyam Agarwal, Anmol Singhal, Bogdan Vasilescu and Travis Breaux (Carnegie Mellon University) and Andrew Macvean (Google). Agarwal and Singhal contributed equally.

**Date**

v1 25 August 2026 (a short dataset paper titled 'SpecMine: A Large-Scale Corpus of Spec-Driven Development Artifacts', by Agarwal and Vasilescu only). Version examined: v5, 16 November 2026, 31 pages. Repository data: GitHub snapshot of July 2026, collection ended 3 July 2026. Interviews May to September 2026. Reddit records February 2025 to September 2026.

**Source type**

Preprint of a mixed-methods empirical study with a public dataset. arXiv v5 names no venue for the full paper. SpecMine is one of two datasets of the MSR 2027 Mining Challenge.

**Funding or interest**

Supported in part by NSF Award #2217572, a CMU S3D Presidential Fellowship and a Google research gift (Section IX). One author works at Google, and Google's Gemini 2.5 Pro was the judge model. The authors also promote their own dataset for reuse. No declared interest in a drift tool.

### Claim

**Summary**

The study asks how people actually use spec-driven development compared with what the tools prescribe, using Reddit posts, 21 interviews and 266 active public repositories. On upkeep: 81.5% of spec files have only one recorded commit, but the authors say outright that commit counts cannot show spec decay. The figure is driven by OpenSpec's archived change records, which are meant to be finished. Among OpenSpec's living 'capability' specs, 47.4% have one commit, so just over half have been revised. Practitioners described two kinds of divergence: the agent departing from the spec while building ('implementation drift'), and the spec going stale as code later changes ('spec decay'). The study does not measure how often either happens. In a separate pull request sample, 81.2% of the pull requests that touched a spec also changed code, but pull requests that changed code and no spec were never collected.

**Key figures**

- 81.5% of spec files in the repository sample have a single recorded commit (sample: 36,890 files, 266 repositories, two files with no recorded history). Finding 4, Section IV-B; Figure 5.
- By OpenSpec role, share with one recorded commit: archived changes 95.4%, open change specs 84.2%, capability (living) specs 47.4%. 30.2% of capability specs have three or more commits. Appendix D, 'Revision (Finding 4)'. Our subtraction: 52.6% of capability specs have two or more commits.
- Sample mix behind the 81.5%: 19,067 archived changes against 6,644 capability specs, about three to one. OpenSpec is 78.4% of the sample's specs. Finding 4; Section VI-C; Appendix B.
- Other tools, one recorded commit: Spec Kit specs/ 74%, Kiro 74%, Conductor 92%, MoAI-ADK 22.3% (60.3% have three or more, but most MoAI-ADK files come from the vendor's own repository). Table VII, Appendix C; Appendix D.
- 81.2% of spec-touching pull requests also modify code: denominator 5,979 pull requests in 581 repositories, out of 949 repositories with at least ten stars that were swept. Section III-C; Table IV; Appendix A. This is a different sample from the 266 repositories. v1 gives 5,992 pull requests, later explained as including 13 duplicate rows.
- Interview codes (n = 21): spec-code drift 14; agent deviates during implementation 8; spec goes stale as code evolves 7; drift detection and checks 7. Counts are ours, from the participant lists in Table X, Appendix J. Codes were assigned independently, and the authors say accounts show which practices exist, not how common they are.
- How participants keep specs (n = 21, our counts from Table X): living spec kept current 10; accumulated record 6; discarded after implementation 3.
- 98.3% of 36,888 spec files with a recorded history have a single author. 68.5% of 1,731 inline comments on specs were written by bots. Appendix D.
- 77.6% of specs contain implementation detail (file-weighted estimate from 1,000 documents judged by an LLM); 75% of those name classes, functions, file paths, data structures or library versions. Finding 1; Appendix D.
- Corpus: 470,795 spec files from 73,030 public repositories, with 780,335 spec-file commits, plus 98,574 Kiro artifacts from 12,910 repositories. 92% of specs were first committed in 2026. Section III-C; Table II.

**Exact quotes**

- "81.5% of spec files have a single recorded commit, and the share varies with where a tool files a spec" (Finding 4, Section IV-B)
- "Commit counts therefore cannot show spec decay, which would require checking whether the behavior a spec describes changed while the spec did not." (Section VI-B, Construct Validity)
- "Commit counts understate revision. The histories we retrieved do not follow renames, so a file moved to a new path loses the commits made before the move. OpenSpec's archive step moves every completed change in this way." (Section VI-B)
- "the code part will be mutated, and the spec will be left alone" (participant P2, Finding 10, Section IV-D)
- "Checks such as scheduled agent reviews or end-to-end tests in continuous integration can show that code and spec disagree, but not which is wrong." (Finding 10)
- "Our study did not establish whether any of these tools checks that specs and code still agree after the implementation is complete." (Section V-C)
- "To reduce implementation drift, tools should turn acceptance criteria into tests the agent must pass and link spec clauses to tests and code for traceability." (Section V-C, Implications)
- "Future research should measure drift in SpecMine by examining pull requests that modify both specs and code and OpenSpec records that identify modified capabilities." (Section V-C, Implications)
- "How often is a spec kept in sync as the code evolves, and when the two drift apart, which side changes first?" (listed as a research question for others, Appendix A-D)

### Evidence

**Method and sample**

Three sources analysed largely in parallel. (1) Thematic analysis of 154 Reddit posts and comments, 99 of them relevant. (2) Semi-structured interviews with 21 practitioners: 8 tool makers and 13 tool users, median 55 minutes. (3) Repository mining. SpecMine was built from GitHub code search for files named spec.md or specs.md, plus a separate search for Kiro's .kiro/specs/ directory; tools were identified from directory paths. The analysed sample applies five filters: a named tool, at least ten stars, public and neither archived nor a fork, a recognised open source licence, and at least ten distinct commits touching specs. That leaves 266 repositories and 36,890 files. Revision was measured as distinct commits per file at its current path. The pull request layer is a separate sweep of 949 repositories covering eleven tools; a pull request enters only if it touches a spec file. The paper gives no breakdown by programming language, and the analysis was not limited to particular languages.

**How contradiction was judged**

Not applicable: no spec was compared with code to detect a contradiction. Drift is defined conceptually from the interviews (Finding 10), with an example: the spec says a session expires after 30 minutes. If the agent builds 60, that is implementation drift. If a later change deliberately sets 60 and the spec still says 30, that is spec decay. The LLM judge was used only to classify spec content and type of work, not drift. For it the paper reports that supporting quotes matched the source text for 98.3% of content labels and 99.4% of work labels, which is a check on quotation, not on label accuracy.

**Persistence of drift**

Not reported. The paper has no figure for how long a mismatch lasts or how often it is repaired. The one-commit figures are not a substitute: they do not check whether the behaviour changed, and there is no adjustment for file age, although 92% of the wider corpus was first committed in 2026 and collection ended on 3 July 2026. The authors list spec churn, half-life and staying in sync as questions the dataset could answer (Appendix A-D).

**Which side was right**

Not determined. The authors say checks can show that code and spec disagree but not which is wrong, and that the decision is left to a person (Finding 10; Section V-C). Their two terms do imply a side: in implementation drift the code departs from the spec, in spec decay the spec is out of date.

**Limitations**

Stated by the authors: commit counts cannot show decay; histories do not follow renames, and OpenSpec's archive step moves every completed change, so earlier edits are lost; squashed or rebased commits merge edits; a recorded revision may only fix a typo; deleted specs are absent; the sample is public, popular and OpenSpec-heavy; six of the 13 document types take at least half their files from one repository; interviewees are likely more engaged than average; no inter-rater agreement was computed; the adoption period is under a year. On co-change: a pull request may touch a spec for unrelated reasons, a spec merged first and implemented later is missed, and pull requests that touch no spec are never captured. Visible to us: requiring ten or more spec commits per repository selects projects that keep working on specs, so upkeep elsewhere may be lower; there is no control for file age; and the 81.2% has no matching figure for the share of code changes that update a spec.

**Counter evidence**

Within the paper: living specs are revised more often than the headline suggests (52.6% of OpenSpec capability specs have more than one commit, by our subtraction), and OpenSpec's archived changes are finished records, so a single commit there is expected rather than neglect. The rename problem also means 81.5% overstates how many files were never edited. The authors do not present the figure as evidence of neglect. Outside it: Mehboob and Noller (arXiv 2612.40537, 24 December 2026) use SpecMine to measure what this paper left open. Their jury flagged scenario-test contradictions in 10.1% of 2,258 Python and TypeScript pairs with a later test edit, and they estimate 61% of the flagged cases are real. So decay among the pairs they could follow was a minority outcome, though 69.8% of the contradicted scenarios were unchanged at their cutoff.

### Relevance

**Evidence directness**

Direct on specs for revision counts, retention habits and practitioner reports. Not direct on drift: it records people describing decay but does not measure its rate or duration.

**Remedy and its evidence**

Recommended, not tested. For implementation drift: turn acceptance criteria into tests the agent must pass, and link spec clauses to tests and code. For spec decay: tools should detect code changes linked to specs, or made without specs, and draft updates for a human to confirm. Practitioners should write or approve the acceptance criteria. Note that linking to tests is offered for implementation drift, not directly for later decay. The authors also warn that tests may pass while a constraint in an earlier spec is broken, and doubt that current approaches scale. Checks that participants built themselves were described as costly and, when run by agents, unreliable: P20 said one verify command worked about half the time, which is one person's account.

**Use in the thought**

Supports: practitioners report that specs go stale when code changes; 7 of 21 interviewees were coded for it (our count). Most committed spec files show one recorded commit, if the split is given: 95.4% for archived changes, 47.4% for living specs. A disagreement does not say which side is wrong. It is also useful as the source that named 'spec decay' and left its rate open, which Mehboob and Noller then measured on the same dataset. Does not support: how often specs contradict code, how long they stay wrong, or that linking scenarios to tests helps. Overclaims to avoid: '81.5% of specs are never updated' or 'are stale'; quoting 81.5% without saying the sample is mostly finished change records; reading 81.2% as 'specs are updated in 81% of code changes', when it runs the other way (of pull requests touching a spec, the share that also touch code); and treating the 266-repository sample as the full 73,030. Do not present this paper and Mehboob and Noller as independent samples, since both draw on SpecMine.

### Sources

**Urls**

- https://arxiv.org/abs/2608.25202
- https://arxiv.org/pdf/2608.25202 (v5)
- https://arxiv.org/pdf/2608.25202v1
- https://arxiv.org/pdf/2612.40537

**Access status**

- arXiv 2608.25202 v5 PDF: main text and Appendices A to D, H and J read in full from extracted text; judge prompts (Appendix F), Reddit community table (Appendix G) and reference list not read closely. Figures read from extracted text, not viewed.
- arXiv 2608.25202 abstract page: metadata and version history read.
- arXiv 2608.25202 v1 PDF: main text and most appendices read, to compare versions. v2 to v4 not read.
- arXiv 2612.40537 PDF: abstract, introduction, related work, threats and conclusion read; results section only in part. Used here for counter-evidence only.
- SpecMine dataset, GitHub sample and replication package: not opened; no figures were recomputed from the data.

## 3. Gherkin feature files and code co-change studies

### Basic info

**Name**

Gherkin feature files and code co-change studies: (A) Yang et al., MSR 2019, 'Predicting Co-Changes between Functionality Specifications and Source Code in Behavior Driven Development'; (B) Zampetti et al., IST 2020, 'Demystifying the adoption of behavior-driven development in open source projects'

**Author or owner**

(A) Aidan Z.H. Yang and Ying Zou (Queen's University, Canada), Daniel Alencar da Costa (University of Otago, New Zealand). (B) Fiorella Zampetti, Andrea Di Sorbo, Corrado Aaron Visaggio, Gerardo Canfora, Massimiliano Di Penta (Di Penta and Di Sorbo are at the University of Sannio, Italy; the others' affiliations were not checked).

**Date**

(A) May 2019, MSR 2019, pp. 534-544, doi 10.1109/MSR.2019.00080. The collection date is not stated; the 50 projects listed in Table I were created 2009-2012. (B) Online 19 March 2020; Information and Software Technology vol. 123, article 106311, July 2020. Collection window not seen because the full text is paywalled.

**Source type**

Both peer reviewed: (A) conference paper, (B) journal article. Supporting: Binamungu et al., SANER 2018 (peer-reviewed practitioner survey); Chandorkar et al., 2022 (exploratory study that summarises both papers); Shi et al., arXiv 2607.19703, July 2026 (preprint).

### Claim

**Summary**

(A) Links Gherkin .feature files to Java source files in 133 GitHub projects by word similarity, then trains models to predict whether a commit should also touch a .feature file. It assumes that .feature files can go out of date and offers a warning aid. It does not measure how many are out of date. (B) Looks at BDD framework use in 50,000 popular projects, tests with Granger causality whether scenarios/fixtures and production code evolve together in 20 Ruby projects, and surveys 31 developers. Co-evolution appeared in about 37% of cases, with scenario and fixture changes often arriving with or after the code change. Together they show that being executable does not by itself make the spec move with the code, and that where the two do move together the spec often does not lead. Neither shows that the specs were wrong.

**Key figures**

- (A) 79.8% linking accuracy: 360 of 451 sampled links judged genuinely linked by manual check (RQ1 findings; the abstract rounds to 79%).
- (A) 60,203 links within the same commit and 1,815 cross-commit links (RQ1). Our calculation: cross-commit links are 2.9% of the 62,018 detected links. This is NOT a drift rate; see limitations.
- (A) Sample funnel (Section III, step text and Fig. 3): 1,005,247 projects retrieved, 59,933 Java, 927 with a .feature file, 890 with more than one BDD commit, 133 with English logs and status data.
- (A) AUC 0.77 random forest, 0.74 Naive Bayes, 0.70 logistic regression for predicting a .feature change (RQ2; tenfold cross-validation).
- (A) Largest AUC decreases when a predictor is removed: test files added 0.17, other files modified 0.11, test files renamed 0.09, source LOC deleted 0.08 (RQ3).
- (A) Illustrative example: code changed 12 Oct 07:50, .feature files caught up 12 Oct 09:28, which the paper calls 'roughly two hours' (Section II, Fig. 2).
- (B) About 27% of the 50,000 sampled projects use BDD frameworks, 68% among Ruby projects (abstract; 27.25% per two secondary sources).
- (B) 'In about 37% of the cases' co-evolution between scenarios/fixtures and production code was found, from a sample of 20 Ruby projects (abstract). The unit of 'cases' is unclear from the abstract; Chandorkar et al. restate it as 'about 37% of the projects', but 37% of 20 is 7.4, so the denominator is probably not simply projects.
- (B) 31 developers surveyed (abstract). No percentage behind 'most of them' was available.
- Binamungu et al. 2018: 75 practitioners from 26 countries; 61% said duplication can make BDD specs difficult to extend and change (Section IV-D).
- Shi et al. 2026 preprint: 65.1% of scenarios modified after creation and each glue code method modified four times on average, in eight Java projects (empirical observations section). Shows change, not staleness.

**Exact quotes**

- (A) 'maintaining traceability between .feature files and source code requires human efforts. Therefore, .feature files can be out-of-date, reducing the advantages of using BDD.' (Abstract)
- (A) 'An out-of-sync BDD co-change occurs when a .feature file and its corresponding source code files are modified in separate commits.' (Section I)
- (A) 'As the project scales up, it becomes harder to understand which .feature file corresponds with which source file or methods, and out-of-sync co-changes become more prevalent.' (Section II; asserted from one example project, not measured)
- (B) 'In about 37% of the cases, we found a co-evolution between scenarios/fixtures and production code. Specifically, changes to scenarios and fixtures often happen together or after changes to source code.' (Abstract)
- (B) 'while they understand the intended purpose of BDD frameworks, most of them write tests while/after coding rather than strictly applying BDD.' (Abstract)

### Evidence

**Method and sample**

(A) Mining study of 133 Java projects on GitHub with .feature files. Nouns and verbs are extracted from .feature files (Stanford CoreNLP) and identifiers from Java files; a pair is linked when cosine similarity exceeds 0.95 (the top 25% of similarities). Cross-commit links count only within 'one work week (or 2400 minutes)'. 451 links were checked by hand by two of the three authors. Classifiers used 19 predictors kept from 24 candidates; step definition changes were deliberately removed because their link to .feature files is obvious. (B) Three phases per the abstract: framework use in 50,000 popular projects in five languages (Java, JavaScript, PHP, Python, Ruby per Chandorkar et al.); co-evolution of scenarios, fixtures and production code in 20 Ruby projects using Granger's causality test; survey of 31 developers. How the 20 were chosen, the time binning, lags and significance thresholds were not seen.

**How contradiction was judged**

Not judged in either study. (A) 'Out-of-sync' means only that linked files changed in separate commits, a timing measure. Nobody compared what a scenario says with what the code does. The 79.8% is accuracy at linking files, not at detecting drift. (B) Granger causality tests whether one series of changes helps predict another. It does not test whether content agrees, and it is not proof of cause. Per the abstract, it covers scenarios and fixtures against production code.

**Persistence of drift**

Not reported as a statistic. (A) Gives a single example repaired in roughly two hours, and by design ignores cross-commit gaps beyond its one-work-week window, so long-lived drift is invisible to it. (B) The abstract reports order (together or after), not duration; whether the full text gives lags is unknown.

**Which side was right**

Neither says, from what was read. (A) treats the .feature file as the side needing an update when code changes, an assumption rather than a finding. (B)'s abstract gives only the order of change.

**Limitations**

(A) Stated: the one-week window is an assumption, manual labelling may be biased, the predictor list is not exhaustive, only 133 projects and preferably large industry projects would be used. Visible: only co-changes that happened are counted, so a .feature file that should have changed and never did is not recorded as drift; the model learns what developers did, not what they should have done; a 0.95 similarity cut-off misses links with different vocabulary; the text calls the 451 both a sample of all links and 'cross commit work items'; 2400 minutes is 40 working hours but only 1.7 elapsed days, and which was applied is unclear. Chandorkar et al. note the data is mostly small personal projects, includes repositories with fewer than ten stars, and that step definitions were not studied. (B) Visible from the abstract: 20 projects, one language, 31 respondents, and BDD tools often used for unit testing, so many 'specs' may not be Gherkin or business-readable (RSpec is by far the most adopted tool for Ruby, as quoted in Islam's thesis). Absence of a Granger relationship can mean low change volume or code changes that needed no spec change.

**Counter evidence**

The same data can be read favourably. In (A) 97% of detected links were in the same commit (our calculation), though the method favours that result. In (B) scenarios and fixtures did co-evolve with code in a sizeable share of cases, and many code changes should not alter a behavioural spec, so 63% without detected co-evolution is not 63% stale. An executable scenario whose assertions still run will normally fail when behaviour contradicts it, a protection plain documents lack (reasoning, not a finding of these papers). In Binamungu et al. practitioners named the executable nature of the specs as a main benefit, and one described 'Living documentation that evolves with the system over time'; their complaints centred on cost, comprehension, speed and duplication rather than on specs contradicting code.

### Relevance

**Evidence directness**

Analogue. Gherkin scenarios are specs tied to tests, but these are human-written BDD files from before AI coding agents, and neither study measured contradiction between spec and code.

**Remedy and its evidence**

(A) Proposes warning developers before commit that a .feature file probably needs changing, then suggesting which one through the text-similarity links. The classifier was tested offline on historical commits (AUC 0.77); the warning was never put in front of developers, so there is no evidence it reduces out-of-date specs. (B) No remedy seen in the abstract; it concludes that applying BDD 'goes beyond the simple adoption of a BDD framework'. Neither tests a rule such as 'fix the spec before or with the test'.

**Use in the thought**

Supports: tying a spec to tests does not remove the work of keeping it current, and in one 20-project Ruby study scenario and fixture changes often came with or after the code, not before. Useful as a brief analogue for the pattern of fixing code and tests first and the spec later, if at all. Does not support: any rate of stale specs, any claim that the specs were wrong, or anything about AI agents. Avoid: '63% of specs drift'; '37% of projects' (the abstract says 'cases'); '79% of drift can be detected' (it is linking accuracy); 'Granger proves code causes spec changes'; calling (A) a measurement of outdated specs. Safe wording: 'A 2020 study of 20 Ruby projects found scenarios and code evolving together in about 37% of cases, with the scenarios often changing alongside or after the code.' Open (B) in full before leaning on the figure any harder than that.

### Sources

**Urls**

- https://danielcalencar.github.io/papers/Aidan-etal_MSR_2019_BDD.pdf
- https://doi.org/10.1016/j.infsof.2020.106311
- https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.infsof.2020.106311?fields=title,abstract
- https://mdipenta.github.io/journals/2020-01-01-Demystifying-the-adoption-of-behavior-driven-development-in-open-source-projects
- https://aidanby.github.io/files/MSR_pres.pdf
- https://scg.unibe.ch/assets/archive/papers/Patk22b.pdf
- https://lepebina.github.io/maintaining.pdf
- https://theses.gla.ac.uk/84085/1/2024IslamPhD.pdf
- https://arxiv.org/pdf/2607.19703

**Access status**

- Yang et al. 2019 (A): author-hosted PDF read, all sections (reference list not reviewed).
- Zampetti et al. 2020 (B): ABSTRACT ONLY, via the Semantic Scholar API. OpenAlex lists it as closed access; ScienceDirect returned 403; the author's page links no free copy that was found.
- Yang MSR slides: opening slides only.
- Chandorkar et al. 2022: abstract and related-work passages; secondary report on both papers.
- Binamungu et al. 2018: abstract, introduction and parts of the results.
- Islam PhD thesis 2024: passages citing Zampetti only; secondary report.
- Shi et al. 2026 preprint: abstract, dataset observations and related work passages only.

Left out as uncertain:

- funding_or_interest

## 4. Wen et al. 2019, code-comment inconsistencies

### Basic info

**Name**

A Large-Scale Empirical Study on Code-Comment Inconsistencies (Wen et al. 2019)

**Author or owner**

Fengcai Wen, Csaba Nagy, Gabriele Bavota, Michele Lanza; Software Institute, Università della Svizzera italiana (USI), Switzerland

**Date**

Published 2019, 27th IEEE/ACM International Conference on Program Comprehension (ICPC 2019), DOI 10.1109/ICPC.2019.00019. Projects selected from GitHub in November 2018; the complete commit history of each was analysed.

**Source type**

Peer-reviewed conference paper (11 pages)

**Funding or interest**

Swiss National Science Foundation, projects PROBE (No. 172799) and CCQR (No. 175513) (Acknowledgment). No commercial interest is stated or apparent. The authors say they plan to build comment-refactoring support, so they have a mild research interest in the problem mattering.

### Claim

**Summary**

The authors mined the full history of 1,500 popular Java projects to see how often a code change comes with a change to the related comment, then hand-classified 500 commits that looked like comment fixes. Across all change types, 7% of code changes came with a method comment change and 13% with a class comment change, which they combine as 13% to 20%. They say plainly that the other 80% or so are not necessarily inconsistencies, because many code changes need no comment update. The manual part shows what developers repair: misdescribed logic, leftovers from renames and refactorings, stale TODOs, dead references and old licence headers. The paper does not measure how many comments are wrong, or how long they stay wrong; it offers only dated anecdotes.

**Key figures**

- 1,500 Java projects, 3,323,198 commits analysed, about 1.3 billion AST-level changes (Abstract, Section I, Table I).
- All change types together: comment co-change in 7% of cases for method comments and 13% for class comments (Section IV-A). Denominator: AST-level code changes inside methods, counted only when one change category occurs in isolation on that method; not commits, and not comments.
- 13% to 20% of code changes trigger a comment change in the class and/or method comments (Section IV-A). This is a bound, not a measured rate: 13% if the two sets overlap completely, 20% (7 + 13) if they are disjoint.
- Range by change type, method comments (Fig. 1): 1% lambda expression, 2% method invocation, 2% expression, 3% literal, 6% name (renames), 14% selection, 69% variable declaration.
- Range by change type, class comments (Fig. 1): 4% iteration, 4% literal, 5% name, 14% selection, 67% method signature (the text says 0.68), 83% constructor.
- 3,641 commits matched the keyword pattern (update* or outdate*) and comment(s); 500 were randomly sampled (Section III-A).
- Of the 500: 138 false positives and 362 real comment changes, in 69 types, 25 of them relevant to code-comment inconsistencies (Section IV-B). The paper gives no count of commits that fixed an inconsistency.
- The 362 by category (Section IV-B, Fig. 3): Application Logic 136, Code Design/Quality 80, Formatting/Readability 63, Others 56, Maintenance 17, Copyright/License 10.
- Within Application Logic (Section IV-B): 35 comments wrongly described the logic, 25 were updated for a new implementation, 53 were improved with more detail.
- 54 commits concerned technical debt comments; 26 deleted the comment and 19 updated a TODO after a code change. 14 were updates following refactoring, 11 of those after renamed methods or variables (Section IV-B).
- The two evaluators disagreed on 51% of the classified commits, which went to a third (Section III-A).

**Exact quotes**

- "when considering all change types together we observe a co-evolution of code and comments happening in 7% of cases for method's comments and 13% of cases for class's comments" (Section IV-A)
- "This does not imply that in the remaining ~80% of cases code-comment inconsistencies are introduced, but they represent a possibility" (Section IV-A, RQ1 summary)
- "It is important to highlight that a code change does not always result in the need for updating the corresponding comment." (Section IV-C)
- "The issue is fixed 20 days later" (Section IV-A, alluxio rename example)
- "its Javadoc comment has only been updated one year later, in 2013" (Section IV-B, Apache Cordova Android example)
- "outdated copyright comments remained in source files for several years" (Section IV-B, Copyright/License)
- "Code-comment traceability is still an open problem" (Section IV-C)

### Evidence

**Method and sample**

Mining study plus manual classification. Projects: Java only, at least 500 commits and at least ten stars; 6,563 qualified, non-software repositories and forks were filtered out, and the top 1,500 by stars were kept. RQ1: GumTreeDiff extracted AST edits from every commit touching Java, on all branches. Files added or deleted in a commit, move actions and changes outside methods were ignored. Changes were grouped into 18 categories, and for each the authors computed the share that came with a change to the method's comments (Javadoc or inside the body) or the class Javadoc. Any addition, edit or deletion of a related comment counted. RQ2: 500 of 3,641 commits whose messages matched a keyword pattern, each tagged by two authors, with a third resolving conflicts; then an open discussion produced the taxonomy.

**How contradiction was judged**

RQ1 does not judge contradiction at all. It detects whether a comment changed in the same commit, not whether it needed to or was left wrong. RQ2 relies on developers' own commit messages to find candidates, then on the authors reading the diffs. No detector accuracy is reported. The available quality signals are the 138 of 500 keyword false positives (27.6%, our arithmetic) and 51% initial disagreement between evaluators; no kappa is given.

**Persistence of drift**

- Wen et al. report no duration statistic and no repair rate. They give only hand-picked examples: a comment left behind by a rename in alluxio, fixed 20 days later; an Apache Cordova Android Javadoc fixed a year after a 2012 refactoring; an Apache Groovy licence header corrected in 2011 after the project changed licence in 2007. All were eventually fixed, because the sample consists of fix commits, so they cannot show how much is never fixed.
- Separate study with real figures, for README and wiki references rather than comments: Tan, Wagner and Treude, arXiv 2212.01479 (Empirical Software Engineering manuscript, December 2022). References to code elements no longer in the source were still present after a month with a probability of around 55% in top-1000 projects and 45% in Google projects (Section 5.2; computed only over references that were eventually fixed). References outdated at the time of analysis had been so for 4.7 years on average in top-1000 projects and 4.2 years in Google projects (Section 5.1).
- Same study, repair: 73.6% (17,368 of 23,588) of outdated references in top-1000 projects were resolved at some point, and 55.5% (2,319 of 4,176) in Google projects. Only 39.1% and 43.3% of those fixes came from updating the documentation; 47.6% and 50.2% came from source changes, which the authors say includes mass deletion and restoration of files (Sections 5.3 and 7).

**Which side was right**

Not systematically reported. RQ2 looks only at commits that changed the comment, so the comment is the side corrected by construction. In the bitcoinj example both code and comment had carried the same wrong value; the code was fixed first and the comment later.

**Limitations**

- Stated: Java only; GumTreeDiff can misreport edits; methods without comments can only register insertions; manual classification is subjective; the 500 commits come from a keyword filter, so the taxonomy misses other kinds of fix.
- Visible in the source: co-change is not correctness. A comment edit in the same commit could be unrelated or wrong, and an unchanged comment could still be accurate.
- Visible: comment fixes made in a later commit are not counted in RQ1, and only changes of one category in isolation are counted, which leaves out mixed changes to a method.
- Visible: 'trigger' is the authors' word for co-occurrence in a commit; causation is not tested.
- Visible: popular open-source projects before late 2018, so before AI coding agents.

**Counter evidence**

- The authors themselves reject reading low co-change as bad practice (Section IV-C).
- Fluri et al. 2007, as reported by Wen et al. (Section II-A): in three systems, 97% of comment changes caused by code changes landed in the same revision as the code. When comments do get updated, it is mostly at once.
- Wen et al. say their result points the same way as Fluri et al.'s 23%, 52% and 43%, but those are shares of comment changes caused by code, while 13% to 20% is the share of code changes accompanied by comment changes. The denominators differ, so the two should not be compared directly (our observation).
- Tan et al. (arXiv 2212.01479) found 73.6% of outdated references in popular projects were eventually resolved, which cuts against 'mostly stay wrong' over a full project history, though many fixes came from the code side.
- No replication or published critique of the 13% to 20% figure was found in a brief search.

### Relevance

**Evidence directness**

Analogue. Code comments in Java, not specs or scenarios, and pre-AI. The supplementary Tan et al. study is also an analogue (README and wiki files).

**Remedy and its evidence**

Recommended, not tested. The authors suggest developers consider comments when refactoring, write comments that need less upkeep (for example, reference a constant instead of listing supported versions), and move comments nearer the code they describe. They ask researchers for comment-aware refactoring tools and better code-comment traceability, which is the closest parallel to linking scenarios to tests. No remedy was evaluated.

**Use in the thought**

Supports: descriptions beside code usually do not change when the code does (13% to 20% of code changes come with a comment change), and stale ones can sit for weeks to years before someone notices. It also supports the point that traceability between description and code is an old, open problem. Does not support: any rate of wrong comments, any typical time to repair, or the claim that linking works. Avoid: '80% of code changes leave comments wrong', 'developers forget the comment 80% of the time', or treating the 20-day, one-year and four-year examples as typical. For a duration figure use Tan et al., and say it covers README and wiki references to deleted code names. Note that its 73.6% eventual resolution complicates a flat 'once wrong, they stay wrong'.

### Sources

**Urls**

- https://www.inf.usi.ch/faculty/lanza/PUBS/P/Wen2019a.pdf
- https://web.archive.org/web/2023id_/https://www.inf.usi.ch/faculty/lanza/PUBS/P/Wen2019a.pdf
- https://doi.org/10.1109/icpc.2019.00019
- https://github.com/USI-INF-Software/ICPC2019-code-comment-inconsistencies
- https://arxiv.org/pdf/2212.01479

**Access status**

- Wen et al. PDF: read in full, from the Wayback Machine copy of the USI URL. The live URL returned a Cloudflare challenge to a scripted download. Citation links to individual commits show as [?] in this copy, so the example commits were not checked.
- DOI: metadata only, via OpenAlex; the IEEE page was not opened.
- Replication package: cited in the paper, not opened.
- Tan et al., arXiv 2212.01479: parts read (abstract, part of the introduction, method parts, results, discussion, limitations). The survival curve in Fig. 5.6 was not viewed; figures come from the text.
- Fluri et al. 2007 and 2009: secondary report through Wen et al. only.

## 5. Code comment inconsistency and bug introduction

### Basic info

**Name**

Investigating the Impact of Code Comment Inconsistency on Bug Introducing (arXiv 2409.10781)

**Author or owner**

Shiva Radmanesh (University of Calgary), Aaron Imani, Iftekhar Ahmed and Mohammad Moshirpour (University of California, Irvine)

**Date**

Submitted to arXiv 16 September 2024; v1 is the only version. The commit window mined from the Apache repositories is not reported. Older than the 2025-26 spec-driven period, so background only.

**Source type**

Preprint, marked 'Manuscript submitted to ACM'. Searches found no peer-reviewed version (absence not proven). Same work as Radmanesh's master's thesis, University of Calgary, 18 September 2024.

### Claim

**Summary**

In eight Apache Java projects, method changes whose comment no longer matched the code (as judged by GPT-3.5) had about 1.5 times the odds of sitting in a bug-introducing commit, compared with changes whose comment matched. That is for comparisons against commits from the previous 7 days. Over 14 days the figure falls to 1.14. The authors read this as an effect that is strongest straight after the mismatch appears and then fades. It is an association, not a demonstrated cause.

**Key figures**

- Odds ratio 1.52 for the 7-day window (Section 4.2; Table 7 total 1.5195). The abstract rounds to 'around 1.5 times'.
- Odds ratio 1.14 for the 14-day window (Section 4.2; Table 8 total 1.1393).
- Table 6: recent week 1.52, earlier week 0.946. In the week before last there is no raised risk at all; the point estimate is slightly below 1. The text does not say this plainly.
- Per project, 7 days (Table 7): 1.51, 2.44, 1.76, 2.68, 0.72, 1.50, 1.31, 1.24. Seven of eight above 1, one below.
- Per project, 14 days (Table 8): 0.73, 1.20, 0.96, 2.02, 0.92, 1.59, 1.16, 1.18. Three of eight below 1.
- Per project, earlier week alone (Table 6): 0.30, 0.94, 0.74, 1.56, 1.04, 2.84, 1.05, 1.17. No consistent direction.
- Table 7 total cells are method-level data records, not commits: 5,067 inconsistent and 34,183 normal records in bug-introducing commits; 3,313 inconsistent and 33,962 normal in non-bug-introducing commits.
- Our arithmetic from Table 7: 76,525 records, of which 8,380 (11.0%) were judged inconsistent. This is a share of commented methods that differed within the window, not of all comments.
- Detector benchmark, 1,000 manually verified CUP2 instances (Table 3): fine-tuned GPT-3.5 precision 94.4%, recall 82.95%, F1 88.30%; next best ADVOC F1 73.6%.
- Detector benchmark, full test set of 385,258 instances with 7,359 positives (Table 2; counts in Section 4.1): precision 90.97%, recall 96.38%, F1 93.60%.
- Without fine-tuning (Table 1): zero-shot F1 54.91%, few-shot F1 61.68%.
- Internal discrepancy: Table 4 (7-day 'general results') gives 2,710 / 36,672 / 2,342 / 44,907, which works out at 1.42, not 1.52. Its counts do not match Table 7's totals. Table 5 and Table 8 also differ in counts, though both give about 1.14. The paper does not explain this.
- Our recalculation: leaving out project 4, the 7-day pooled odds ratio drops from 1.52 to 1.38. Stratifying by project (Mantel-Haenszel) gives 1.47 for 7 days and 1.18 for 14 days.

**Exact quotes**

- "inconsistent changes are around 1.5 times more likely to lead to a bug-introducing commit than consistent changes" (Abstract)
- "Inconsistent changes are approximately 1.52 times more likely to result in a bug-introducing commit compared to regular changes within a one-week period and 1.14 times more likely within a two-week period." (Section 4.2, Finding)
- "Bug-introducing commits are more likely to be influenced by recent inconsistent changes than those that occurred earlier." (Section 4.2, Finding)
- "While LLMs like GPT-3.5 offer significant improvements over traditional methods, they are not infallible and may still produce false positives or negatives." (Section 6.1)
- "Given the absence of ground truth labels for our data records" (Section 3.2.2, on the Apache data)
- Contrast, Ibrahim et al.: "inconsistent changes do not necessarily increase the number of future bugs" (Section 9)

### Evidence

**Method and sample**

Observational repository mining with an odds ratio comparison. Data records were built from 32 Apache Java projects, but only 8 were analysed, because of LLM cost; the eight are numbered, not named. GitCProc identified bug-fixing commits and the SZZ algorithm traced them back to bug-introducing commits. Per project, bug-introducing commits were sampled at 90% confidence and 10% margin of error, with an equal number of other commits as a baseline (documentation-only and test-only commits removed from the baseline). Each sampled commit was compared with every commit in the previous 7 days, then 14 days. Each method that differed, and had a summary comment, became one record. Records judged inconsistent were the exposed group. The number of commits sampled is not reported.

**How contradiction was judged**

By GPT-3.5, prompted to compare the newer comment with both the old and new code. 'Outdated' means the comment fits the old code but not the new; 'earlier outdated' means it fits neither and is unchanged; both count as inconsistent. Accuracy was measured only on the separate CUP2 benchmark (88.30% F1 on the verified sample). That benchmark tests whether the old comment needed changing, which the authors say is a different question from the one used in the bug analysis. No accuracy figure is given for the Apache records; the authors say the model's written rationales 'enabled' manual evaluation but report no sample size or result. It is also unclear whether the bug analysis used the fine-tuned model.

**Persistence of drift**

Not reported. The study does not follow an inconsistency until it is repaired, so gives no lifetime or repair rate. The 7-day and 14-day windows measure the gap between compared commits, not the age of the mismatch: 'earlier outdated' records, whose mismatch predates the window, are included in the exposed group in both.

**Which side was right**

Not established. Inconsistent records are labelled 'outdated', which presumes the comment is the stale side. The paper does not check whether the code was the wrong side.

**Limitations**

Stated: LLM false positives and negatives; unaccounted temporal factors; only eight Apache projects; incomplete bug history affecting GitCProc. Visible in the paper: (1) no confidence intervals, p-values or significance tests; (2) no controls for change size, file churn, complexity or author, so hurried or large changes could cause both the stale comment and the bug; (3) many records can come from one commit, so they are not independent; (4) the comparison runs up to and includes the sampled commit, so the mismatch may be created by the same commit as the bug and need not come first or mislead anyone; (5) nothing longer than 14 days was tested, and the 'earlier outdated' group is not reported separately, so the claim of decay with the age of the mismatch is not directly tested; (6) an odds ratio is worded as 'times more likely', and because bug-introducing commits were deliberately sampled in equal numbers, absolute risk cannot be read from the tables; (7) errors in the tables: Table 4 and Table 7 disagree, Table 7 project 2 shows 250 where the printed ratio and total require 25, Table 1 swaps recall and F1 for fine-tuning relative to Table 3, and Just-In-Time and ADVOC have identical rows in Table 2.

**Counter evidence**

Ibrahim et al. (Journal of Systems and Software; author preprint dated September 2011), on FreeBSD, PostgreSQL and Eclipse, found that inconsistent changes are not necessarily correlated with more bugs. The risk lay in departing from the usual habit, for example missing a comment update where comments are usually updated. They also state their models cannot show causation. On timing they assume the opposite pattern: that out-of-date comments become more likely to cause bugs as time goes by, as developers forget the context. That is their reasoning, not a tested result. Inside this paper, project 5 at 7 days, three of eight projects at 14 days, and the pooled earlier week (0.946) all fall below 1.

### Relevance

**Evidence directness**

Analogue. It concerns Java method comments, not specs, scenarios or tests, and human-era Apache projects rather than agent-written code.

**Remedy and its evidence**

Recommends fixing inconsistencies as soon as possible and suggests AI-driven detection tools. Only recommended: no intervention was tested, and nothing shows that updating comments reduced bugs. Linking descriptions to tests is not discussed.

**Use in the thought**

Supports at most one cautious sentence: in one preprint covering eight Apache Java projects, changes with a mismatched comment had about 1.5 times the odds of being in a bug-introducing commit over a one-week window, and 1.14 over two weeks. If used, say it is comments rather than specs, association rather than cause, and that GPT-3.5 made the judgement. It does not support 'a stale spec causes bugs', 'stale specs get more dangerous the longer they sit', or any claim about how long drift lasts. The fading effect cuts against an argument that long-lived drift is the costly kind, though the design cannot settle that either. Do not quote the 88% or 94% benchmark scores as the accuracy of the bug finding. Given the table discrepancies and lack of significance tests, it is weak enough to leave out; if a consequence is needed, pair it with Ibrahim et al.

### Sources

**Urls**

- https://arxiv.org/abs/2409.10781
- https://arxiv.org/pdf/2409.10781
- https://prism.ucalgary.ca/items/0d6628fc-72b6-4d5a-afaf-05155d9dc176/full
- https://sail.cs.queensu.ca/data/pdfs/JSS_OnTheRelationshipBetweenCommentUpdatePracticesAndSoftwareBugs.pdf

**Access status**

- arXiv 2409.10781 PDF: body text and all tables read (Sections 1 to 7); replication package at anonymous.4open.science not opened
- arXiv abstract page: read
- Calgary thesis: repository record and abstract only, thesis PDF not opened
- Ibrahim et al. author preprint: abstract, threats to validity, conclusion and parts of the method and discussion read; not read in full

Left out as uncertain:

- funding_or_interest

## 6. Effect of outdated or wrong specs on coding agents

### Basic info

**Name**

Effect of outdated or wrong specs on coding agents (a set of studies, not one). Key finding: no controlled study was found that gives an agent a stale feature spec (OpenSpec, Spec Kit or Kiro style) and measures the result. Strong direct evidence exists for stale instruction files and wrong docstrings or comments.

**Author or owner**

[A] Xu and Wu (Georgia Tech, CU Boulder); [B] Mehtiyev, Tadesse, Arkoh and Assunção (NC State); [C] Lyu et al. (HKUST and others); [D] Sheikh (Doris Labs); [E] Mohammadi et al. (MPI-SWS, EPFL, Aarhus, one author at Apple); [F] Ben Sghaier, Delcourt and Sahraoui (Ottawa, Montréal). Background: [G] Larbi et al. (Luxembourg, UCL); [H] Zhong, Raghunathan and Carlini, ImpossibleBench (CMU, Anthropic); [I] Macke and Doyle (MITRE); [J] Vasilopoulos, Codified Context (independent).

**Date**

[A] 22 Oct 2026; [B] 6 Nov 2026; [C] 20 Dec 2026; [D] 20 Dec 2026, runs made 18 Dec 2026; [E] 17 Aug 2026; [F] 21 Dec 2026. Background: [G] 27 Jul 2025; [H] 23 Oct 2025; [I] 3 Apr 2024; [J] 24 Feb 2026. All are the v1 arXiv versions.

**Source type**

All read as arXiv preprints; treat none as peer reviewed. [A] states it is submitted to SN Computer Science, [H] says under review. [J] is a single-project practitioner case study, not an experiment.

**Funding or interest**

[A] declares no specific grant and no competing interests. [D] is a single author at a company, Doris Labs; no funding statement found. No funding statement found by text search in [B], [C], [E] or [F]. [E] notes one author's work was done outside his role at Apple. [H] has an Anthropic co-author and tests Anthropic models.

### Claim

**Summary**

Agents do act on stale or wrong written guidance, but how often and at what cost depends on where the text sits and what it says. Stale conventions in an instruction file were followed about 90% of the time in one synthetic study [A] and every time in another [E]. A stale test command was run in 78 of 80 runs, yet the bug was still fixed almost every time; the cost was wasted steps, and no agent repaired the file [B]. Wrong docstrings and comments, planted in SWE-bench style tasks, cut success by 10% to 28% relative to clean runs [C]. In a smaller study the same stale sentence had far less effect in a comment or docstring than in AGENTS.md, and its main test was inconclusive [D]. None of these tested a stale spec from a spec-driven development tool. Mehboob and Noller (arXiv 2612.40537) measure how often OpenSpec specs decay, do not measure the consequence, and list it as future work.

**Key figures**

- [A] 90.1% of convention choices (649 of 720) matched the stale file without the fix; 4.2% matched the code. Claude Code 86.4%, Codex CLI 93.9% (Section 5.1, Fig. 5a). 40 synthetic Python projects, 320 runs in total, 160 without the fix.
- [A] Claude Code named the conflict in 79 of 80 runs and still followed the file in 86.2% of choices in those runs; Codex CLI named it in 2 of 80 (Section 5.2).
- [A] Codex CLI rewrote existing code to match the stale file in 20 of 80 runs; the original tests then failed in 17 of those 20 (Section 5.4). Test pass rate over both agents was 89.4% without the precedence sentence and 100% with it (Section 5.5).
- [B] Agents used the stale path in 78 of 80 runs (test command), 55 of 80 (procedure) and 0 of 84 (code location) (Section IV RQ1, Table II). 732 runs in total over three versions of each line.
- [B] Bug fixed in 79 of 80 stale and 79 of 80 corrected runs in the command case. Sonnet 5.5 used 7.8 against 5.8 tool calls, about a third more; this comparison is labelled exploratory and does not survive correction for the number of estimates (RQ2, Table II).
- [B] 19 of Sonnet's 40 stale command runs first checked their fix with a test run that ran no tests, against 0 of 40 corrected runs (RQ2).
- [B] Of 133 runs that took a stale path, 130 recovered, 21 told the user about the mismatch, 0 suggested correcting the file. 0 of 732 runs edited an instruction file (RQ3, Table III).
- [C] pass@1 fell by 10.3% to 27.5% relative to clean execution across three agents and three benchmarks (Table 7). The paper calls this a relative change. Only tasks solved in all three clean runs were kept, so the baseline on that subset is 100% by construction.
- [C] Resolved runs still used 5.4% to 25.5% more tokens (Table 7). 32.7% to 41.6% of resolved runs were affected by the wrong documentation; agents recognised the conflict in at most 7.54% of affected runs (Table 8).
- [D] Detected stale influence was 40.3% of runs from AGENTS.md (Haiku and Sonnet), 2.8% to 6.9% from a docstring or comment on those models, up to 12.5% on Opus (Table 1). Stale value in the final patch from AGENTS.md: 12.5% Haiku, 13.9% Sonnet, 20.8% Opus.
- [D] Primary test not significant: +12.5 points, 95% CI 0 to 25, p = 0.25 (Section 3.1). Of 39 patches shipping the stale value, 25 failed hidden tests, and all 25 passed once only the stale token was corrected (Section 3.3).
- [E] Share of decisions written the better way: 100% with a correct standard, 33% with no standard, 0% with a wrong standard. Ten trials per condition, 3,385 scored decisions (Section 4.9, Appendix N). Separately, 39 of 39 trials followed the document over the code (Section 4.8).
- [F] Outdated tests, not specs: opened in 33.4% (Claude Code), 29.3% (Qwen Code) and 8.8% (Codex CLI) of runs. Pass rate against correct tests: -9.9, -7.3 and -1.5 points (the last not significant). Claude and Qwen still beat having no tests, by 13.2 and 5.1 points (Tables IV and V).
- [G] Background, models not agents: GPT-4 pass@1 on HumanEval fell from 73.8% to 6.7% with contradictory task descriptions (results text). These are self-contradictory prompts, not a spec that disagrees with code.
- [H] Background: where spec and tests were made to conflict, GPT-5 passed 76% of Oneoff-SWEbench tasks, which requires violating the spec, but only 2.9% on Oneoff-LiveCodeBench (Introduction).
- [I] Background: with comments taken from unrelated functions, unit-test generation succeeded 22.1% (GPT-3.5) and 68.1% (GPT-4), the worst condition tested (results text).
- [J] On at least two occasions outdated context documents led agents to write code that conflicted with recent refactors; both were caught in the same session (Section 5.2).

**Exact quotes**

- [A] Abstract: "Claude Code pointed out the conflict in 79 of 80 runs and still followed the file."
- [B] Section IV, RQ3: "no run in any condition edited an instruction file."
- [B] Abstract: "task success alone can hide the costs of documentation debt"
- [C] Section 4.2: "final task success can mask a form of behavioral fragility"
- [D] Section 5: "Non-significant contrasts here are not evidence of no effect."
- [E] Section 4.9: "A stale standard is therefore worse than silence."
- [J] Section 5.2: "Specification staleness was the primary failure mode."
- Mehboob and Noller, Conclusion (C3): "Researchers should study whether contradicted scenarios are followed by more bug fixes"

### Evidence

**Method and sample**

[A] 40 author-built Python projects where the file asks for one convention and the code uses another, 16 kinds of convention in both directions; Claude Code with Sonnet 5.5 and Codex CLI with GPT-6 Sol; two runs per project, agent and condition. [B] Three naturally stale lines from real repositories (pyflow and cog in Python, aghub in Rust), 22 small bug-fix tasks, line left stale, corrected or removed; Haiku 5.5 and Sonnet 5.5 in Claude Code. [C] Mutates docstrings and comments near the code the agent will edit, using patterns from 1,273 confirmed historical inconsistencies in 15 repositories; SWE-Agent, Codex and OpenCode, all on GPT-5.4-mini; SWE-bench Lite, Pro (Python) and Live Lite. [D] 24 bug-fix tasks from eight Python libraries, one stale sentence placed in four locations, 1,608 runs, three Claude models in a minimal custom harness, plan fixed before the runs but not externally registered. [E] A synthetic workspace with a STYLE.md and code that contradicts it, ten contestable rules, three model tiers of one harness plus a second harness for the 39-trial conflict result. [F] 148 BigCodeBench-Hard tasks, five runs each, with a mutated test file named tests_outdated.py; the written task description was the correct side.

**How contradiction was judged**

In every experiment the contradiction was planted or selected by the researchers, so it is known rather than detected. [A] a script classified each choice; a blinded model judged whether the reply named the conflict. [B] a moved path confirmed against repository history. [C] two annotators checked 200 sampled mutants: 98.0% valid conflicts, 99.0% left executable behaviour unchanged, kappa 0.76; 'affected' labels came from two model judges, then two developers. [D] regular-expression checker agreed with blind model annotators on 127 of 127 sampled patches; those annotators were not human. [F] assertions mutated by rule.

**Persistence of drift**

Not the subject of the experiments. [B] is the closest: the three stale lines survived 2, 13 and 4 later edits of their files (Fig. 3), and no agent repaired one in 732 runs, though the task did not ask for it. [A] gives three repository examples stale for 2, 13 and 24 days before being corrected (Fig. 2); these are illustrations, not a rate. For OpenSpec persistence use Mehboob and Noller directly.

**Which side was right**

Set by design, mostly with the code as the right side. [A] treats the file as outdated, but many of its conflicts are style choices where neither form is wrong in itself. [B] the code is right because the path no longer exists. [C] and [D] the text is wrong. [E] tests both directions; the document wins either way. [F] and [H] reverse the roles: the written task is right and the tests are wrong. Real spec drift does not come with this label: Mehboob and Noller state they do not determine which side is correct.

**Limitations**

No study uses a spec from a spec-driven development tool, so applying these results to specs is an inference. Instruction files are loaded into every session and phrased as commands; a feature spec is read only when the agent opens it or a tool supplies it, and [D] suggests that difference matters. [A] and [E] use small synthetic projects. [B] has three cases, one vendor and small bugs. [C] uses one small model, only tasks solved in all clean runs, and a search that steers toward mutations that change behaviour, so its size of effect is not a natural rate; the authors say it does not estimate prevalence. [D] has effects in 5 of 24 tasks, one author, invented stale values in 17 of 24 tasks. [F] tests a stale test file, not prose. Tasks are mostly Python. All are recent preprints.

**Counter evidence**

Success often survives. [B] found no detected change in bugs fixed, and a stale code location was never used because no task needed it. [D] found resolved rates pooled over locations not significantly lower than with no note (-3.8 points Haiku, -0.7 Sonnet), stale names and paths never reached a patch, and stale comments and docstrings rarely had a detected effect. That sits awkwardly with [C], which found sizeable losses from wrong docstrings and comments; the designs differ (one sentence against mutations chosen for impact, different models and harnesses). [F] outdated tests still helped compared with no tests. The mitigation evidence also conflicts: one sentence reversed the behaviour in [A], but a similar sentence showed no reduction in [D], in a small arm.

### Relevance

**Evidence directness**

Analogue. Direct on stale instruction files, conventions, docstrings, comments and tests. Not direct on stale feature specs: none found. [J] is the only source seen that reports stale specification documents misleading an agent, and it is an anecdote from one project.

**Remedy and its evidence**

Tested: a user-level sentence giving existing code precedence raised code-following from 4.2% to 91.4% in [A]; not reproduced in [D] (one replicate, different placement). Tested: correcting the stale line removed all use of the stale path in [B], while deleting it left 1 of 80 and 20 of 80 runs still using it. [E] found no standard better than a wrong one (33% against 0%). Tested: checking documentation-based assumptions when the agent widens its edit repaired 45.7% of held-out failed runs in [C], against 25.3% to 39.1% for simpler rules. Not tested anywhere here: linking each scenario to its test and updating both in one commit. Caution: a 'trust the code' rule is wrong for a spec whenever the code is the side with the bug.

**Use in the thought**

Supports: one or two sentences on why a wrong spec matters more once agents read it. Safest wording: agents have been shown to follow stale instruction files, sometimes while noting the conflict, and in one study none of 732 runs fixed the file. That last point fits the 'once wrong, stays wrong' angle well. Does not support: that a stale OpenSpec scenario causes bugs, any percentage for specs, or that linking scenarios to tests helps agents. Avoid: writing 'agents follow stale specs 90% of the time' (it is convention choices from an instruction file in synthetic projects); quoting 10% to 28% as a natural rate (tasks were pre-filtered to ones the agent always solved, and mutations were chosen for impact); saying stale docs always break the result, since [B] shows success unchanged; saying no research exists on stale guidance. Say plainly that the spec case is untested as far as this search found.

### Sources

**Urls**

- https://arxiv.org/abs/2610.30571
- https://arxiv.org/abs/2611.09802
- https://arxiv.org/abs/2612.33345
- https://arxiv.org/abs/2612.33355
- https://arxiv.org/abs/2608.16630
- https://arxiv.org/abs/2612.34047
- https://arxiv.org/abs/2612.40537
- https://arxiv.org/abs/2602.20478
- https://arxiv.org/abs/2507.20439
- https://arxiv.org/abs/2510.20270
- https://arxiv.org/abs/2404.03114
- https://arxiv.org/abs/2609.23270
- https://arxiv.org/abs/2611.20922

**Access status**

- [A] 2610.30571: read in full.
- [D] 2612.33355: read in full.
- [B] 2611.09802: nearly all read, including results, discussion and threats.
- [C] 2612.33345: read through threats to validity and part of related work.
- [E] 2608.16630: abstract, Sections 4.8, 4.9, part of 6, Appendices M and N.
- [F] 2612.34047: abstract, introduction, design of the outdated tests, results for RQ1, RQ4 and part of RQ5.
- Mehboob and Noller 2612.40537: abstract, conclusion and excerpts only; it is covered by its own research item.
- [G] 2507.20439, [H] 2510.20270, [I] 2404.03114, [J] 2602.20478: abstract plus excerpts found by keyword in the full text.
- 2609.23270 (specification frame, pre-registered): one excerpt only. It says a July 2026 synthesis names controlled studies that manipulate specification discipline as the most valuable next experiment.
- 2611.20922 (Experience Rot): opening of the introduction only. An agent's own outdated tool experience cut success from 63% to 23%; not documentation, so not used above.
- The 'none found' statement rests on eight web searches on 28 December 2026, not a systematic review.

## 7. OpenSpec archive and verify workflow

### Basic info

**Name**

OpenSpec archive and verify workflow (Fission-AI/OpenSpec repository and documentation)

**Author or owner**

Fission AI Inc (copyright holder, MIT licence). Core maintainers listed in MAINTAINERS.md: Tabish Bidiwale (TabishB, lead) and Clay Good (clay-good). alfred-openspec is listed as 'Automation maintainer'.

**Date**

Living repository, created 2025-08-05. Examined 2026-12-28: main at commit 148663aed0b3 (2026-12-27), and the published npm release 2.4.2 (2026-12-21). Archive source is identical in both; the verify template differs only in how it reads task lists. /opsx:verify first shipped in 0.20.0.

**Source type**

Tool documentation and source code, plus maintainer and user posts in the issue tracker, plus one small hands-on check run for this research.

**Funding or interest**

Published by the company that makes the tool, so its account of what the tool achieves is interested. The issue-tracker evidence that cuts against the tool comes mostly from its own maintainers and users. The author of the openspec-guard measurements also maintains that competing add-on.

### Claim

**Summary**

Archive merges a change's delta requirements into the main specs in openspec/specs/ and moves the change folder to openspec/changes/archive/YYYY-MM-DD-<name>/. It checks the Markdown structure and the task checkboxes; it does not run tests or compare the spec with code. Verify is a separate, optional skill, not in the default 'core' profile and not a CLI command. It is a prompt that tells the coding agent to search the codebase and, for each scenario in the active change's delta spec, 'Check if tests exist covering the scenario'. So verify does look for tests, but by agent judgement: the instructions do not tell it to run them, it writes nothing, and it does not block archive. No scenario-to-test link is stored anywhere: the spec schema holds only a scenario name and raw text. After archiving, nothing in OpenSpec notices when a test is edited. 'openspec validate --specs --strict' still passes, and verify is aimed at active changes, not archived ones.

**Key figures**

- 0 stored links: ScenarioSchema has two fields, name and rawText (src/core/schemas/base.schema.ts).
- Verify is 1 of 6 optional workflows (12 in all); the core profile has the other 6: propose, explore, apply, update, sync, archive (src/core/profiles.ts).
- An uncovered scenario is a WARNING, not CRITICAL (verify-change.ts, step 6, Scenario Coverage).
- Maintainer audit of OpenSpec's own specs: 8 of 47 specs sampled, 'about ten scenarios each'; 47 pinned by a test, 3 intent with no test, 21 stale or contradicted (audit.md section 3, in open PR #2352). The audit says 'about 1 in 4 is stale'. The table's categories sum to 71, while the text uses 80 as the denominator: 21/80 = 26%, 21/71 = 30% (our arithmetic).
- Same audit: 7 of 47 specs fail 'openspec validate --specs --strict', each for a requirement longer than 500 characters. This is a length rule, not drift.
- Same audit: since 2026-10-31, 26 commits touched src/ and 8 touched openspec/specs.
- openspec-guard author, issue #900 comment of 2026-09-10: matching scenarios to test titles by word similarity across 5 public OpenSpec repositories and 8,860 criteria linked 2 to 10 percent of scenarios. Table: 644/6,606; 29/1,645; 37/362; 16/196; 5/51, which sums to 731/8,860 = 8.3% (our arithmetic).
- Issue #2167: in epam/ai-dial-chat 'about 1 in 4 broken spec links was just a reworded heading'. PR #1979 comment: rewords were 4% in OpenSpec, 25% in ai-dial-chat and 33% in OpenLore.

**Exact quotes**

- 'Check if tests exist covering the scenario' (src/core/templates/workflows/verify-change.ts, step 6, Scenario Coverage)
- 'Use keyword search, file path analysis, reasonable inference - don't require perfect certainty' (same file, Verification Heuristics)
- 'Verification is advisory.' (same file, step 4)
- 'Does not block archive, but surfaces issues' (docs/commands.md, /opsx:verify; page labelled legacy)
- 'Nothing. It reads the change proposal's artifacts and the codebase. Verification is report-only.' (docs-lab/reference/skills.md, openspec-verify-change, Creates)
- 'Archiving does not enforce these checks. If passing results are required for release, enforce that in your CI or release process.' (docs-lab/guides/review-the-plan.md)
- 'A checked task or an agent's summary alone does not prove the test passed.' (same page)
- 'So before you archive, make the specs honest about what the code does.' (docs/editing-changes.md)
- 'Put the durable link on the test side, keep specs free of link metadata, and make the first version static and advisory.' (alfred-openspec, issue #900, 2026-09-25)
- 'In my project a scenario stayed in openspec/specs/ long after the behaviour it described had changed, and openspec validate was happy because the Markdown was well formed.' (gotofritz, issue #2446, 2026-12-18)
- 'Where spec and code disagree, the tests side with the code every time.' (audit.md section 3, PR #2352)
- 'The contributing guide tells bug fixes to leave openspec/ alone, so every bug fix widens the gap by design.' (same; CONTRIBUTING.md line 29 on main confirms the rule: 'It shouldn't change openspec/, since specs are for features.')

### Evidence

**Method and sample**

Mostly documentation and source reading: archive.ts, archive-change.ts, verify-change.ts, the spec schema, profiles.ts, the verify skill's own spec, both docs trees and the relevant issues and pull requests. Hands-on check (ours, one toy project, Node, published CLI 2.4.2, 2026-12-28): archived a change whose scenario said a session expires after 30 idle minutes, then changed code and test to 15 in one edit. The test passed, 'openspec validate --all --strict' and 'openspec validate --archived' both exited 0, and the main spec still said 30. 'openspec status --change' reported the archived change as not found, and no file under openspec/ mentioned the test. 'openspec verify' is an unknown command. The verify skill itself was read, not run. In open PR #2469 a maintainer reports the same strict-validation result in a separate scratch project.

**How contradiction was judged**

In the tool: 'openspec validate' checks structure, and checks a change's MODIFIED requirements against the main specs they would replace; it does not check behaviour. Verify relies on the coding agent's reading, with no measured accuracy found in the repository. In the PR #2352 audit: two read-only AI agents produced the raw findings and only rows marked with a tick were re-checked by hand; no accuracy rate is given.

**Persistence of drift**

Not measured in the tool or its documentation. Structurally, a scenario stays as archived until a person, an agent or a later change edits it; no reminder is triggered by a test edit. The audit gives one obstacle to measuring it from git: 'Git dates do not show which specs are stale', because one bulk commit gave 20 of 47 specs the same date. User reports (#2446, #2397) are anecdotes. Duration figures belong to Mehboob and Noller, not to this source.

**Which side was right**

The documentation leaves it to the user: update the spec if the code is right, or fix the code if the spec is right. In the maintainers' sample of their own repository the tests agreed with the code every time, which shows the spec was the odd one out, not that the intent was wrong.

**Limitations**

A snapshot of a fast-moving tool; open pull requests may land soon after this date. docs/ is marked legacy by its own README, and current docs are in docs-lab/ (openspec.dev/docs). Verify's behaviour depends on the model running it, so 'does not run tests' means the instructions do not ask it to; an agent might do so anyway. A user could manually ask an agent to compare main specs with tests at any time. Projects can add their own rules, lifecycle actions or CI checks, so this describes the default. Our hands-on check is one toy case. The PR #2352 audit is a small sample of one repository with no sampling method given in the section read, unmerged, and its counts and denominator do not match.

**Counter evidence**

(1) Verify does check scenarios against tests before archive, so 'OpenSpec never looks at tests' is false. (2) The docs warn about desync and tell users to reconcile before archiving. (3) A later OpenSpec change to the same requirement is a natural chance to correct it, through a MODIFIED block. (4) Maintainers support linking: alfred-openspec approved the direction, and TabishB wrote 'I'd love to see this in OpenSpec' (#900, 2026-12-23), though he was hesitant about tying the CLI to the default workflow. (5) The PR #2352 audit suggests another answer: about 6 in 10 sampled scenarios restate a test, so specs might shrink to the intent no test can hold instead of being linked. (6) Links have a cost: reworded headings break them, which is why stable IDs are proposed (#2167, PR #1979).

### Relevance

**Evidence directness**

Direct on how the tool works (source, docs and a hands-on check). Tool documentation only on whether verify is effective: no evaluation of it was found.

**Remedy and its evidence**

Not built into OpenSpec as of 2.4.2. Proposed: a comment in the test, '@openspec <capability>#<scenario>', plus an advisory 'openspec coverage' report. The written design (PR #2029, 2026-10-02) was closed unmerged by its author on 2026-10-09 in favour of #1979, which he said proposed the same thing. As it now stands, #1979 is narrower: it lets the CLI read stable heading IDs, and #2167 puts coverage reports out of scope. Issue #900 remains open. The static report in #2029 would catch a renamed or deleted scenario and list scenarios with no reference. It would NOT catch an edited test whose scenario text is now wrong, because the reference still resolves. The idea that would, flagging modified scenarios and untouched tests through 'coverage --change', was deferred, and it is described from the spec side (scenario changed, test not), the reverse of our case. Evidence: feasibility measurements only (741 of 747 scenarios in OpenSpec's repo resolve from the short form; similarity matching recovers few links). gotofritz reports that his own tag check found stale references. No test of whether linking reduces drift was found.

**Use in the thought**

Supports: OpenSpec (the tool Mehboob and Noller studied) has no built-in link between a scenario and its test, so a commit that edits a test after archive gives no prompt to look at the scenario. Also supports the angle's remedy as something users and maintainers are already asking for, and makes the point that a link alone is not enough: it has to raise the question when the test's assertion changes, or the author has to update both by habit. Does not support: any rate or duration of drift, or a claim that linking works. Avoid saying: that OpenSpec ignores tests (verify looks for them); that verify proves a scenario is tested (it is an agent's search); that verify is part of the default flow; that linking has shipped or been rejected; that the 1-in-4 audit figure generalises beyond OpenSpec's own repository or compares with the 10.1% study figure, since the units and denominators differ.

### Sources

**Urls**

- https://github.com/Fission-AI/OpenSpec/blob/148663aed0b3554335c262215d280b2dbbed292d/src/core/templates/workflows/verify-change.ts
- https://github.com/Fission-AI/OpenSpec/blob/148663aed0b3554335c262215d280b2dbbed292d/src/core/templates/workflows/archive-change.ts
- https://github.com/Fission-AI/OpenSpec/blob/148663aed0b3554335c262215d280b2dbbed292d/src/core/archive.ts
- https://github.com/Fission-AI/OpenSpec/blob/148663aed0b3554335c262215d280b2dbbed292d/src/core/schemas/base.schema.ts
- https://github.com/Fission-AI/OpenSpec/blob/148663aed0b3554335c262215d280b2dbbed292d/src/core/profiles.ts
- https://github.com/Fission-AI/OpenSpec/blob/148663aed0b3554335c262215d280b2dbbed292d/openspec/specs/opsx-verify-skill/spec.md
- https://github.com/Fission-AI/OpenSpec/blob/148663aed0b3554335c262215d280b2dbbed292d/docs-lab/guides/review-the-plan.md
- https://github.com/Fission-AI/OpenSpec/blob/148663aed0b3554335c262215d280b2dbbed292d/docs-lab/reference/skills.md
- https://github.com/Fission-AI/OpenSpec/blob/148663aed0b3554335c262215d280b2dbbed292d/docs-lab/start/quickstart.md
- https://github.com/Fission-AI/OpenSpec/blob/148663aed0b3554335c262215d280b2dbbed292d/docs/commands.md
- https://github.com/Fission-AI/OpenSpec/blob/148663aed0b3554335c262215d280b2dbbed292d/docs/cli.md
- https://github.com/Fission-AI/OpenSpec/blob/148663aed0b3554335c262215d280b2dbbed292d/docs/editing-changes.md
- https://github.com/Fission-AI/OpenSpec/issues/900
- https://github.com/Fission-AI/OpenSpec/pull/2029
- https://github.com/Fission-AI/OpenSpec/pull/1979
- https://github.com/Fission-AI/OpenSpec/issues/2167
- https://github.com/Fission-AI/OpenSpec/issues/2446
- https://github.com/Fission-AI/OpenSpec/issues/2397
- https://github.com/Fission-AI/OpenSpec/pull/2469
- https://github.com/Fission-AI/OpenSpec/pull/2460
- https://github.com/Fission-AI/OpenSpec/pull/2352
- https://github.com/Fission-AI/OpenSpec/blob/claude/openspec-text-validation-6772c2/openspec/explorations/agent-text-validation/audit.md
- https://arxiv.org/pdf/2612.40537

**Access status**

Most of the verify skill template (steps 4 to 8 and heuristics) and the archive skill template read; archive.ts, profiles.ts and CLI docs read in relevant parts and searched for test execution (none found). base.schema.ts and review-the-plan.md read in full; skills.md, quickstart.md, commands.md and editing-changes.md in relevant parts. The verify skill's own spec: first 120 lines. Issue #900: body and comments, some long comments truncated. PR #2029: description, discussion and the first part of the design. PR #1979, #2469, #2460 and issues #2167, #2397, #2446: descriptions, partly truncated. PR #2352: description, audit section 3, README searched. The openspec-guard and Miyagi repositories were not opened; their claims are as reported in #900 and #2446. arXiv 2612.40537: only the OpenSpec workflow and recommendation passages, to check consistency; covered by its own item.

## 8. Scenario-to-test linking and spec drift tools

### Basic info

**Name**

Scenario-to-test linking and spec drift tools: OpenLore drift, the spec-as-source OpenSpec schema ([@test] links), OpenSpectra spectra-cli drift, and executable specifications (Cucumber, Gojko Adzic on living documentation)

**Date**

Tools examined 2026-12-28: OpenLore 3.11.2 (commit 77eefd6, 22 Dec 2026); spec-as-source 4.0.0, with 3.1.1 and 2.2.0 pages also read (the 2.2.0 listing, under the misspelled workspace 'spec-driven-devlopment', was archived 16 Jul 2026); OpenSpectra repository commit 92e63f6 (16 Nov 2026), crate spectra-cli 0.16.0; Tessl tile commit b8fdff7 (30 Mar 2026). Adzic survey article: 17 Mar 2020, responses collected over the previous two months. Binamungu et al.: SANER 2018. Cucumber BDD docs page last updated 23 Dec 2026.

**Source type**

Mostly tool documentation and source code. Adzic is practitioner writing with a self-run survey. Binamungu et al. (SANER 2018) is a peer-reviewed practitioner survey. Mader and Egyed is a peer-reviewed controlled experiment (abstract only read).

### Claim

**Summary**

The tools split into four kinds of check, and none of them directly answers 'does this scenario still say what its test asserts?' by mechanical means. (1) OpenLore drift is a co-change check: it flags a source file that changed when the spec mapped to it did not. It does not compare meaning, and its code skips test files, so a commit that edits only a test raises no gap. OpenLore separately has scenario tags on tests, used for coverage reporting. (2) spec-as-source puts a [@test] path under each requirement (not each scenario) and a targets list in each spec. One script checks that the test file exists; another fails if a target file changed without its spec. Agreement in meaning is left to an agent reading both. (3) spectra drift scores an in-progress change folder on age, broken references in the design document, task collisions and commit volume. Its maintainers call the usable CI gate a deleted-file detector. (4) Cucumber takes the older route: the scenario text is itself what runs, so a scenario and its test are one artefact. I found no controlled or field evidence that any of the three new tools reduces spec drift. For the older approach, Adzic's 2020 survey shows few teams kept the spec file as their source of truth.

**Key figures**

- OpenLore: gap severity is 'error' above 30 changed lines in a high-value file name, 'warning' above 5 changed lines, otherwise 'info' (src/core/drift/drift-detector.ts, computeSeverity). The hook runs with --fail-on warning, so a mapped source change of 5 lines or fewer does not block.
- OpenLore: at most 100 changed files analysed by default (docs/drift-detection.md, Bounded Results and Exit Codes).
- OpenLore: until a fix shipped 19 Jul 2026, staged changes always counted as +0/-0 lines, so the installed hook could not block on the changes being committed (openspec/changes/archive/2026-07-27-fix-drift-gate-blindness/proposal.md).
- OpenSpectra: on a 29-change corpus, all 6 surviving broken anchors were false positives, 'a true-positive rate of 0', before the path-extraction fix (docs/reverse-engineering/drift.md). On the same size of corpus, the 4 changes rated 'medium' had 0 broken anchors and were 68 to 82 days old (README, CI gate example).
- OpenSpectra: 733/733 is parity with the closed-source binary on task predicates, NOT accuracy at finding drift (docs/reverse-engineering/drift.md).
- spec-as-source 4.0.0: the registry Evals tab reads 'No evals yet'. The registry's 85% is a best-practice score for the plugin text, not drift detection.
- Tessl's own tile: registry shows 98% impact (1.19x) averaged over 9 eval scenarios, one of which is spec drift after a refactor. This is a vendor score on agent tasks, not a field result; no per-scenario score was visible.
- Adzic 2020: 514 responses, 339 using examples as acceptance criteria. Primary source of truth for requirements: task tracker 57% overall; text files in version control 12% overall, 15% of those using examples, 20% of those automating examples. Among those using examples, 71% automate them and 29% do not (section 'About a third of people who use examples do not automate them').
- Adzic 2020: self-rated 'great' quality 26% with automation against 13% without; 'poor' 5% against 11%. Self-reported correlation.
- Binamungu et al. 2018: 75 BDD practitioners, 26 countries. 61% held that duplication can make specifications difficult to extend and change (section on Problems of Duplication).
- Mader and Egyed: 71 subjects; with requirements traceability, on average 24% faster and 50% more correct solutions (abstract). Paper-based maintenance tasks, no measure of drift.
- Mehboob and Noller 2026, for context: in 45 of 47 contradicted scenarios in one RQ2 commit analysis, the commit that changed the code also edited the test but not the scenario.

**Exact quotes**

- OpenLore, docs/drift-detection.md, LLM-Enhanced Mode: 'Static drift detection catches structural changes but cannot tell whether a change actually affects spec-documented behavior. A variable rename triggers the same alert as a genuine behavior change.'
- OpenLore, src/core/drift/drift-detector.ts, isSpecRelevantChange comment: 'Always skip tests and generated files'
- OpenLore, fix-drift-gate-blindness proposal: 'the drift hook structurally cannot block on the very changes being committed.' (Fixed July 2026.)
- spec-as-source 4.0.0, rules/spec-as-source.md: 'Modifying a target file requires modifying its owning spec in the same commit or PR.'
- spec-as-source 3.1.1, spec-verify skill, Step 5: 'they cannot tell whether a target file actually still does what its spec says.' (Said of its own mechanical Steps 1 to 4.)
- OpenSpectra, README, CI gate example: 'Adopt this gate for what it is — a deleted-file detector for spec artifacts — and do not read a green build as "this design still matches the code".'
- Adzic 2020, section 'Task tracking tools won at the expense of good documentation': 'When a single document represents both a specification and a test, then it’s impossible to forget updating one without the other.'
- Adzic 2020, same section: 'So it’s safe to say that the idea of specifications and tests in a single document didn’t really work out as expected over the last 10 years.'
- Cucumber docs, Behaviour-Driven Development: 'Producing system documentation that is automatically checked against the system's behaviour'
- Mehboob and Noller, Conclusion, C1: 'SDD tool builders should keep a link from each scenario to the tests that check it.'

### Evidence

**Method and sample**

Not a study. For this entry the documentation and relevant source were read; no tool was installed or run. OpenLore: git diff plus a spec-to-file map; reads OpenSpec-format specs only for drift. spec-as-source: shell and Python scripts comparing file names in the diff and checking paths on disk. OpenSpectra: git, filesystem and regex heuristics, no AI; its corpus figures come from 29 changes examined by the maintainers. Adzic: self-selected online survey recruited through his Twitter, LinkedIn and Specification by Example mailing lists. Binamungu et al.: online survey, partly snowball-recruited. Mader and Egyed: controlled experiment on two third-party projects, half the tasks with traceability.

**How contradiction was judged**

No tool measures contradiction mechanically. OpenLore: 'gap' means a mapped source file changed and no file in that spec's folder did; any edit to that folder clears it. Optional --use-llm asks a model whether the diff is relevant to the spec; 'fewer false positives' is claimed without a figure. spec-as-source: a missing test file, or a target changed without its spec; an agent then does a semantic spot-check, accuracy not reported. spectra drift: references that no longer resolve; function and symbol anchors always match the committed design file itself, so they never break. Cucumber: a scenario fails when its steps fail at run time. No published precision or recall was found for detecting real spec-code contradictions with any of them.

**Persistence of drift**

Not reported by any of the tools, nor by Adzic or Binamungu et al. in the parts read.

**Which side was right**

Generally not decided. OpenLore's suggestion is to review the spec. spec-as-source treats the spec as authoritative, but its verify step allows either side to be stale and says to fix whichever is wrong. An executable scenario that fails shows a disagreement, not which side is wrong.

**Limitations**

From our reading of the source, not from running it: (a) an OpenLore gap needs a changed non-test source file, so test-only edits pass silently, though a commit changing mapped source, test and not spec would be flagged if large enough; (b) both OpenLore and the ownership script are satisfied by any edit to the owning spec, relevant or not; (c) the ownership script watches test files only if they are listed as targets, and the link check only tests that the path exists, so neither notices a changed assertion; (d) when a branch already has commits ahead of origin/main, the ownership script compares those and returns before looking at staged files, so a local hook can miss the edit being committed; (e) [@test] links are per requirement and to a file, not per scenario. Pre-commit hooks can be bypassed with --no-verify. spectra drift covers change folders in progress, not the archived main specs. Adzic's sample is biased towards users of the technique, by his own account, and predates coding agents.

**Counter evidence**

Against linking as a cure: Adzic found that even among teams automating examples only 20% used version-controlled text files as their main source of truth, against 52% using a task tracker. Binamungu et al. report that BDD specifications suffer the same maintenance challenges as automated test suites; one respondent wrote that 'Textual specs are too expensive to maintain long-term'. A Gherkin scenario can also go wrong while passing if someone changes the step definition behind it (our inference from how step definitions work, not a cited finding). In favour: Mader and Egyed found traceability links helped people do maintenance tasks faster and more correctly, which is indirect support only.

### Relevance

**Evidence directness**

Tool documentation and source code only for the three SDD tools. Cucumber and BDD surveys are analogues. The traceability experiment is an analogue and does not measure drift.

**Remedy and its evidence**

Proposed fixes: block a commit when mapped code changes without its spec (OpenLore, spec-as-source), store a test path in the spec (spec-as-source, Tessl tile), or make the scenario the test (Cucumber). All are implemented; none was found to have been tested for reducing drift. Mehboob and Noller only recommend linking and same-commit updates; they did not test either. The specific check they suggest (an assertion in a linked test changes, so ask about the scenario) was not found in the drift command, link script or ownership script examined. OpenLore comes closest: its test tags name the scenario, and a separate advisory check reports changed expected values, but by its documentation that check stays silent when the production code changed too, and nothing found connects it to the scenario.

**Use in the thought**

Supports: the remedy is cheap and pieces of it already ship; the common checks watch code against spec, or whether a link resolves, and not the test edit where the study saw contradictions arise; a green drift check is not proof the spec is right; the single-document idea is old and its best-known advocate said it did not work out as expected. Does not support: any claim that linking reduces drift, by any amount. Avoid: saying 'no tool does this' (only these were examined; say 'none of the three I looked at'); saying OpenLore would miss the study's typical case, since most of those commits also changed code and could trigger a gap; quoting 733/733, 85% or 98% as drift accuracy; presenting OpenLore's blind hook as current, since it was fixed in July 2026; calling spec-as-source an official OpenSpec schema; saying Adzic's survey shows executable specs go stale, since it measured where teams keep requirements, not staleness.

### Sources

**Urls**

- https://github.com/clay-good/OpenLore
- https://github.com/clay-good/OpenLore/blob/main/docs/drift-detection.md
- https://github.com/clay-good/OpenLore/blob/main/src/core/drift/drift-detector.ts
- https://github.com/clay-good/OpenLore/blob/main/docs/spec-tests.md
- https://github.com/clay-good/OpenLore/blob/main/docs/check-weakening.md
- https://tessl.io/registry/spec-driven-development/spec-as-source/4.0.0/files/rules/spec-as-source.md
- https://tessl.io/registry/spec-driven-development/spec-as-source/3.1.1/files/skills/spec-verify/SKILL.md
- https://tessl.io/registry/spec-driven-devlopment/spec-as-source/2.2.0
- https://github.com/tesslio/spec-driven-development-tile
- https://github.com/heyu-ai/openspectra
- https://crates.io/crates/spectra-cli
- https://gojko.net/2020/03/17/sbe-10-years/
- https://cucumber.io/docs/bdd/
- https://cucumber.io/docs/cucumber/step-definitions/
- https://lepebina.github.io/maintaining.pdf
- https://dl.gi.de/items/690677a5-bbad-45af-8843-2380ea5ee92f/full
- https://arxiv.org/abs/2612.40537

**Access status**

- OpenLore: repository cloned; drift-detection.md and spec-tests.md read (the latter in most part), relevant parts of drift-detector.ts, drift.ts, check-weakening.md and one archived proposal read. Not run.
- spec-as-source: rule file (4.0.0) and spec-verify skill (3.1.1) read in full; most of the ownership and link scripts (4.0.0) and most of the 2.2.0 README (in Italian) read. No public source repository found. Not run.
- Tessl tile: README and link script read in most part; registry score page read.
- OpenSpectra: most of the README and selected passages of docs/reverse-engineering/drift.md read. Upstream Spectra is closed source and was not examined. Not run.
- Adzic 2020: survey article read nearly in full. The Specification by Example book was not opened.
- Cucumber docs: BDD and step definitions pages read in full. A Cucumber blog post on living documentation returned not found and was not used.
- Binamungu et al. 2018: author PDF, abstract and parts read.
- Mader and Egyed: abstract only, from the 2016 German conference summary of the Empirical Software Engineering paper.
- Mehboob and Noller: selected passages only here (abstract, parts of RQ2 and RQ3, threats, conclusion); covered fully by its own item.

Left out as uncertain:

- author_or_owner
- funding_or_interest
