---
article_id: af6f245f558be2b21504
source_content_hash: 5dc013e616cf02e9d4e8fe6d850252e70b220fa44d2b2bc3a06a8e4f100da9ee
source_summary_hash: 94e35ab4486e4c903c7bc58355bb4d9d56f7c08a9298ebfbee81778d03e7dccb
generated_at: '2026-12-01T04:38:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: while finishing tasks 19% faster and using 24% less quota
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-01T04:39:34+00:00'
  input_hash: d030eb75ed99d18ff7a83a4d515f7cb20df2f718c4fdd88b87bcfba0d5b1b1f1
---

# Varun Mohan interview: How agents in Google Antigravity are reshaping software engineering

Varun Mohan, head of Google Antigravity, introduces the Gemini 4 Neon, Hydrogen, and Carbon models, plus agent features such as Orchestrator, /swarm, and Remote Agents. Orchestrator dynamically switches between Carbon and Hydrogen within a single task; Google reports near-Carbon success rates on Terminal-Bench 4.0 while finishing tasks 19% faster and using 24% less quota. /swarm coordinates multiple agents in parallel across isolated workspaces with verification agents, and a Swarm UI provides a message board and trajectory graphs for real-time viewing and intervention.

## Practical use

Offers concrete design ideas for multi-model dynamic orchestration and parallel multi-agent workflows, plus engineering practices that make codebases easier for agents to verify: fast deterministic tests, clear compile and lint signals, reusable skills, and living documentation.

## Evidence and limitations

The efficiency and benchmark figures are Google's self-reported results, with no independently verifiable evaluation details provided; the discussion of how agents work reflects the author's personal views, and real-world effectiveness depends on each codebase's conditions.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/google-antigravity-varun-mohan)
