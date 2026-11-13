---
article_id: 5249d44c69737ef136b3
source_content_hash: a45299241fa8a0a0b8b0f913b5520b5faef949a8563505bf906be4230b992c33
source_summary_hash: ac5ac76d758f314c96b745f877e5d2606e3cca8585f30a96913d372d7c9f4f6e
generated_at: '2026-11-13T10:46:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: instead of producing application code, agents produce specifications.
  The kernel reads each specification
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:07+00:00'
  input_hash: 2f672a899ec16afe8514049dc9cb323ac53edd14bf5892a3e690a587af1f0ac1
---

# How Datadog built a “universal machine tool” for Claude Code

Datadog's Temper has agents generate specifications that a deterministic kernel validates and executes, turning control logic into inspectable, reusable components. Each capability is described by behavior, data, and authorization contracts, and checked before loading via symbolic reasoning, exhaustive state exploration, deterministic simulation, and randomized property testing. The team applies it to Helix's agent management, dev tool integration, and control interfaces, aiming to address the verification and production coordination bottlenecks that emerge as code generation accelerates.

## Practical use

An architecture reference for agent infrastructure: explicitly define state machines and permissions, keep validation outside the model, and ensure the verified object matches the executed object.

## Evidence and limitations

It is a Datadog engineering case without independent verification or broad applicability testing. Helix was still moving toward production at the time, and cost advantages are observed potential, not realized benefits.

[Source](https://claude.com/resources/articles/how-datadog-built-a-universal-machine-tool-for-claude-code)
