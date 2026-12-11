---
article_id: 5e5811788185be42b4b8
source_content_hash: faf8e503e67411bfb9e140919a4dc63d288aaeddb0328c70955418299c9504c5
source_summary_hash: f218bab27cf56fe46e876d61cd65cb531d0e6659be357fcb2fd8cc1930a8f5ec
generated_at: '2026-12-11T03:01:02+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: 'In auto mode, the server checks each tool call: it allows calls it
  judges safe'
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-11T03:01:02+00:00'
  input_hash: 16788edda3f3e1cc35a7f0b6dea115344549aebba83b5134d9c96e2c1fe6accd
---

# Auto Permission Mode for Custom Tools in Claude Managed Agents

The post introduced auto permission mode for custom tools, enabled by setting permission_policy to {"type": "auto"}. The server evaluates each call, allowing those judged safe, denying those judged high-risk, and asking the user when uncertain. The application still executes the tool and must check evaluated_permission on each agent.custom_tool_use event, proceeding on allow, requesting approval on ask, and skipping on deny; the latest SDK tool runners and environment workers perform this check.

## Practical use

This helps developers apply call-by-call risk-based permissions while retaining application-side execution and approval logic.

## Evidence and limitations

Auto mode was in beta for Claude Managed Agents on the Claude API, Claude Platform on AWS, and Anthropic-managed Claude Models on Google Cloud. Older SDKs could run denied calls and needed updating, while custom tools defaulted to always_allow.

[Source](https://claude.com/changelog/auto-mode-for-custom-tools)
