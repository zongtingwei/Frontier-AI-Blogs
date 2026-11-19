---
article_id: 93cf5219423968c027a9
source_content_hash: 9b32d3cfb1b0988027f410b9d75de969cc42997691bb26fdfdf13b1f5a422655
source_summary_hash: 1f4b7b952bf1f6c4bdf2f0c019741eb77312ab6d5530e76401ee669b5fe828d8
generated_at: '2026-11-19T03:46:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a long-running product agent from Google Labs that connects to your
  codebase and live metrics
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T03:47:05+00:00'
  input_hash: d570353028bd88ef32eb402a9898dbc48ee720720c5c35ad68150a2b720e09e2
---

# Introducing Stitch Loop: A new way to build and evolve products

Google Labs announced Stitch Loop, a long-running product agent that connects a codebase with live product metrics, ingesting product context via GitHub integration, 180+ integrations, custom MCP servers, or local upload. Each loop runs through four steps — suggest, plan, build, reflect — writing code in a cloud sandbox and opening GitHub pull requests that require human approval before merging. It ships with default loops for security (combining Gemini 4 Carbon with CodeMender), latency, and accessibility, and supports custom loops and Slack integration.

## Practical use

Shows how to extend coding agents with post-launch continuous maintenance, covering the four-step loop workflow, collaboration with existing agents via Stitch CLI and MCP, and out-of-the-box security, latency, and accessibility optimization scenarios.

## Evidence and limitations

This is an official announcement blog post introducing the product; the waitlist just opened with Google AI Ultra users prioritized, so actual effectiveness and availability depend on formal launch. Performance and security-fix claims are company-reported, with no third-party evaluation.

[Source](https://blog.google/innovation-and-ai/models-and-research/google-labs/stitch-loop)
