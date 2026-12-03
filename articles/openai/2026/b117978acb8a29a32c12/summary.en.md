---
article_id: b117978acb8a29a32c12
source_content_hash: 5ee2ee03244aeede21a449558e072e5648d37617d2b38658559b1eea98b7a7f3
source_summary_hash: 4d75c7cda341fda7fa58f61785995afc889e54d20e954d5551aca30d8c5bd982
generated_at: '2026-12-03T01:54:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Lockdown Mode deterministically disables certain tools and capabilities
  in ChatGPT that an adversary could attempt to exploit
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:55:38+00:00'
  input_hash: 62c2abf1135ce6ec14b5b554156f15c310cf14e03cc6f1e2d84eaa0f452c423b
---

# Introducing Lockdown Mode and Elevated Risk labels in ChatGPT

OpenAI introduced two protections against prompt injection attacks in ChatGPT. An optional Lockdown Mode deterministically disables or restricts externally connected features—web browsing, image support, Deep Research, Agent Mode, file downloads—to reduce data exfiltration risk, with browsing limited to cached content. A unified 'Elevated Risk' label for ChatGPT, ChatGPT Atlas, and Codex flags features that may carry additional risk. The mode initially rolled out to Enterprise, Edu, Healthcare, and Teachers plans; a June 4, 2026 update extended it to individual accounts and self-serve Business accounts.

## Practical use

Helps evaluate whether to enable Lockdown Mode in high-security scenarios, understand which features are restricted or disabled, and how admins can enable it per workspace via role settings; the Elevated Risk label also informs developers configuring features like Codex web access.

## Evidence and limitations

This is an official OpenAI product announcement, so protection effectiveness is vendor-reported with no quantitative evaluations or attack-test data; feature availability and settings paths may change over time, so official docs should be consulted.

[Source](https://openai.com/index/introducing-lockdown-mode-and-elevated-risk-labels-in-chatgpt)
