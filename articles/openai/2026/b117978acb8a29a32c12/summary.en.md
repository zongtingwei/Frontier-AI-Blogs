---
article_id: b117978acb8a29a32c12
source_content_hash: c05d35ba2921e5dd825e8a6b2c3afc672c55bd45a01517bebac558658ffbbded
source_summary_hash: 266bd7bba2381b8e2ccb40edf2848f12c479b3924e238604b503f46f40041685
generated_at: '2026-12-17T05:41:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: it limits or turns off certain features that connect ChatGPT to the
  web or external services
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:42:30+00:00'
  input_hash: 7d34612e1832b16411f87cfe2ef80f4cf55697e8586441f47d0810c9e66adccb
---

# Introducing Lockdown Mode and Elevated Risk labels in ChatGPT

OpenAI announced two prompt-injection protections for ChatGPT: an optional Lockdown Mode security setting and Elevated Risk labels in ChatGPT, ChatGPT Atlas, and Codex. When enabled, Lockdown Mode restricts or disables features such as web access, image responses, Deep Research, Agent Mode, Canvas web browsing, live connectors, and file downloads, and web browsing is limited to cached content to reduce data-exfiltration risk; enterprise admins can enable it per role in Workspace Settings while keeping app-level fine-grained controls. A June 2026 update notes the mode has rolled out to personal accounts and self-serve ChatGPT Business accounts.

## Practical use

Helps security-conscious users and admins understand the specific feature trade-offs of Lockdown Mode and how to enable it (individuals via Settings > Security; enterprise admins by creating new roles in Workspace Settings), plus how Elevated Risk labels flag risks of web-connected features, supporting configuration decisions between security and functionality.

## Evidence and limitations

The content is an official OpenAI product description of its own security measures, with no third-party security validation or attack success-rate data. Lockdown Mode sacrifices some functionality and is not necessary for most ordinary users; applicability is limited to the account versions and feature list stated in the article.

[Source](https://openai.com/index/introducing-lockdown-mode-and-elevated-risk-labels-in-chatgpt)
