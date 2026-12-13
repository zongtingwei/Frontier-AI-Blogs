---
article_id: 21e96d4f9b19988eb59b
source_content_hash: 976ce86d1df99c46083553a596b19544ff10d86a81137016d29cfa2f63fb3c79
source_summary_hash: e965c574c70c7d86c99be7b6fbe2d318aadb41e269b4eb86b2dfad3c90ade3aa
generated_at: '2026-12-13T12:41:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 832 accounts associated with malicious cyber activity over the course
  of one year
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:15+00:00'
  input_hash: 48258915fa1d4a98e6d757984b0e018fb1e6f5da0a08e15e4f0107cee395ceff
---

# Mapping AI-enabled cyber threats: Insights from the LLM ATT&CK Navigator

Anthropic mapped 13,873 behavioral observations from 832 malicious accounts banned for violating usage policies between March 2025 and March 2026 onto MITRE ATT&CK (V18), covering all 14 tactics and 482 sub-techniques, and proposed an ARiES risk score (0–100). The share of medium-to-high-risk actors rose from 33% to 56% over six months; the most common uses were malware development (T1587, 69%) and detection evasion, while operational-stage techniques like lateral movement were rarer but strongly associated with the highest risk scores. Using the GTG-1002 espionage operation as an example, the post argues that what distinguishes the highest-risk actors is not the number of techniques but autonomous orchestration scaffolding built with Claude Code and MCP servers, a behavior the current ATT&CK framework does not yet cover.

## Practical use

Security teams can use the ARiES three-dimension scoring approach (threat, vulnerability, impact) and findings such as 'lateral movement signals high risk' to assess AI-enabled threat actors; the interactive Navigator supports threat intelligence mapping and detection rule design, and the report fuels discussion on adding autonomous orchestration categories to ATT&CK.

## Evidence and limitations

Data come solely from Anthropic's internal summaries of accounts banned on its own platform and are anonymized, so they cannot be independently verified; the sample is a subset of banned accounts and does not represent all misuse. Risk scores, technique-complexity correlations (r=0.28, 0.27), and risk-share changes are Anthropic's self-reported results from its own methodology; inferences about attack trends are observational and confounded by factors like changes in detection capability.

[Source](https://www.anthropic.com/research/attack-navigator)
