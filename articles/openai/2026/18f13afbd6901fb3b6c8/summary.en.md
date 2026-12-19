---
article_id: 18f13afbd6901fb3b6c8
source_content_hash: ef571aefadcfa16435a6ee842c8c5b06d8f76a9ab463968755ea06b25d188566
source_summary_hash: bce03b88c3987af09572b1acc38fbbc5c139a92990086e2d8ed28f5808316b9b
generated_at: '2026-12-19T06:34:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Codex is now in the ChatGPT mobile app so you can stay in the loop
  from anywhere
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:11+00:00'
  input_hash: adb1d693f85130f0d199b50699e772b5e5349a852f9a415deac389e2767097ae
---

# Work with Codex from anywhere

OpenAI's blog announces that Codex is now in preview in the ChatGPT mobile app (iOS and Android). The app can connect to a laptop, devbox, or managed remote environment running Codex and load its live state, letting users browse threads, approve commands, switch models, and start new tasks from their phone; files, credentials, and local configuration stay on the machine running Codex, while updates like screenshots, terminal output, diffs, and test results stream back in real time. A secure relay layer makes trusted machines reachable across devices without exposing them to the public internet. The post also announces general availability of Remote SSH and Hooks, coding access tokens for Enterprise and Business plans, and HIPAA-compliant support for eligible ChatGPT Enterprise workspaces when Codex is used only in local environments.

## Practical use

Helps developers understand how to keep long-running Codex tasks moving from their phone while away from the machine: answering clarifications, approving commands, reviewing diffs, or adding new ideas, plus configuration options for connecting to managed remote environments in enterprise settings.

## Evidence and limitations

Mobile Codex is a preview feature requiring an updated ChatGPT mobile app and the Codex app on macOS; connecting the Codex app on Windows is still planned. Coding access tokens are limited to Enterprise and Business plans, HIPAA compliance applies only to eligible Enterprise workspaces using Codex locally, and the use cases shown are official examples rather than user-tested results.

[Source](https://openai.com/index/work-with-codex-from-anywhere)
