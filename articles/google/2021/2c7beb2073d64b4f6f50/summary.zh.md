---
article_id: 2c7beb2073d64b4f6f50
source_content_hash: 13483a9adce4340c6a2ddaf25a3a3b88049dacf248b2373a1b31987c083a832d
generated_at: '2026-11-16T12:45:58+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 13483a9adce4340c6a2d
source_anchor: We’re making it easier to identify, audit, and understand indirect
  group membership via the Cloud Identity Groups API.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:45:57+00:00'
  source_content_hash: 13483a9adce4340c6a2ddaf25a3a3b88049dacf248b2373a1b31987c083a832d
  reading_scope: full_text
---

# Cloud Identity Groups 成员可见性与层级 API 正式可用

Google 将 Cloud Identity Groups API 中的成员可见性和成员层级 API 从测试阶段推向正式可用，用于识别、审计和理解嵌套群组中的间接成员关系。API 可展示复杂群组结构，帮助管理员判断成员最终获得访问权限的原因，并支持有关添加或移除成员的决策。

**阅读价值：**管理员和开发者可用这些 API 查询嵌套群组、审计访问关系，并为群组治理或权限分析建立自动化工具。

**证据与限制：**功能仅适用于 Google Workspace Enterprise Standard、Enterprise Plus、G Suite Enterprise for Education 和 Cloud Identity Premium；其他列出的 Essentials、Business、基础版及部分教育和非营利版本不可用。文章说明的是 API 能力，不代表其自动改变权限或访问结果。

[原文](https://workspaceupdates.googleblog.com/2021/01/new-apis-view-google-group-membership-now-generally-available.html)
