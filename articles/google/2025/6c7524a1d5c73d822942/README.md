# Gmail 日志扩展审计工具与 API 访问并记录 Gemini 读取行为

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-09-25

博客介绍 Gmail 日志的三项更新：在启用 Gmail 的前提下，将原限安全调查工具访问的日志扩展至审计与调查工具，并通过 Admin SDK Reports API 提供程序化访问。当 Gemini 应用或 Gemini for Workspace 代表用户读取邮件时，将触发“message content accessed”事件，客户端类型为“API”，操作应用名为“Gemini or Gemini for Workspace”。前两项当时已开放，第三项将在随后数周逐步推出。

### 用途

便于管理员将 Gmail 日志纳入自动化审计，并利用事件字段追踪 Gemini 代表用户访问邮件的情况，辅助安全事件调查。

### 证据与限制

仅适用于具有审计日志资格许可的 Google Workspace 客户，无终端用户设置。原文未说明日志保留期限、覆盖完整性或检测效果，访问记录本身也不等同于安全事件判定。

[原文](https://workspaceupdates.googleblog.com/2025/09/updates-to-gmail-log-events.html)
