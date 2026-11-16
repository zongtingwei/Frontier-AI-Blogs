---
article_id: 89c5687649c256b3050c
source_content_hash: 4ea30844975e0d8a5065189ce6a4f8538b5d9c1187c316489dd68bd7a6352f6a
generated_at: '2026-11-16T12:48:21+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 4ea30844975e0d8a5065
source_anchor: The indirect membership visibility, membership hierarchy, and check
  APIs are part of the Cloud Identity Groups API
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:48:21+00:00'
  source_content_hash: 4ea30844975e0d8a5065189ce6a4f8538b5d9c1187c316489dd68bd7a6352f6a
  reading_scope: full_text
---

# Cloud Identity Groups API：审计嵌套群组成员关系

Google 推出 Cloud Identity Groups API 的开放测试版，提供间接成员可见性、成员层级和成员检查接口，用于识别直接与间接群组成员。管理员和开发者可据此审计复杂群组结构、核查资源访问范围，并将群组信息导出到支持 DOT 格式的可视化工具。

**阅读价值：**适合安全团队调查可疑账号的全部群组关系，管理员开展审计与合规核查，以及开发者生成嵌套群组层级图。

**证据与限制：**博客称该功能当时处于开放测试版，仅适用于 Enterprise Standard、Enterprise Plus、Enterprise for Education 和 Cloud Identity Premium；不适用于列出的 Essentials、Business、旧版 G Suite 及 Nonprofits 方案。

[原文](https://workspaceupdates.googleblog.com/2020/10/new-apis-view-visualize-google-group-membership.html)
