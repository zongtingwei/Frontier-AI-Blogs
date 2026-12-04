---
article_id: 515ee85aebcd46720e0a
source_content_hash: 097d8eadc3b9916b47c145dd266d6d19fd52adc7018e3f617f0ca5f8dcdee3d1
generated_at: '2026-12-04T12:17:06+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 097d8eadc3b9916b47c1
source_anchor: Turning it on takes effect right away and also turns on audit logging
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:05+00:00'
  source_content_hash: 097d8eadc3b9916b47c145dd266d6d19fd52adc7018e3f617f0ca5f8dcdee3d1
  reading_scope: full_text
---

# Compliance API 支持管理员自助启用

符合条件的独立 Claude API 或 Claude Platform on AWS 组织管理员，当时可在 Claude Console 的 Compliance 页面自行正式启用 Compliance API，无需联系 Anthropic 客户团队；启用立即生效并同时开启审计日志。随后需在 Claude API 创建新的 Admin API key，只有启用后创建的密钥才能读取 Activity Feed。

**阅读价值：**管理员可独立完成合规接口和审计日志配置，并明确读取活动记录所需的密钥创建顺序。

**证据与限制：**自助启用仅适用于符合条件的指定组织；读取聊天、文件和项目还需要 Claude Enterprise 组织，博客未说明具体资格审核方式。

[原文](https://claude.com/changelog/compliance-api-self-serve)
