---
article_id: bc907a9846d2e1647d93
source_content_hash: 10a90cfb1a741bc37e27382ebe81bf66fbda3b4ee6fdb9c9ebead791f2ff4796
generated_at: '2026-11-16T11:31:58+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 10a90cfb1a741bc37e27
source_anchor: The migration planning utility is available to provide migration timeline
  estimates and organize user data
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:57+00:00'
  source_content_hash: 10a90cfb1a741bc37e27382ebe81bf66fbda3b4ee6fdb9c9ebead791f2ff4796
  reading_scope: full_text
---

# Google Workspace 发布 Data import 企业迁移工具及规划工具

博客宣布 Data import 正式发布，可从管理控制台部署云原生迁移服务，将邮件、日历和联系人迁入 Workspace，无额外工具费用。官方称通过并行处理与改进算法提升迁移速度和保真度，并提供规划工具估算迁移时间、将用户数据分为速度优化批次；当时支持 Microsoft Exchange Online，OneDrive、SharePoint Online 和 Teams 尚属后续计划。

**阅读价值：**可用于评估从 Microsoft 365 迁往 Workspace 的实施方案，通过时间估算和分批规划安排企业迁移，并核算工具与基础设施支出。

**证据与限制：**执行迁移需要 Workspace 超级管理员权限，适用原文列出的版本。速度、准确性及成本节省属于官方产品陈述，未给出量化对照测试；无额外工具费用指迁移期间无额外 GCP 基础设施或第三方迁移工具许可费用，不代表全部迁移成本为零。

[原文](https://workspaceupdates.googleblog.com/2026/04/introducing-data-import-easier-faster-and-higher-fidelity-migration-to-Google-Workspace-at-no-additional-tool-cost.html)
