---
article_id: d815c121547046ce922d
source_content_hash: 814d71d5aecb6d937d1fc05cb1bc459e985cc4aeda1a98b9598e534c3fc01c8c
source_summary_hash: 8dc9b88a633435fa183f615abdfb2e2acf6585d495184b65c57e71d21b019f48
generated_at: '2026-12-13T12:41:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: in front of code generation. It coordinates multiple Claude models
  to analyze requirements and surface assumptions
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:59+00:00'
  input_hash: 722306c7ac963a1f6e0926017ec0feefa28cc0211a1671984e65effe2ddd5e23
---

# How CodeRabbit used Claude to build an agent orchestration system

AI code review platform CodeRabbit built an agent orchestration layer on Claude that runs a structured planning phase before code generation: it coordinates Opus, Sonnet, and Haiku models to analyze requirements and surface implicit assumptions, producing a product requirements document (PRD) teams can review before Claude Code generates an implementation plan. The motivation was a common failure pattern the team observed: code that compiles and passes tests but doesn't match the team's real intent. They also built an LLM-as-judge evaluation system for plan quality, comparing outputs with and without the planning step to measure its value.

## Practical use

Offers teams using AI coding tools a plan-before-generate workflow reference: how to make implicit requirements explicit, assign model tiers by task complexity, and build an in-house evaluation framework for planning quality. The accompanying best-practices checklist can be applied directly to improve AI coding prompts and planning.

## Evidence and limitations

This is CodeRabbit's self-reported experience in an official article series, based on internal evaluations and development processes; no rigorous controlled experiment data or quantified improvement metrics are provided. The described product features and results reflect the state at the time of the blog post and may not match the current product.

[Source](https://claude.com/resources/articles/how-coderabbit-used-claude-to-build-an-agent-orchestration-system)
