---
article_id: 4927c43c49df6a4e2efb
source_content_hash: f4e9f0a294e193cdb43001ba8f9fa21cba7e6a66ead12c758d55f5e66bf90dca
generated_at: '2026-12-11T03:01:03+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: f4e9f0a294e193cdb430
source_anchor: you can now break down usage by tags, such as client
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-11T03:01:03+00:00'
  source_content_hash: f4e9f0a294e193cdb43001ba8f9fa21cba7e6a66ead12c758d55f5e66bf90dca
  reading_scope: full_text
---

# 第三方云端 Cowork 用量标签进入 beta

博客当时介绍，在第三方云端运行 Claude Desktop 的组织可按 Cowork 项目成员填写的标签（如 client）拆分用量。管理员需在 Claude Desktop 配置的 usageTags 键中定义标签，遥测收集器随后会随项目用量收到标签值；还可设置可选值列表，并要求创建项目前必须填写标签。

**阅读价值：**便于按客户等自定义维度归集 Cowork 用量，并将标签值接入现有遥测收集流程。

**证据与限制：**该功能当时处于 beta，原文仅说明适用于在第三方云端运行 Claude Desktop 的组织。

[原文](https://claude.com/changelog/usage-tags-desktop-third-party-clouds-beta)
