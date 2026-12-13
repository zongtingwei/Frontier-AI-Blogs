---
article_id: 68ffcf2c57450e50fe4e
source_content_hash: 1dc3aab2ed1a424442513af91966b5cab382a7105ca07cbd8cbb9ab312ed9520
source_summary_hash: b6844cb6b00da68eb093cda5b8e7cf29f602adf4c02063487df8f1000c25817e
generated_at: '2026-12-13T12:42:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: an upgrade to Claude Opus 4 on agentic tasks, real-world coding, and
  reasoning
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:08+00:00'
  input_hash: 1d0d2e16932098ac8be25d7ba5cf60274a7977aae1e57ac76b02c88e62266560
---

# Claude Opus 4.1

Anthropic released Claude Opus 4.1, an upgrade to Claude Opus 4 for agentic tasks, real-world coding, and reasoning. The company reports a SWE-bench Verified coding score of 74.5% and improvements in detail tracking and agentic search for deep research and data analysis. At launch it was available to paid Claude users, Claude Code, the API, Amazon Bedrock, and Google Cloud Vertex AI at the same price as Opus 4.

## Practical use

Readers can learn how to access the model (ID claude-opus-4-1-20250805) across platforms, and see hands-on feedback from GitHub, Rakuten, and Windsurf on multi-file refactoring and precise fixes in large codebases, helping them decide whether to upgrade from Opus 4.

## Evidence and limitations

Performance figures are company- and partner-reported results; some benchmarks (e.g., TAU-bench) used prompt augmentation and extended thinking, with the step limit raised from 30 to 100. In SWE-bench, Claude was scored on all 500 problems while OpenAI models used a 477-problem subset, so the comparison is not fully equivalent.

[Source](https://www.anthropic.com/news/claude-opus-4-1)
