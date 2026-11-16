---
article_id: 9c57623ef609667de3c2
source_content_hash: 8ed556ba956b84ae24dc736447a550e6b04bd2b8caa21e32af07f7d28a84c72b
source_summary_hash: b394dcc9502500ed263d6f8716bc1c21f701fe63b3910c8785197e1a7b4899da
generated_at: '2026-11-16T11:08:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: run your custom scripts before or after every tool call the agent makes
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:08:06+00:00'
  input_hash: 7b1570290ed187b1a963d17a3e5653f8e8ac411a84f5f96d2807255528588d03
---

# Gemini API Managed Agents Adds Gemini 3.6 Flash Default, Environment Hooks, and Budget Controls

The blog describes updates to Gemini API Managed Agents: the antigravity-preview-05-2026 agent now runs Gemini 3.6 Flash by default, with explicit model selection such as Gemini 3.5 Flash-Lite via agent_config.model; environment hooks run custom scripts before or after each tool call via a .agents/hooks.json file, supporting regex matching, call denial, and HTTP handlers; additional features include free tier access, max_total_tokens budget control (execution pauses with status incomplete and can be continued), cron-based scheduled triggers, and an Environments API to list and delete sandbox sessions.

## Practical use

Developers can add security gates and auto-formatting scripts to agent tool calls, cap token consumption in multi-turn autonomous tasks, automate recurring jobs with triggers, and proactively clean up sandboxes.

## Evidence and limitations

Model and pricing information reflects official reporting at publication time; the customer case (OffDeal) is a self-reported usage and unverified independently.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/expanding-managed-agents-gemini-api-3-6-flash-hooks)
