---
article_id: 38c43325a50c50c6e03f
source_content_hash: 8bfa99b7ae8e19ac9d2c8fdd4f47e5f9e0f4efff9da44826bc79073dbb847d79
source_summary_hash: 7da2de4edb8d8c1a1b660989b527e95194c03dc65610db49b5451bef30736e4e
generated_at: '2026-12-13T12:42:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we've worked with dozens of teams building large language model (LLM)
  agents across industries
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:16+00:00'
  input_hash: ffc5a6191a1fe32f14a4df12768743dbd8f27c3b14aa8b7d90386d86de9fb45e
---

# Building Effective Agents

Drawing on Anthropic's experience with dozens of teams building LLM agents, the post distinguishes workflows (predefined code paths) from agents (LLM-driven dynamic decisions). It describes the augmented LLM as a building block, five workflow patterns (prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer), and when autonomous agents fit, advising to start simple and add complexity only when beneficial. An appendix covers customer support and coding agents, plus designing an agent-computer interface (ACI) through careful tool documentation, formats, and parameters.

## Practical use

Developers can match patterns to tasks: prompt chaining for fixed subtasks, routing for diverse inputs, parallelization (sectioning and voting) for multiple perspectives, orchestrator-workers for unpredictable subtasks, and evaluator-optimizer loops with clear evaluation criteria. Three tool-design tips (give the model room to think, use common internet text formats, avoid format burden) and a SWE-bench case where switching to absolute paths fixed model errors directly inform tool interface design and debugging.

## Evidence and limitations

The tool ecosystem description reflects December 2024 and has since changed; Anthropic points readers to its Claude Managed Agents materials. The patterns come from Anthropic's own and customer experience, offering engineering guidance rather than controlled-experiment findings, and results such as in customer support are vendor-reported.

[Source](https://www.anthropic.com/research/building-effective-agents)
