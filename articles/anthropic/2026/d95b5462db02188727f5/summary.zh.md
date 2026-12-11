---
article_id: d95b5462db02188727f5
source_content_hash: 5c349fdf4d3aa52bc4ad2f8413b354deb5411fe334fc1303b8da54c3bb2aea5b
generated_at: '2026-12-11T03:01:02+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 5c349fdf4d3aa52bc4ad
source_anchor: You can also approve or deny a request, and choose whether a denial
  also blocks the connector.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-11T03:01:02+00:00'
  source_content_hash: 5c349fdf4d3aa52bc4ad2f8413b354deb5411fe334fc1303b8da54c3bb2aea5b
  reading_scope: full_text
---

# 通过 Admin API 审核连接器请求

博客当时介绍，管理员可用 Admin API 列出组织连接器及请求并查看申请人，也可批准、拒绝请求，或在拒绝时阻止该连接器。读取接口支持 read:connectors、read:org_audit 或 read:compliance_org_data 权限范围，写入需 write:connector_requests。API 还支持设置和移除阻止项，所有变更都会记录到合规活动源。

**阅读价值：**便于组织将连接器请求审核、阻止策略和合规留痕纳入自动化管理流程。

**证据与限制：**这些连接器端点当时仅在 Enterprise 计划中处于 beta，HIPAA 组织不在适用范围内。

[原文](https://claude.com/changelog/admins-can-now-audit-connectors)
