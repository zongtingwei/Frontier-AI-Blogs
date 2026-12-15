---
article_id: 4f3ab5d27c13b80a7057
source_content_hash: ab0ebe182eb601ab6619e98f4a46ff83446e3b4b339b71805349112df282d978
generated_at: '2026-12-15T03:51:58+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: ab0ebe182eb601ab6619
source_anchor: Enterprise organizations can now delete Claude Tag sessions, along
  with their
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-15T03:51:57+00:00'
  source_content_hash: ab0ebe182eb601ab6619e98f4a46ff83446e3b4b339b71805349112df282d978
  reading_scope: full_text
---

# Enterprise 组织可删除 Claude Tag 会话

博客介绍，Enterprise 组织当时可删除 Claude Tag 会话及其 transcript，并在 Organization settings > Data and privacy 设置 Retention period for Claude Tag sessions，以删除闲置超过该期限的会话。对于 Slack 中启动的单个会话，可携带其 ID 向 beta Compliance API 端点发送 DELETE 请求；删除会停止其中仍在运行的工作，未保存输出将丢失，且会话无法恢复。

**阅读价值：**企业管理员可用保留期限控制闲置会话及其记录的留存，也可通过指定 API 删除单个 Slack 会话，执行前需保存所需输出。

**证据与限制：**删除能力仅明确面向 Enterprise 组织，单会话删除仅说明 Slack 来源且依赖 beta Compliance API；操作不可恢复，并会中断运行中工作和丢失未保存输出。

[原文](https://claude.com/changelog/delete-claude-tag-sessions)
