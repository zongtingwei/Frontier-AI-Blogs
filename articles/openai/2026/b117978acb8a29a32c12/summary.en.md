---
article_id: b117978acb8a29a32c12
source_content_hash: 5a725ccb432ffb4352d7d200f1df2a49141a6625f66829086299f4bdca447433
source_summary_hash: 1b23b38dc3b4d6d9e025a033fd890ce39a1f132cafb8de38ac907a51b3c032a3
generated_at: '2026-11-13T10:45:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Lockdown Mode tightly constrains how ChatGPT can interact with external
  systems
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:02+00:00'
  input_hash: efda75ae11b163a3bcd0b2a21a3d32a45c390404dae06657028b8ef99ebc7d84
---

# Introducing Lockdown Mode and Elevated Risk labels in ChatGPT

The article introduces opt-in Lockdown Mode, which deterministically restricts or disables external connection features to reduce the risk of prompt-injection leaking sensitive data, including limiting browsing to cached content. A June update noted the mode is expanding from enterprise plans to individual and self-serve Business accounts, listing restricted features such as real-time web access and Agent Mode. It also introduces a unified 'Elevated Risk' label flagging additional risks for certain capabilities in ChatGPT, Atlas, and Codex.

## Practical use

Helps users and administrators handling sensitive information understand security-functionality tradeoffs and review web access, app-action permissions, and risk notices accordingly.

## Evidence and limitations

The article describes risk-mitigation measures and does not prove they eliminate all prompt-injection attacks; Lockdown Mode sacrifices functionality, and the scope described reflects the article and its update dates.

[Source](https://openai.com/index/introducing-lockdown-mode-and-elevated-risk-labels-in-chatgpt)
