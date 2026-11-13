---
article_id: 2f49841fe1af0a1f9bf2
source_content_hash: ab698ade3bf5691dd54af5195cb5a822f7b0e430f1e74ca9feaff32b1e388f09
source_summary_hash: 74e3a00de478dd4514296fef42a83f0f9d838cbdff386ace631fdbb05ab003f7
generated_at: '2026-11-13T10:48:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Skills are folders containing instructions, scripts, and resources
  that Claude discovers and loads dynamically
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:09+00:00'
  input_hash: 06eb754fa98db2ad70d7452206ad73d761f3cbf3e5c1e6e6a72f21f1d91d93e2
---

# Skills explained: How Skills compares to prompts, Projects, MCP, and subagents

The article divides Claude's workflow components into five categories: Skills store reusable procedural knowledge; prompts provide immediate instructions; Projects hold project context; subagents execute tasks independently; and MCP connects external tools and data. Skills load progressively, reading metadata first and then loading full instructions, scripts, and resources on demand. A competitive-research example shows how the components combine, and the article suggests codifying repeatedly used cross-conversation procedures into Skills.

## Practical use

Helps developers distinguish the responsibilities of knowledge reuse, project context, tool connection, and task isolation, reducing repeated prompting and confusion over component choice.

## Evidence and limitations

This is a functional and design description of the Claude ecosystem at the time; plans, context capacity, and access points are version-dependent. The example explains composition but offers no controlled validation of reliability or efficiency.

[Source](https://claude.com/resources/articles/skills-explained)
