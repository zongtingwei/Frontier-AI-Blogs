---
article_id: b5c3b1b6c264ee3f2c81
source_content_hash: 47e0a554f72142feed5f59eda89e27a7d05c361e7ad6d3a5f64010d877fa763b
generated_at: '2026-11-16T11:08:16+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 47e0a554f72142feed5f
source_anchor: allowing administrators to filter and export users' Gemini in Workspace
  conversations
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:08:16+00:00'
  source_content_hash: 47e0a554f72142feed5f59eda89e27a7d05c361e7ad6d3a5f64010d877fa763b
  reading_scope: full_text
---

# Google Vault 支持 Workspace 内 Gemini 对话的筛选导出

博客宣布 Google Vault 新增针对 Workspace 中 Gemini 对话的 eDiscovery 筛选导出：管理员可按保管人或组织单元（最多 5,000 用户）及日期范围筛选，通过 UI 或 API 以 JSON 导出匹配对话，内容含用户提问、AI 回复、生成附件、引用文件链接。适用范围为开启对话历史时 Gmail、Drive、Docs、Sheets、Slides、Meet 中产生的对话。

**阅读价值：**帮助管理员了解合规导出 Gemini 对话的操作入口、筛选条件、JSON 元数据格式及适用版本（Business Plus、Enterprise Standard/Plus、Education 系列等）。

**证据与限制：**仅覆盖开启对话历史的集成应用内对话；retention rules 与 litigation holds 等功能官方表示将在后续版本推出；API 支持在 UI 上线后 14 天内提供。

[原文](https://workspaceupdates.googleblog.com/2026/10/google-vault-now-supports-filtered-exports-for-Gemini-in-Workspace.html)
