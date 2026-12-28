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
