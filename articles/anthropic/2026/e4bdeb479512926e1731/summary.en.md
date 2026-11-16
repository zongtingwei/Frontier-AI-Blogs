---
article_id: e4bdeb479512926e1731
source_content_hash: b43443de761e1f51dd246c8bd135d9e6adf3167a00edd5d1833a09262be48e6d
source_summary_hash: b37566a4769b1d51085d71ce695f0d37d7a094ae0be55fcbabba13c7c4614c10
generated_at: '2026-11-16T06:35:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The sandbox worked perfectly, and yet the data was exfiltrated.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:38:00+00:00'
  input_hash: ac33f8e87cd2f218cd07d15bc6139604ec764d00829c06a3c15a225299f240e3
---

# How we contain Claude across products

The blog describes three containment architectures: claude.ai uses ephemeral containers, Claude Code combines human approval with OS sandboxing, and Cowork runs code execution in a local VM with file and network restrictions. Anthropic reports that adding sandboxing to Claude Code reduced permission prompts by 84%, and that in internal phishing drills, malicious prompts relayed by users led to credential exfiltration in 24 of 25 attempts. It also reviews vulnerabilities such as executing configuration before trust confirmation and data uploads via approved domains, stressing that environment isolation must be paired with model defenses and tool output checks.

## Practical use

Useful for auditing agent configuration loading timing, credential isolation, file mounting, and network egress policies. The case where an approved domain still enabled uploading files to an attacker's account suggests requests should be further validated for identity and specific capabilities.

## Evidence and limitations

Architecture, usage data, and attack outcomes are all officially disclosed; the success rate from that specific internal drill should not be treated as a general risk probability across deployments. VMs still allow agents to damage data within the approved workspace, post-hoc log export cannot replace real-time terminal monitoring, and product states reflect only the blog's time.

[Source](https://www.anthropic.com/research/how-we-contain-claude)
