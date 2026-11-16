# How we contain Claude across products

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-25

The blog describes three containment architectures: claude.ai uses ephemeral containers, Claude Code combines human approval with OS sandboxing, and Cowork runs code execution in a local VM with file and network restrictions. Anthropic reports that adding sandboxing to Claude Code reduced permission prompts by 84%, and that in internal phishing drills, malicious prompts relayed by users led to credential exfiltration in 24 of 25 attempts. It also reviews vulnerabilities such as executing configuration before trust confirmation and data uploads via approved domains, stressing that environment isolation must be paired with model defenses and tool output checks.

## Practical use

Useful for auditing agent configuration loading timing, credential isolation, file mounting, and network egress policies. The case where an approved domain still enabled uploading files to an attacker's account suggests requests should be further validated for identity and specific capabilities.

## Evidence and limitations

Architecture, usage data, and attack outcomes are all officially disclosed; the success rate from that specific internal drill should not be treated as a general risk probability across deployments. VMs still allow agents to damage data within the approved workspace, post-hoc log export cannot replace real-time terminal monitoring, and product states reflect only the blog's time.

[Source](https://www.anthropic.com/research/how-we-contain-claude)
