---
article_id: aeba4a5ac745f0d1771c
source_content_hash: cf14961f0cf3fc78b73480ab23506053b26bd0bfbca3a041ba12790b714055ee
source_summary_hash: b4bb14f3555da10e3c57e0cf8c67941403a71e6b7ab1adf9e539ec2f43ba875c
generated_at: '2026-11-13T10:48:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The classifier sees only user messages and the agent's tool calls
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:17+00:00'
  input_hash: 4ca409f3dc3852222c666c55a6d8dd08159e159ec2c631c5b48436c5b0767769
---

# How we built Claude Code auto mode: a safer way to skip permissions

The article describes Claude Code auto mode's two-layer defense: input-side checks for prompt injection in tool results, and an execution-side Sonnet 4.6 classifier reviewing operations needing further judgment. The classifier sees only user messages and tool calls, using fast screening plus reasoning review to decide whether an operation exceeds authorized boundaries. Anthropic's internal evaluations report the full pipeline reduced false blocking of benign actions from 8.5% to 0.4%, but 17% of genuinely overeager behaviors were still missed.

## Practical use

Useful as a reference for permission layering, authorization-scope judgment, isolating untrusted tool output, and continuing execution after refusals, for assessing the cost and risk of auto-approval.

## Evidence and limitations

The real dangerous-behavior test set has only 52 cases, mostly from internal scenarios; auto mode can still misread authorization and cannot replace careful human review for high-risk infrastructure.

[Source](https://www.anthropic.com/research/claude-code-auto-mode)
