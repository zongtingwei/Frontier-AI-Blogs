---
article_id: a2b3030804b1c7644555
source_content_hash: f7920a3f0bd3b2b8ff63db703981fc7a614e9d8a6cea1c5e0be25d5aedfa0b08
source_summary_hash: 263ed6d7e5c467444e1e6247aae1ff8f2a0f7ec06ef2d6c22d743bbc1d4f7be8
generated_at: '2026-11-13T10:51:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The implementation achieved 99.9% numerical accuracy compared to the
  reference method
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:02+00:00'
  input_hash: c0fde165d35dd8221ce0e9b7637b7c58235d2837159fb5a92f0b1d83b02056a0
---

# Rakuten accelerates development with Claude Code

Rakuten uses Claude Code for testing, development, review, refactoring, and documentation, and scales engineering throughput through parallel sessions. One vLLM case completed a specific activation-vector extraction method over a seven-hour run with occasional human guidance, achieving 99.9% numerical accuracy relative to a reference method; the team also self-reported average time-to-market for new features falling from 24 working days to five days. The company also uses Claude Managed Agents to deploy dedicated agents for product, sales, marketing, and finance.

## Practical use

Provides a reference for restructuring enterprise development workflows, especially parallel task allocation, test-assisted development, codebase-context guidance, and delegating multi-hour tasks to a coding assistant.

## Evidence and limitations

The 99.9% figure refers to numerical accuracy of one implementation versus a reference method, not correctness of all code changes, and the seven-hour task still required occasional human guidance. Efficiency metrics are company self-reported, and the multi-session agent project was still under construction at the time.

[Source](https://claude.com/customers/rakuten)
