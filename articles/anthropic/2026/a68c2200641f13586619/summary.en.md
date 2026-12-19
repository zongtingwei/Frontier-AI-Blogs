---
article_id: a68c2200641f13586619
source_content_hash: 5310dbd2086028c269771e742e8efe7da19563571ca67bc488710f22540405da
source_summary_hash: f2d714eafaa4b345474033ae797711269c463601f308949e79d823a4f418341c
generated_at: '2026-12-19T06:34:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: agree on targets, find your biggest bottleneck, and fix it with one
  team.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:28+00:00'
  input_hash: 9402d8cd3f993c9cb5c8067f9b5fe3509696f833851a2014af64d6694dab6160
---

# The path to an AI-native SDLC: where and how to start

This blog is a follow-up to Anthropic's AI-native SDLC playbook, answering how enterprises should get started. Prerequisites include: teams using Claude Code weekly on real work, agents able to read the codebase and ticketing system, session telemetry exported to existing monitoring, sandboxing agents first (Anthropic's internal sandbox reduced permission prompts by 84%), one-command test and build runs, and a designated DRI plus executive sponsor. It then lays out three steps: align on one speed metric and one quality metric while classifying work into exploratory/routine/critical risk tiers, measure wait times across lifecycle stages from planning to maintenance to find the biggest bottleneck, and fix that bottleneck with one team progressing from manual prompting to shadow mode to automation, comparing against baseline before scaling to more teams.

## Practical use

Gives engineering, security, and release leads a directly actionable starting checklist: six prerequisite checks, per-stage time measurement tables, crawl/walk/run maturity comparisons with fixes for common issues, a four-quadrant method for judging 30-day pilot results, and guidance on legacy codebases, large monorepos, and cross-team changes.

## Evidence and limitations

The content is based on Anthropic's internal practice and work with some customers, an official methodology piece rather than independent research; efficiency figures (e.g., 40% lower revert rate, 84% fewer permission prompts with sandboxing) are Anthropic- or customer-reported. PR Steward, Claude Approvals, and Claude Security were in beta at the time, and Claude Ship did not support zero-data-retention, HIPAA configurations, or customer-managed keys; availability should be confirmed against official documentation.

[Source](https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start)
