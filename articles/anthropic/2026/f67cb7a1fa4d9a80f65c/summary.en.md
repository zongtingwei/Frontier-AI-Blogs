---
article_id: f67cb7a1fa4d9a80f65c
source_content_hash: 63ad67c325fe021affee84e558c06ed966f8a4366d7dc63cf8c9c8720d7505dc
source_summary_hash: 749f53b993a79af139c22beb638810c56e64930da99420e9a36f189163d622dc
generated_at: '2026-11-13T10:46:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Your server returns a verdict — allow or deny — and Claude only proceeds
  once it has one.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:11+00:00'
  input_hash: e91d8c8f845125e1ac38c6f44aa448d75a4ce97b366276c8b15b8a8cd5388af5
---

# Inference hooks: inline data loss prevention for Claude Enterprise

This article describes inference hooks, then in testing for Claude Enterprise customers, which let an enterprise security server allow or block prompts and tool-returned content before it reaches the model. Requests are submitted for inspection over signed WebSocket connections, with organization-level configuration covering chat, Claude Code, Cowork, and tool content returned via MCP, skills, and plugins. Deployment options include an observe-only shadow mode, role exclusions, percentage-based rollout, and timeout and failure policy settings.

## Practical use

Provides an architectural reference for enterprises integrating existing DLP checks into model call flows, and shows how phased rollouts and failure policies can control deployment.

## Evidence and limitations

The article describes a beta feature of the time and provides no data on interception accuracy, miss rates, or latency. Actual policy judgments rest with the enterprise security server, so complete elimination of sensitive data leakage cannot be assumed.

[Source](https://claude.com/resources/articles/claude-enterprise-inference-hooks)
