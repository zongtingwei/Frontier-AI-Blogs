# Anthropic ASL-3 Deployment and Security Standards Implementation Report

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/df89550474a3c9870c27724bf9ee95e7e35e0e5cafb4fe843ffd8410c9cdc124.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-05-01

Anthropic describes implementing AI Safety Level 3 (ASL-3) deployment and security standards under its Responsible Scaling Policy (RSP): because Claude Opus 4 substantially outperformed Claude Sonnet 3.7 on CBRN-related proxy evaluations and external red teams reported qualitatively different performance, the company could not rule out its reaching the ASL-3 threshold and activated these protections for the first time as a precaution, without determining that the model actually required them. Deployment safeguards center on real-time Constitutional Classifiers that monitor inputs and outputs and block narrowly defined harmful information associated with threat models such as biological weapons, supplemented by offline monitoring, a HackerOne bounty program, threat intelligence, rapid response based on jailbreak proliferation, and trusted-user access controls; more than 100 controls against model-weight theft include outbound bandwidth restrictions, two-person authorization using physical security keys and second-party approval, endpoint binary allowlists, and cryptographically signed change management, covering threats such as hacktivists and criminal organizations but explicitly excluding targeted nation-state attackers and advanced insiders. The report includes the full ASL-2 and ASL-3 standards, acknowledges that initial implementation will be imperfect, and says protections will evolve with experience and may later be modified or disabled.

## Practical use

The report shows how a frontier-model company implements safety tiers under an RSP-style framework, including classifier defenses, jailbreak bounties, and rapid patching procedures. Its model-weight security controls and threat-modeling approach provide a reference for enterprise security and AI governance practitioners.

## Evidence and limitations

This is Anthropic's own account, with deployment effectiveness supported mainly by internal red-teaming and bounty results, which have already identified a small number of potentially effective jailbreaks; the security standard explicitly excludes APT-level and targeted nation-state attacks. Capability evaluations are time-consuming and uncertain, and whether the model actually requires ASL-3 remains under assessment.

[Source](https://www-cdn.anthropic.com/807c59454757214bfd37592d6e048079cd7a7728.pdf)
