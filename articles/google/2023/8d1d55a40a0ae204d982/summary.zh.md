---
article_id: 8d1d55a40a0ae204d982
source_content_hash: b443468e87070a6dd1d075259f75ab6a819728c545c6368d46aebe2537e6dd49
generated_at: '2026-11-16T11:43:19+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: b443468e87070a6dd1d0
source_anchor: Starting January 2, 2024, Drive will start serving downloads without
  requiring third-party cookies
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:43:18+00:00'
  source_content_hash: b443468e87070a6dd1d075259f75ab6a819728c545c6368d46aebe2537e6dd49
  reading_scope: full_text
---

# Google Drive 将调整第三方 Cookie 下载要求

博客说明，受浏览器逐步淘汰第三方 Cookie 影响，Drive 自 2024 年 1 月 2 日起将为第三方网站提供下载时不再要求嵌入的第三方 Cookie；这不同于从 Drive 下载文件。依赖 Drive 下载 URL 的工作流或应用需要改用 Drive and Docs 发布流程，并可通过 iframe 嵌入内容。

**阅读价值：**管理员、开发者和网站维护者可据此审计依赖下载 URL 的代码，改用发布 URL 或 Drive 提供的嵌入 iframe，降低流程中断风险。

**证据与限制：**公告针对当时计划的切换日期和所有 Workspace 及个人 Google Account 用户；它没有说明每种应用迁移后的兼容性，也不等同于普通 Drive 文件下载流程的变化。

[原文](https://workspaceupdates.googleblog.com/2023/10/upcoming-changes-to-third-party-cookies-in-google-drive.html)
