---
article_id: 63d5b4aa76197c11f7c7
source_content_hash: 23390b602044596e328461675aed5b060afc1c1bc8ff323f40d2769a2f9b2d0c
source_summary_hash: c90cd72ba1d141e02beb8d1cc2244122ffa3db6e19f6dba0b973b9a569bcf9ae
generated_at: '2026-11-13T10:51:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Custom sub-agents handle parallel tasks while keeping the main agent’s
  context clean.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:23+00:00'
  input_hash: d5683855bb45c0eb63a4a6d860611d94a084df0141b94ee5805f880992b76762
---

# Bolt builds autonomous design system agent on the Claude Agent SDK

StackBlitz built a design system agent for Bolt that aggregates Storybook, GitHub, npm, Figma tokens, and documentation, resolves conflicts to produce a unified representation, and then generates prototypes conforming to brand standards. The case uses Opus 4.7, stop hooks, and parallel sub-agents for long tasks, with company-reported first-time ingestion averaging about 53 minutes and subsequent prototypes about five minutes; more than 10,000 users have uploaded design systems and cache efficiency is roughly 90%.

## Practical use

Provides implementation ideas for integrating multi-source design materials, long-task feedback, sub-task isolation, and incremental indexing, useful for reducing the gap between prototypes and production components.

## Evidence and limitations

Timings, cache efficiency, and rework reduction come from a company case without uniform task conditions. Production delivery still requires engineers to connect business logic, and re-indexing is needed when source design systems update.

[Source](https://claude.com/customers/bolt)
