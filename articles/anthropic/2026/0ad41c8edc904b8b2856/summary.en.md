---
article_id: 0ad41c8edc904b8b2856
source_content_hash: 834f9b81b5ebd5f2355b3469f325c6b73554763c64f94b32e62effe58af09bf0
source_summary_hash: b617d0fc44fc70a54fb4754ebe99e8e4cc9936046cc885dd9115e4e8786c7184
generated_at: '2026-12-23T01:40:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: turns off in the Claude Code CLI, Claude Desktop, and VS Code
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:51+00:00'
  input_hash: 7f695839d3b15f2deb946df6a693a47fc9f9f0d82361f4036d4ccfa778fea21e
---

# The experimental advisor in Claude Code turns off in January

Per the official changelog, the experimental advisor feature will be turned off by default starting January 5, 2027 in the Claude Code CLI, Claude Desktop, and VS Code, for Claude Code used via Anthropic's own API and apps (except Claude Enterprise on AWS Marketplace). The stated reason is that improved model capability means most tasks no longer need input from a second model; when stronger-model review is still needed, Claude can invoke that model as a subagent. Before the cutoff, users can re-enable the advisor via an environment variable, and once enabled its calls count against plan usage limits or are billed per plan.

## Practical use

Helps Claude Code developers learn the advisor shutdown timeline and scope so they can switch to the subagent approach or set the environment variable ahead of time if they rely on the feature.

## Evidence and limitations

The information comes only from the changelog and is an officially planned change; the environment-variable re-enable was a temporary measure offered at the time, and advisor billing varies by plan and advisor model.

[Source](https://claude.com/changelog/claude-code-advisor-turns-off-by-default)
