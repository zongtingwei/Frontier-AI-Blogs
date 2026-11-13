---
article_id: b0caa1ec272460929a17
source_content_hash: 98313342f5ebe35bdc4275f1307db3876e7673c51c1645a1f4b89d45548a008c
source_summary_hash: f32517bd7d2b1079e093a5371c759ef31e22bae6d56f9d2e6cdadf1962ddd8a8
generated_at: '2026-11-13T10:48:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Advanced Account Security requires passkeys or physical security keys
  while disabling password-based login
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:00+00:00'
  input_hash: 35d694ce7d2878b635ed5f7435f73a6c1acaa74dd195dcc207f3047d117b1408
---

# Introducing Advanced Account Security

OpenAI introduced optional Advanced Account Security for high-risk and security-conscious users, covering ChatGPT and Codex under the same login. The setting requires passkeys or physical security keys, disables password login and email/SMS recovery, reduces account exposure through shortened sessions, login alerts, and session management, and automatically excludes related conversations from model training. The article notes that recovery after enabling depends on stronger methods like backup keys, and OpenAI support cannot help restore access.

## Practical use

Helps users understand the trade-off between hardened authentication and account recovery convenience, and identify the backup credentials needed before enabling such protection.

## Evidence and limitations

This is a feature announcement from the time, with no evidence on attack interception rates or coverage of all threats. Losing recovery credentials can mean permanent account loss, and the launch status and policies described may not reflect the current state.

[Source](https://openai.com/index/advanced-account-security)
