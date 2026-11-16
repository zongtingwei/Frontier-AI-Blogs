---
article_id: b7e85fa363ed3447b0a5
source_content_hash: c20364dc9b65e3a5cc86e3c487d32dfaf7919124f1397bc9374834505c4548e4
source_summary_hash: d984aa14fe2eedcc126c812630577a5df6d0b11307ebc68196038bf1f96bde18
generated_at: '2026-11-16T11:21:06+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: With a single call, you can now spin up an agent
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:07+00:00'
  input_hash: e568715617361430f74f2499534f178f74f5c9321096fe2223479e17c3e4f0e6
---

# Gemini API Introduces Managed Agents

The blog introduces Managed Agents in the Gemini API. A single call launches an Antigravity agent based on Gemini 3.5 Flash in an isolated, ephemeral remote Linux environment, where it can reason, call tools, execute code, manage files, and browse the web. Later calls can reuse the environment with files and state intact. Developers can register custom instructions and skills through files such as AGENTS.md and SKILL.md without writing complex orchestration or maintaining sandboxes. The service was rolling out in preview at the time.

## Practical use

It provides a way to prototype managed workflows for data analysis, live web processing, code execution, and slide generation, with templates in Google AI Studio and a separate preview on Gemini Enterprise Agent Platform.

## Evidence and limitations

The feature was still in preview, with no reported stability, latency, cost, or production-scale measurements. Testimonials from a small group of developers appear only as images and do not constitute independent validation.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/managed-agents-gemini-api)
