---
article_id: 447aff15a00ad923c39a
source_content_hash: eda8f70f3e7c0f83b29054482fd9409158cb73d4b397c85497880f85f5b9eb0d
generated_at: '2026-12-04T12:17:21+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: eda8f70f3e7c0f83b290
source_anchor: Claude Enterprise admins can manage member spend limits and approve
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:20+00:00'
  source_content_hash: eda8f70f3e7c0f83b29054482fd9409158cb73d4b397c85497880f85f5b9eb0d
  reading_scope: full_text
---

# Claude Enterprise 管理 API 支持支出限额

博客介绍，当时 Claude Enterprise 管理员可通过 Admin API 管理成员支出限额、批准或拒绝提高限额的请求，从而接入自有审批工具，这些功能已由公开测试转为正式可用。管理员可读取每名成员的有效限额及其来源、本月迄今支出，设置或清除个人覆盖限额；该 API 仅面向 Claude Enterprise 组织，Primary Owner 需创建带支出限额权限范围的 Admin API 密钥。

**阅读价值：**可将成员额度查询、个人覆盖和加额审批纳入企业自己的自动化审批流程，同时保留限额来源与月度支出信息。

**证据与限制：**仅适用于 Claude Enterprise 组织，并需 Primary Owner 配置相应权限的密钥；博客未提供接口端点、请求格式、默认额度或审批时效。

[原文](https://claude.com/changelog/spend-limits-api)
