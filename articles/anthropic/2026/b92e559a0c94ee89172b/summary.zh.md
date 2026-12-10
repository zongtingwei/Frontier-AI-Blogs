---
article_id: b92e559a0c94ee89172b
source_content_hash: 10731eaf292f3a936a8a13b941aa93a6cc279660bd1f58d7f3a1573e012cbd59
generated_at: '2026-12-10T07:39:52+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 10731eaf292f3a936a8a
source_anchor: The IP Allowlist API is in beta for eligible Claude Enterprise and
  Claude Console organizations
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-10T07:39:51+00:00'
  source_content_hash: 10731eaf292f3a936a8a13b941aa93a6cc279660bd1f58d7f3a1573e012cbd59
  reading_scope: full_text
---

# IP Allowlist API 推出测试版

博客介绍当时可通过 Admin API 读取和替换组织的 IP 允许列表：先使用 GET /v1/organizations/ip_allowlist，并携带 admin-ip-allowlist-2026-10-22 测试版标头读取当前列表。该 API 面向符合条件的 Claude Enterprise 与 Claude Console 组织。

**阅读价值：**为企业将 IP 允许列表读取和替换纳入管理自动化提供明确端点、请求标头及文档入口。

**证据与限制：**功能当时处于 beta，仅适用于符合条件的组织，且测试期间可能变化；原文未说明其他操作方法或稳定性承诺。

[原文](https://claude.com/changelog/ip-allowlist-api-beta)
