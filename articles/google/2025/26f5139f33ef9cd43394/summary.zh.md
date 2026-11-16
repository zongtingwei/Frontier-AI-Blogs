---
article_id: 26f5139f33ef9cd43394
source_content_hash: 5777c1b4e515fded16b6911e3055b6b82d601869582c825cdfa27187ae796c67
generated_at: '2026-11-16T11:39:14+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 5777c1b4e515fded16b6
source_anchor: Use a Chromium-based browser with third-party cookies enabled. Incognito
  mode and blocking cookies
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:39:14+00:00'
  source_content_hash: 5777c1b4e515fded16b6911e3055b6b82d601869582c825cdfa27187ae796c67
  reading_scope: full_text
---

# Google Sites 支持嵌入需登录的 AppSheet 应用

博客介绍，Google Sites 当时新增通过 iframe 嵌入需登录的 AppSheet 应用，此前仅支持公开应用。用户可直接在站点页面中操作应用，继续沿用 AppSheet 的身份验证与策略规则，创建者也可禁用嵌入；该更新面向具备 AppSheet Core 的所有 Google Workspace 版本，发布时已向快速发布和定期发布域开放。

**阅读价值：**可在企业内部门户或知识库中集中提供业务应用，减少用户在站点与应用标签页之间切换。

**证据与限制：**需登录应用仅支持嵌入 Google Sites，公开应用仍可嵌入任意网站。需要启用第三方 Cookie 的 Chromium 浏览器；无痕模式、阻止 Cookie、iframe 显示不完整或过度缩放可能影响使用。

[原文](https://workspaceupdates.googleblog.com/2025/03/embed-authenticated-appsheet-apps-in-google-sites.html)
