---
article_id: 9c03dfa6d00f2c18f25a
source_content_hash: ab94bb109dfbbe7d01099562f47468eccd634f3b90e4cbf680d000d50aa43360
source_summary_hash: 741392a7fa70c8bc3f5ed3d6ee28419d5db617e9b7a3abde8c91a7609c5b367d
generated_at: '2026-11-13T15:27:02+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we decided to take steps to implement the ASL-3 Standard in anticipation
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: 996a0d7eaaa1988f884051f9e64751084da4caff82a11b790c087379c58076e6
---

# Anthropic ASL-3 Deployment and Security Standards Implementation Report

Anthropic describes implementing AI Safety Level 3 (ASL-3) deployment and security standards under its Responsible Scaling Policy (RSP): because Claude Opus 4 substantially outperformed Claude Sonnet 3.7 on CBRN-related proxy evaluations and external red teams reported qualitatively different performance, the company could not rule out its reaching the ASL-3 threshold and activated these protections for the first time as a precaution, without determining that the model actually required them. Deployment safeguards center on real-time Constitutional Classifiers that monitor inputs and outputs and block narrowly defined harmful information associated with threat models such as biological weapons, supplemented by offline monitoring, a HackerOne bounty program, threat intelligence, rapid response based on jailbreak proliferation, and trusted-user access controls; more than 100 controls against model-weight theft include outbound bandwidth restrictions, two-person authorization using physical security keys and second-party approval, endpoint binary allowlists, and cryptographically signed change management, covering threats such as hacktivists and criminal organizations but explicitly excluding targeted nation-state attackers and advanced insiders. The report includes the full ASL-2 and ASL-3 standards, acknowledges that initial implementation will be imperfect, and says protections will evolve with experience and may later be modified or disabled.

## Practical use

The report shows how a frontier-model company implements safety tiers under an RSP-style framework, including classifier defenses, jailbreak bounties, and rapid patching procedures. Its model-weight security controls and threat-modeling approach provide a reference for enterprise security and AI governance practitioners.

## Evidence and limitations

This is Anthropic's own account, with deployment effectiveness supported mainly by internal red-teaming and bounty results, which have already identified a small number of potentially effective jailbreaks; the security standard explicitly excludes APT-level and targeted nation-state attacks. Capability evaluations are time-consuming and uncertain, and whether the model actually requires ASL-3 remains under assessment.

[Source](https://www-cdn.anthropic.com/807c59454757214bfd37592d6e048079cd7a7728.pdf)
