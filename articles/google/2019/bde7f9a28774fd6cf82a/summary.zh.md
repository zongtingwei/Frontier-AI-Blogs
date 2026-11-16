---
article_id: bde7f9a28774fd6cf82a
source_content_hash: fdabf8fd05ce10c82d9d2064c62fb7dbe2c35344952f91659d8c27aec5730b80
generated_at: '2026-11-16T12:50:14+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: fdabf8fd05ce10c82d9d
source_anchor: Select Manual Refresh to refresh the current data on your sheet or
  Auto Refresh to schedule a refresh every 4, 8, or 24 hours.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:50:14+00:00'
  source_content_hash: fdabf8fd05ce10c82d9d2064c62fb7dbe2c35344952f91659d8c27aec5730b80
  reading_scope: full_text
---

# 在 Google Sheets 中自动刷新 Salesforce 数据

博客介绍 Salesforce 数据连接器在 Sheets 中新增刷新方式。用户可手动刷新当前数据，或设置每 4、8、24 小时自动刷新，以减少重复配置和重新导入；该发布曾因问题延迟，2019 年 3 月 20 日起面向所有 G Suite 版本重新开始全面发布，默认开启。

**阅读价值：**适合将 Salesforce 销售线索或账户信息导入 Sheets 的团队，用定时刷新保持表格数据更新。

**证据与限制：**自动刷新依赖 Salesforce 数据连接器及相应配置；博客只说明刷新机制和发布安排，没有验证数据延迟、同步完整性或业务结果。

[原文](https://workspaceupdates.googleblog.com/2019/02/salesforce-data-connector-refresh.html)
