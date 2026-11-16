---
article_id: 4801274d20a7a4132d9a
source_content_hash: 3459bb1e7c1019c1b9337caed8662e44f3eb4aee71777a7bdb24dbe2812873b5
generated_at: '2026-11-16T12:50:54+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 3459bb1e7c1019c1b933
source_anchor: This is a reminder that we’re planning to turn down the Email Settings
  API on October 16, 2019
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:50:54+00:00'
  source_content_hash: 3459bb1e7c1019c1b9337caed8662e44f3eb4aee71777a7bdb24dbe2812873b5
  reading_scope: full_text
---

# Email Settings API 将于 2019 年 10 月 16 日关闭

Google 重申 Admin SDK 中的 Email Settings API 将于 2019 年 10 月 16 日停用，届时所有请求都会失败，并建议迁移到 Gmail API。Gmail API 已替代大多数端点，包括 Gmail 代理设置；Web Clips 和 General Settings 当时没有替代方案，Language Settings 的替代方案计划于 2019 年第一季度推出。

**阅读价值：**维护旧版管理集成的开发者可依据迁移指南改用 Gmail API，提前识别仍依赖已弃用端点的自动化任务。

**证据与限制：**博客明确指出 Web Clips 和 General Settings 没有 Gmail API 替代方案，Language Settings 仅是计划中的替代功能；这些安排属于当时的官方报告。

[原文](https://workspaceupdates.googleblog.com/2018/10/email-settings-api-shutdown.html)
