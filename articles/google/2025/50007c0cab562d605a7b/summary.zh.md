---
article_id: 50007c0cab562d605a7b
source_content_hash: 7fb7448befb89de8d4b93be211f8d5a904b5e94010fd9756554e21ccff2a5129
generated_at: '2026-11-16T11:38:56+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 7fb7448befb89de8d4b9
source_anchor: we've enhanced Drive Inventory Reporting to include more detailed permission
  information for files and folders
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:56+00:00'
  source_content_hash: 7fb7448befb89de8d4b93be211f8d5a904b5e94010fd9756554e21ccff2a5129
  reading_scope: full_text
---

# Google Drive 资产清单报告补充“我的云端硬盘”权限详情

博客介绍 Drive Inventory Reporting 的权限信息扩展：在通过 BigQuery 提供文件元数据的基础上，补充“我的云端硬盘”文件与文件夹的详细权限。管理员可对共享云端硬盘和“我的云端硬盘”文件统一查看权限是否继承、权限类型和用户主要角色三个字段。当时快速及定期发布域均已开放，终端用户无需操作。

**阅读价值：**可为管理员审查权限继承、用户角色和不同存储区域的访问配置提供统一数据，辅助识别访问风险及开展合规检查。

**证据与限制：**生成报告限 Enterprise Standard、Plus，Education Standard、Plus，Enterprise Essentials Plus 和 Cloud Identity Premium；报告覆盖的终端用户不受版本限制。文章介绍字段和适用范围，未证明能自动发现所有风险或保证合规。

[原文](https://workspaceupdates.googleblog.com/2025/02/google-drive-inventory-reporting-richer-insights.html)
