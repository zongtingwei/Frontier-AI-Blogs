---
article_id: 6c7524a1d5c73d822942
source_content_hash: 8d65d96a2f59a7a357a6b01f84a8784b3fed34148d4e5596d8a87fb13e89b577
generated_at: '2026-11-16T11:35:22+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 8d65d96a2f59a7a357a6
source_anchor: Those events will have a client type of “API” and an actor application
  name
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:20+00:00'
  source_content_hash: 8d65d96a2f59a7a357a6b01f84a8784b3fed34148d4e5596d8a87fb13e89b577
  reading_scope: full_text
---

# Gmail 日志扩展审计工具与 API 访问并记录 Gemini 读取行为

博客介绍 Gmail 日志的三项更新：在启用 Gmail 的前提下，将原限安全调查工具访问的日志扩展至审计与调查工具，并通过 Admin SDK Reports API 提供程序化访问。当 Gemini 应用或 Gemini for Workspace 代表用户读取邮件时，将触发“message content accessed”事件，客户端类型为“API”，操作应用名为“Gemini or Gemini for Workspace”。前两项当时已开放，第三项将在随后数周逐步推出。

**阅读价值：**便于管理员将 Gmail 日志纳入自动化审计，并利用事件字段追踪 Gemini 代表用户访问邮件的情况，辅助安全事件调查。

**证据与限制：**仅适用于具有审计日志资格许可的 Google Workspace 客户，无终端用户设置。原文未说明日志保留期限、覆盖完整性或检测效果，访问记录本身也不等同于安全事件判定。

[原文](https://workspaceupdates.googleblog.com/2025/09/updates-to-gmail-log-events.html)
