---
article_id: dfd9d7e2072cffb607c0
source_content_hash: 3d2d9575dd9a95bdc07f482ef58e35f8ba21951ecfe276e3e84a36f0a4c6cb4b
source_summary_hash: 5b461c86a10156a5d7aa7fb94c8908ff7c99bfd3a75bfc6ad29bf882f5c75f9e
generated_at: '2026-11-13T10:51:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: These agents gather context and feed findings back to a main agent.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:02+00:00'
  input_hash: 4e4a83e7bb5558fbf759d12fa7884b3f4eb5a374a1a55787c7dd7d978d758d1d
---

# How Shortcut uses Opus 4.6 to tackle complex spreadsheet work for enterprises

Shortcut, a spreadsheet tool by Fundamental Research Labs, uses Claude for data extraction, formula generation, error detection, and model auditing. Enterprises reported that switching to Opus 4.6 without changing prompts raised their internal benchmark score on real Excel tasks from 7.29 to 8.08 out of 10. Complex workbooks are handled by multiple sub-agents checking different sheets in parallel, with a main agent consolidating findings, making a plan, and handing approved changes to new agents for execution.

## Practical use

Provides a concrete workflow reference for cross-sheet analysis: gather context from sheets in parallel, plan centrally and clarify requirements, then implement changes in independent execution contexts; also demonstrates evaluating model upgrades with verifiable answers.

## Evidence and limitations

Scores come from an enterprise internal benchmark without disclosed question counts, scoring rubrics, or statistical uncertainty; daily hours saved are self-reported experience. The unchanged-prompt upgrade result does not guarantee generalization to other workbooks or enterprise workflows.

[Source](https://claude.com/customers/shortcut)
