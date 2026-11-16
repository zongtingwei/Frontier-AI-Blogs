---
article_id: b1788b6d658c6ba4364f
source_content_hash: ecdb9d9299cb82462f75405a50cc9db9798393f8750b92fe27b18b035ad3938b
generated_at: '2026-11-16T11:46:59+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: ecdb9d9299cb82462f75
source_anchor: If a risky session is detected, we will issue extra challenges such
  as mobile notifications or the use of a security key
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:46:59+00:00'
  source_content_hash: ecdb9d9299cb82462f75405a50cc9db9798393f8750b92fe27b18b035ad3938b
  reading_scope: full_text
---

# 基于风险的重新验证加强 Admin console 防护

博客介绍，Admin console 在原有每小时重新验证基础上增加风险信号检测，用于识别可能的 cookie 窃取会话。检测到风险时，系统可要求移动通知或安全密钥等额外挑战；验证成功后返回原管理页面，挑战记录会写入 Admin log events。

**阅读价值：**可为管理员控制台增加会话劫持防护，并为后续调查提供验证挑战的日志记录。

**证据与限制：**这是当时面向所有 Google Workspace 及旧版 G Suite Basic、Business 客户的默认保护；博客没有提供误报率、拦截率或安全效果的量化评测。管理员可临时关闭登录挑战，但官方建议仅在可信地确认用户身份时使用。

[原文](https://workspaceupdates.googleblog.com/2022/10/stronger-admin-console-protection.html)
