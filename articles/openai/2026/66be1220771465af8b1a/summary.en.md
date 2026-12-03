---
article_id: 66be1220771465af8b1a
source_content_hash: c6d4f777bc9f211fffe3fd1be7f5763cc27ebafb44f86aa4d25f8874707d7e02
source_summary_hash: b438db0b826ea25b571966fa7747a56354834ab53df7c82c5e07eff900e449c8
generated_at: '2026-12-03T01:54:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: keep the agent inside clear technical boundaries, let developers move
  quickly on low-risk actions
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:55:41+00:00'
  input_hash: 62978014eb33158aed687e54055ff2bfc4e888c0a2c05a73d29952fa0de395e0
---

# Running Codex safely at OpenAI

OpenAI describes how it safely deploys the Codex coding agent internally: sandboxes define write and network boundaries, approval policies require human confirmation for out-of-bounds or high-risk actions, and an Auto-review mode auto-approves low-risk requests. Network access is restricted by managed policies to expected destinations, credentials are stored in the system keychain and bound to enterprise workspaces, and OpenTelemetry logs export prompts, approval decisions, tool executions, and network proxy events for analysis by compliance platforms and an internal AI security triage agent.

## Practical use

Provides concrete controls for managing coding agents in enterprise environments — sandboxes, approval policies, network allowlists, credential management, and agent-native telemetry — and shows how logs can distinguish expected behavior, mistakes, and security incidents needing escalation.

## Evidence and limitations

The content is OpenAI's own account of its internal deployment practices, an official report rather than an independent audit; specific configuration details are in the official configuration docs, and the setup is not a general-purpose security solution.

[Source](https://openai.com/index/running-codex-safely)
