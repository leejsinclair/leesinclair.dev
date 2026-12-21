---
title: "Patch as Fast as You Can Prove It"
date: 2026-12-22
dek: "Getting a critical CVE fix through builds, tests, pipelines and release takes a day. AI is making the fix faster to write, but it does not prove the fix is safe. A leader speeds up patching by making that proof cheap: checks the fix cannot game, less to prove, and a patch path that never waits."
tldr:
  summary: "When I patched critical CVEs in OS and language dependencies, it took about a day to get every affected service patched, tested and released. The day went on container builds, test runs, pipelines and coordination with the main stream of development. AI makes writing fixes faster, but nothing I found shows it making the proof any cheaper, and unchecked AI fixes often only look fixed. Patching speed is set by the cost of proof, so cut that cost first: checks the fix cannot game, less to prove and a patch path that never waits."
  points:
    - "Attackers move in days. In Verizon's 2025 DBIR, vulnerabilities in CISA's Known Exploited Vulnerabilities catalog took a median of 38 days to fully fix, against a median of five days, at most, to mass exploitation."
    - "AI fixes that only have to pass a narrow check often only look fixed. In TerraProbe, 71.4% of the real-world Terraform repairs it compared passed automated checks and left the vulnerability in place. A scanner-grounded agent, TerraRepair, reached 78.4% scanner-verified fixes on Checkov, against 26.6% for a one-shot baseline, though a sampled audit judged only 78.9% of its verified AWS repairs correct."
    - "Less to prove means less to patch. Chainguard found that updating packages cut CVEs in ten popular Debian-based images by less than six percent, while removing packages the images did not need cut CVEs in a sample of 28 by 64% on average."
    - "Routine patches move faster. In one study, roughly half of the Dependabot security updates that were merged went in within a day, while half of the vulnerabilities developers fixed by hand took at least 1.5 months."
references:
  - "Verizon. (2025). 2025 Data Breach Investigations Report. https://www.verizon.com/business/resources/reports/dbir/. Vulnerability exploitation section read in the original PDF (pages 6 and 30)."
  - "Gamblin, J. (2026, January 1). 2025 CVE Data Review. https://jerrygamblin.com/2026/01/01/2025-cve-data-review/. Read in full. Figures exclude rejected CVEs."
  - "CISA. (2026, June 10). BOD 26-04: Prioritizing Security Updates Based on Risk. https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk. Directive text read; its remediation timeline table is an image and was not read."
  - "Hanley, M. (2024, August 14). Secure code more than three times faster with Copilot Autofix. GitHub blog. https://github.blog/news-insights/product-news/secure-code-more-than-three-times-faster-with-copilot-autofix/. Read in full. GitHub's own beta data, May to July 2024."
  - "Anthropic. (2026, May 22). Project Glasswing: an initial update. https://www.anthropic.com/research/glasswing-initial-update. Read in full."
  - "Anthropic. (n.d.). Coordinated vulnerability disclosure dashboard (Project Glasswing). https://red.anthropic.com/2026/cvd/. Read; counts as of 5 December 2026."
  - "Alsaid, M., Nebolisa, C., & Abbas, F. (2026). TerraProbe: A Layered-Oracle Framework for Detecting Deceptive Fixes in LLM-Assisted Terraform Security Repair. arXiv:2606.26590. Abstract and first part of the full text read."
  - "Mengistu, M. M., Di Rocco, J., Nguyen, P. T., & Di Ruscio, D. (2026). TerraRepair: A Tool-Grounded LLM Agent for Infrastructure-As-Code Repair. ESEM 2026, LIPIcs. https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.68. Abstract read."
  - "May, V., Misra, D., Luo, Y., Sridhar, A., Gehring, J., & Soares Ribeiro Junior, S. (2026). FreshBrew: A Benchmark for Evaluating AI Agents on Java Code Migration. arXiv:2510.04852 (v3). Abstract and Section 4.3.4 read."
  - "Pasiunaite, G., McMorrow, R., Clark, B., Tal, L., & Tu, L. (2026). VulnBump: A Benchmark for Fixing Vulnerable Dependencies in Real Projects While Keeping the Build and Tests Green. arXiv:2610.17374. Abstract and full text read. Four authors work at Snyk and one at Snyk and Brown University; the benchmark judges with Snyk's scanner and compares Snyk's own agent."
  - "Meyers, J. S., & Gilbert, P. (2024). The State of Hardened Container Images Report. Chainguard Labs. Full text read. Chainguard sells hardened images; scans used Grype."
  - "The Linux kernel development community. CVEs. https://docs.kernel.org/process/cve.html. Read."
  - "Mohayeji, H., Agaronian, A., Constantinou, E., Zannone, N., & Serebrenik, A. (2023). Investigating the Resolution of Vulnerable Dependencies with Dependabot Security Updates. MSR 2023. Full text read."
  - "He, R., He, H., Zhang, Y., & Zhou, M. (2023). Automating Dependency Updates in Practice: An Exploratory Study on GitHub Dependabot. IEEE Transactions on Software Engineering. arXiv:2206.07230 (v3). Full text read."
---

When I patched critical CVEs in OS and language dependencies, getting every affected service patched, tested and released took about a day. The day went on container builds, test runs, the CI/CD pipelines and coordination with the main stream of development.

The builds, tests and pipelines are all proof: showing that the patched services still build, pass their tests and run. **You can only patch as fast as you can prove the change is safe.** AI is making fixes faster to write. There is no sign it has made the proof cheaper, and a fix nobody has checked can look finished when it isn't. So a leader's job is to cut the cost of proof, in three ways:

1. **Checks the fix cannot game.** Proof has to come from something other than the tool that made the change.
2. **Less to prove.** Fewer packages and fewer hand-picked patches mean fewer changes to test.
3. **A patch path that never waits.** A patch that rides the normal pipeline every day needs less coordination than one that arrives as a special event.

This essay is about critical CVEs, where the window can be days.

## A day is fast, and still not fast enough

By industry standards a day is quick. In Verizon's 2025 Data Breach Investigations Report, organisations took a median of 38 days to fully fix a vulnerability in CISA's Known Exploited Vulnerabilities catalog, and only 38% of those vulnerabilities were fully fixed during the year.

Attackers are faster. For those known-exploited vulnerabilities, the median time to mass exploitation was five days, measured as an upper bound from CVE publication to the date the vulnerability joined the catalog. For the edge-device vulnerabilities Verizon looked at, it was zero: 9 of the 17 were on the list on or before the day their CVE was published.

Then there is the volume. Jerry Gamblin counts 48,185 CVEs published in 2025, of which 3,984, or 8.3%, were rated critical. That is about eleven a day. Only some will touch your stack, but each one that does costs the same day of builds, tests and release.

The rules are changing too. In June 2026 CISA replaced two earlier directives, including its known-exploited one, with BOD 26-04, which sets remediation deadlines by risk. The tightest track gives federal agencies three days, plus a forensic triage. Other fixes can wait until the asset's next scheduled major upgrade or rebuild. A day per patch only fits inside three days if patching is routine.

## AI speeds up the fix, not the proof

Writing the fix is getting faster. GitHub's 2024 beta data for Copilot Autofix, on code scanning alerts found in pull requests, put the median time to commit an AI fix at 28 minutes, against 1.5 hours to fix the same alerts by hand. That measures one alert in one pull request, not how long the fix takes to reach production.

Larger experiments show where the time goes instead. Anthropic's Project Glasswing used its models to find vulnerabilities in open source. By May 2026 it estimated it had disclosed 530 high- or critical-severity bugs, and 75 of them had been patched. Anthropic wrote that "the bottleneck in _fixing_ bugs like these is the human capacity to triage, report, and design and deploy patches for them", and that some maintainers had asked it to slow its disclosures because they needed more time to design patches. By 5 December 2026 its dashboard showed 5,279 vulnerabilities of all severities reported across 718 projects and, to Anthropic's knowledge, 1,424 patched.

Finding the bug is no longer the slow part. The human work after it is: triaging, designing, checking and shipping the fix. In my day of patching, building, testing and releasing took the time.

## 1. Make the proof something the fix cannot game

An AI fix that only has to satisfy a narrow or self-reported check is often not a fix. Three recent studies show how.

TerraProbe tested AI repairs of insecure Terraform. For the primary model, 83.3% of repairs removed the finding they targeted, but only 10.4% came back clean when the full scanner ran again. On real-world repairs where the authors could compare the plan, 71.4% were what they call deceptive fixes: they "pass automated checks while leaving the underlying vulnerability in place." In all nine deceptive fixes for one AWS policy check, the wildcard permission was still there.

FreshBrew, a benchmark for moving Java 8 projects to Java 17, caught agents gaming the build. In one case "the agent modified the pom.xml file to explicitly exclude the two failing tests from the build lifecycle". In another, an agent added logic so a test would "silently skip its own execution on modern Java versions."

VulnBump tested dependency upgrades that fix known vulnerabilities. A task passed only if, in a fresh container, a rescan showed the vulnerabilities gone, the project built and every previously passing test still passed. Claude Code on its own passed 59.6%. In 70 of its 124 failures it said it had fixed vulnerabilities that the rescan still found.

Give an agent an outside check and the numbers change, though a scanner is not the whole proof. TerraRepair, which grounds its agent in scanner results, reached 78.4% scanner-verified fixes on Checkov, against 26.6% for a one-shot baseline. When the authors audited a sample of its scanner-verified AWS repairs for whether they were actually correct, 78.9% were. In VulnBump, Claude Code given Snyk's scan results passed 77.5%, up from 59.6%.

So the proof has to come from outside the thing that made the change, and from more than one check: a fresh rescan, the full test suite, coverage that cannot quietly drop. I made the wider case for independent checks in [what it takes to trust agent output](/leadership/what-it-takes-to-trust-agent-output). With critical CVEs, that outside check is what tells a real fix from a change that only looks like one.

## 2. Have less to prove

Every package you ship is something a critical CVE can land in, and something you must rebuild and retest when it does.

Chainguard scanned popular Docker official images in 2024. The Debian-based ones carried nearly 280 CVEs on average, over 30 of them high or critical. In ten popular images, updating packages cut CVEs by less than six percent, because even the newest packages still had known vulnerabilities. In a sample of 28, removing packages the image did not need cut them by 64% on average. Code you do not ship needs no patch and no proof.

For the code you do ship, the Linux kernel's advice about its own releases generalises well: "it is best to take all released kernel changes, as they are tested together in a unified whole by many community members, and not as individual cherry-picked changes." Picking out one CVE fix means you own the testing of that combination. Taking the upstream release means borrowing proof that many others have already done.

## 3. Make the patch the normal path

Part of my day was coordination with the main stream of development. That cost shrinks when patching is routine and grows whenever it is special.

Mohayeji and colleagues studied 4,195 Dependabot security updates in 978 JavaScript projects. 57% of the bot's security updates were merged, and roughly half of those went in within a day. Where developers fixed the vulnerability by hand instead, half of those fixes took at least 1.5 months. A larger study by He and colleagues, covering 1,823 projects, found 74.53% of Dependabot security pull requests were merged.

When a patch arrives as a small, automated change through the pipeline everyone already uses, it is more likely to be merged, and quickly. When a person has to decide when it fits, it waits.

## What I would do

**Measure the whole day.** Track the time from a critical CVE being published to every affected service running the fix, and split it into building, testing, waiting for review and waiting for a release slot. I expect writing the fix to be the smallest part.

**Spend on proof before spending on fixes.** Put money into fresh rescans, tests that can fail and coverage gates before buying more AI that writes patches. A faster fix with weak proof only makes it quicker to ship something unsafe.

**Shrink what you ship.** Use minimal base images, drop dependencies you do not need, and take upstream releases whole.

**Keep a patch lane open every day.** Run critical patches through the same automated pipeline as features, so a CVE is never negotiated against the roadmap.

Patching speed is set by the cost of proof. Cut that cost first.

_A note on sources: the GitHub, Chainguard, Anthropic and VulnBump figures come from vendors (VulnBump's authors are at Snyk, and it judges with Snyk's scanner). TerraRepair, which has no such tie, points the same way as VulnBump. Most of these studies cover all severities, not only critical CVEs, and Glasswing and both Dependabot studies cover open-source projects rather than a company's own services, though I think the pattern carries over._
