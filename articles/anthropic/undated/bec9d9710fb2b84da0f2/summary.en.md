---
article_id: bec9d9710fb2b84da0f2
source_content_hash: 4ffa5d5bdddcfa840de377862b87670084a4aeba6d9fc90f70c1e0a60784b5b5
source_summary_hash: 4fc9fecdfb0bd74d81d538f1506362021f01f24f1d7c9c6065558ce5eef981fb
generated_at: '2026-11-13T15:29:55+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: finding universal jailbreaks requires substantial effort from skilled
  red teamers
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: 804ac14c88bed6cf94ef517b82961303b4f2b138af6c51b3290654dfc448fe52
---

# AI Safety Level 3 Deployment Safeguards Report: Measures and Evidence on CBRN Misuse Prevention

Anthropic's redacted May 2025 report argues that its safeguards meet ASL-3 deployment requirements under the Responsible Scaling Policy by identifying major pathways through which AI could help individuals acquire, produce, or deploy chemical, biological, radiological, or nuclear weapons and placing substantial barriers along them; its threat model centers on actors making dozens of sustained queries over weeks or months, especially through highly effective universal jailbreaks, and its safeguards combine real-time Constitutional Classifiers on inputs and outputs, stronger offline monitoring classifiers, manually reviewed access for trusted users, $1,500–$26,000 bounties, third-party threat intelligence, and rapid response. In a public red-team challenge against early classifiers, only four of 339 participants who passed the first question completed all eight harmful questions, taking approximately 50 hours on average, and jailbreak-derived information generally scored below unprotected-model information, suggesting that jailbreaks often reduce capability; automated evaluations of prerelease candidate classifiers blocked 99.7% of biology prompts transformed with known jailbreaks and 98.3% on an external bounty test set, versus 93.1% for the previous system. Training on proliferated jailbreak examples reduced attack success from 11% to 0.53%, a 20-fold reduction, with new classifiers built in 30–40 minutes, although GPQA-bio false positives rose from 17.9% to 21.5%; Appendix C's uplift trial found no statistically significant performance difference between participants using a protected model with known jailbreaks and internet-only controls, both significantly below the unprotected-model group, while the report considers seven threat variants, judges most unlikely, and commits to reassessing safeguard adequacy at least annually.

## Practical use

The report details a deployment-safety architecture combining real-time and offline classifiers, access controls, bounties, threat intelligence, and rapid response, alongside empirical methods for assessing it. It can inform operational definitions of RSP-style safety standards and red-team evaluation designs, including classifier coverage, robustness, and human uplift trials.

## Evidence and limitations

Red-team results concern early classifiers rather than the smaller production classifiers targeting lower false-positive rates, so actual robustness may differ; jailbreak difficulty depends on query content, attack and defense effectiveness evolves, and blocking rates such as 64.6% on WMDP and 72.3% on VCT do not establish complete coverage because those datasets lack queries directly relevant to the threat model. The uplift trial is preliminary, with only eight participants per group, capability degradation from one jailbreak cannot be generalized to all jailbreaks, some threat-model details remain internal in this redacted report, and the safety objective is interpreted qualitatively rather than quantitatively, with weaker protection against threats requiring only a little guidance to cause harm.

[Source](https://www-cdn.anthropic.com/dc4cb293c77da3ca5e3398bdeef75ee17b42b73f.pdf)
