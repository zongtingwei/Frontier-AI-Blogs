---
article_id: 34736dd4fa459ccd4ef4
source_content_hash: bb49896b80612919e53de61e3728d0183c26805353fe29a5952b3b580a2e736a
generated_at: '2026-12-18T01:54:23+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: bb49896b80612919e53d
source_anchor: Live sharing covers just the queries the dashboard needs
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-18T01:54:22+00:00'
  source_content_hash: bb49896b80612919e53de61e3728d0183c26805353fe29a5952b3b580a2e736a
  reading_scope: full_text
---

# Claude Data 认证查询与实时共享正式发布

博客介绍，数据团队可认证已批准的官方查询供新仪表板复用，相关图表带有徽章；实时共享则让组织内打开共享仪表板的人通过分享者的数据连接查看结果，即使本人没有底层数据源权限，且仅覆盖仪表板所需查询。两项功能当时在 Team 默认开启，Enterprise 的认证查询定于2027年1月6日默认开启，实时共享默认关闭，但测试期已开启者保持开启。

**阅读价值：**认证查询有助于统一指标口径和复用受控分析，实时共享可分发仪表板结果而不要求每位查看者另配数据源访问。

**证据与限制：**仅适用于 Team 和 Enterprise 的 Claude Data，需仓库或 CRM 等数据连接器，支持网页、桌面和移动端；实时共享涉及按分享者连接展示结果，管理员可在 Organization settings > Artifacts 分别管理功能开关。

[原文](https://claude.com/changelog/claude-data-certified-queries-live-sharing-ga)
