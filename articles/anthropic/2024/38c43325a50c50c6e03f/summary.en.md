---
article_id: 38c43325a50c50c6e03f
source_content_hash: 8d7fc61ce832758003c2cae99e9129d9c18f0dd86c5a4f409b682f984bc60e7c
source_summary_hash: 4325d3036b29b26a1709f92928d9d08f091ceb59983b75fd33bff69c7909e0c2
generated_at: '2026-11-13T10:50:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: When building applications with LLMs, we recommend finding the simplest
  solution possible
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:17+00:00'
  input_hash: 75bc605489fd2743ce12c5aa718eb87a597bcf7cae501c985323bd75e44ef250
---

# Building Effective Agents

Drawing on its experience building agents with customers, Anthropic distinguishes workflows with predefined code paths from agents where the model dynamically decides steps and tool use, and recommends starting with the simplest solution. It describes patterns such as prompt chaining, routing, parallelization, orchestrator-workers, and evaluator-optimizer loops, and emphasizes environmental feedback, clear tool interfaces, stop conditions, and human oversight. Autonomy should be added incrementally only when evaluations show that added complexity brings benefits.

## Practical use

Provides a practical framework for choosing an architecture based on task decomposability, openness, and evaluation criteria, plus advice on tool parameters, error prevention, and interface testing.

## Evidence and limitations

The recommendations come mainly from engineering experience and case studies, not controlled comparisons of the patterns. Autonomous agents can increase cost and compounding errors, and the page notes some tool ecosystem descriptions have since changed.

[Source](https://www.anthropic.com/research/building-effective-agents)
