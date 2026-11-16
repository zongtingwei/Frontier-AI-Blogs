---
article_id: 4bbf589a6091cf4d82b6
source_content_hash: 4bf1907280aa09b7fd3ec5471b34d8c6162510acfc6ffdf2c5653dd5c1989f35
generated_at: '2026-11-16T11:35:44+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 4bf1907280aa09b7fd3e
source_anchor: This includes the preservation of records in a non-rewritable, non-erasable
  (WORM) format
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:43+00:00'
  source_content_hash: 4bf1907280aa09b7fd3ec5471b34d8c6162510acfc6ffdf2c5653dd5c1989f35
  reading_scope: full_text
---

# Google Drive 与 Calendar 增加支持 FINRA 合规的归档方案

博客介绍支持 FINRA 合规的 Drive 与 Calendar 归档方案，并说明不可重写、不可擦除的 WORM 记录保存及相关监管规则支持。Drive 超级管理员可结合 Data Export 与 AODocs，将指定组织部门、群组或用户的数据归档至 GCS，并按标签筛选；Calendar 可按部门或群组启用第三方归档，通过邮件发送受监控日历的事件变更及用户在其他可编辑日历上的操作，附带操作者和时间戳。

**阅读价值：**可用于设计金融机构的文档保存与日历操作留痕流程，明确 Drive 导出范围、Calendar 监控范围和第三方归档接入方式。

**证据与限制：**这是官方产品与合规支持说明，不代表任何部署自动满足全部监管要求；需配置并接入相关归档方案。当时面向具备 Assured Controls 和 Assured Controls Plus 的 Enterprise Plus 客户，自2025年6月30日起逐步推出，功能可见性最长需15天。

[原文](https://workspaceupdates.googleblog.com/2025/06/google-workspace-finra-compliance-for-google-drive-and-calendar.html)
