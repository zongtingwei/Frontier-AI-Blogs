---
article_id: 68813f6a65a1f9ab4926
source_content_hash: ad3065550c7460dac027fee88ce5905c324cdbc27701e7cdcc17c0e7a525381e
generated_at: '2026-12-23T01:39:09+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ad3065550c7460dac027
source_anchor: can view and test telemetry destinations but can’t change them
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:09+00:00'
  source_content_hash: ad3065550c7460dac027fee88ce5905c324cdbc27701e7cdcc17c0e7a525381e
  reading_scope: full_text
---

# Console API 密钥权限调整：仅可查看与测试遥测目的地

博客介绍 Console API 密钥（包括 Admin API 密钥）的权限变更：现在只能查看和测试遥测目的地，不能再添加、修改或删除。进行这些更改需使用 Console 中的 OpenTelemetry 设置、以管理员身份运行 ant auth login --admin --profile otel-setup，或使用服务账号的 org:admin token。

**阅读价值：**帮助管理员了解 API 密钥权限边界，配置或修改遥测目的地时选择正确的操作途径。

**证据与限制：**仅为当时官方 changelog 的权限说明，具体命令用法需以最新官方文档为准。

[原文](https://claude.com/changelog/api-keys-view-telemetry-destinations)
