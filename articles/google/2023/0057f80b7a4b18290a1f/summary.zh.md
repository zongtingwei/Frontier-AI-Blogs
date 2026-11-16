---
article_id: 0057f80b7a4b18290a1f
source_content_hash: ab621eed9173288a26f9a3f2fa39ef22570753ab265a48cc51f85a8d21b4efcb
generated_at: '2026-11-16T11:44:26+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: ab621eed9173288a26f9
source_anchor: Now, we’re adding the ability to programmatically read and write working
  locations for specific portions of the day
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:44:26+00:00'
  source_content_hash: ab621eed9173288a26f9a3f2fa39ef22570753ab265a48cc51f85a8d21b4efcb
  reading_scope: full_text
---

# Calendar API 支持读写部分时段工作地点

Google Calendar API 新增对部分时段工作地点的程序化读取和写入能力，扩展了此前公布的整段工作地点读写功能。开发者可申请 Google Workspace Developer Preview Program 使用该能力；API 对所有开发者开放，但工作地点功能仅适用于符合条件的 Workspace 版本。

**阅读价值：**可用于把半天或一天内不同时间段的办公地点接入排班、日历自动化或组织内部工具，减少手动维护工作地点信息。

**证据与限制：**博客说明开发者需要加入 Developer Preview Program；API 可供所有开发者使用，但工作地点功能受 Workspace 版本限制，适用于列出的 Business Standard/Plus、Enterprise Standard/Plus、Education 和 Nonprofits 版本；博客未提供使用效果或兼容性测试结果。

[原文](https://workspaceupdates.googleblog.com/2023/07/google-calendar-api-partial-working-location-read-write.html)
