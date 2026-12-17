---
article_id: 66be1220771465af8b1a
source_content_hash: a9445092e4d52eb3441a8d84cbafb545a52e2b6035bf2690367e2e40cbf201ae
source_summary_hash: fd1a146d22a74e0378ede814902af045ef19f10122376890fca9deb2409b3b59
generated_at: '2026-12-17T05:41:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: keep the agent inside clear technical boundaries, let developers move
  quickly on low-risk actions
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:42:35+00:00'
  input_hash: abc6b14264a578f081f2ad12440729055ddcfb855456a8383b279f00549b8b7e
---

# Running Codex safely at OpenAI

The post describes how OpenAI deploys the Codex coding agent internally with safety controls: sandboxes define execution boundaries with approval policies deciding when human confirmation is needed; network policies allow only expected destinations and block unknown domains; and credentials are stored in the OS keyring and bound to the ChatGPT enterprise workspace. Cloud-hosted configuration, macOS managed preferences, and local requirements files enforce a unified baseline, and OpenTelemetry exports agent logs for analysis by a compliance platform and an AI security triage agent.

## Practical use

Offers security teams and enterprises a reference model for governing agent-based tool deployments, covering sandbox-plus-approval combinations, network access restrictions, credential identity management, and audit use of agent-native logs.

## Evidence and limitations

The content is OpenAI describing its own deployment practices; availability of some capabilities (such as Auto-review mode and compliance-platform logs) varies by product and subscription tier. The post provides no quantitative assessment of security outcomes.

[Source](https://openai.com/index/running-codex-safely)
