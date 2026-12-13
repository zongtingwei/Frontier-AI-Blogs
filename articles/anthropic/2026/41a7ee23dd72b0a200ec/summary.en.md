---
article_id: 41a7ee23dd72b0a200ec
source_content_hash: 2d8ee145405f925059663801ecce9b62854d98ea3a924cdcc8756a802f65deb6
source_summary_hash: e32d3de3a388760ca9a796220fffd56c337a86f52a7543e8954541e41e521cd7
generated_at: '2026-12-13T12:41:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: as of May 22, 2026, we had disclosed 1,596 vulnerabilities
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:09+00:00'
  input_hash: d598278495aef117627ae2bbd2e668c6bb753d82c4d545e9c662a2ec8647b67a
---

# Using LLMs to secure source code

The blog describes a six-step loop for source code security using Claude Opus: threat modeling, sandbox setup, vulnerability discovery, independent verification, deduplication and triage by root cause, and test-driven patch remediation, noting that discovery is now parallelizable and the bottleneck has shifted to verification and fixing. Anthropic reports that as of May 22, 2026, its open-source software scanning had disclosed 1,596 vulnerabilities, of which 97 had been fixed. The article gives concrete practices for each stage, such as independent verification agents, adversarial verification, building PoCs, and using threat models to calibrate severity.

## Practical use

Security teams can directly adopt the six-step workflow and the accompanying GitHub repository (defending-code-reference-harness) with its skills and autonomous scanning harness to build their own threat-model, scan, and verification pipelines. The prompt techniques and dedup/triage rules per stage can reduce false positives and downstream remediation burden.

## Evidence and limitations

The efficiency figures (e.g., '90% exploitable', 'near-zero false positives') come from self-reported experience by a small number of partner teams, not rigorous benchmarks. Model scanning results are stochastic, long-tail vulnerabilities won't drop to zero, all findings still need human verification and fixing, and sandbox-production mismatches can cause misses or false positives.

[Source](https://claude.com/resources/articles/using-llms-to-secure-source-code)
