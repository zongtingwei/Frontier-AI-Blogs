---
article_id: cb479f6c02556b099e3b
source_content_hash: 2cbf996b98bad78d58e02778cbe5804a51b14b62ad9f97f26da05ae85358c70d
generated_at: '2026-11-16T12:46:12+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 2cbf996b98bad78d58e0
source_anchor: moves email, calendar and contact data from Outlook
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:46:11+00:00'
  source_content_hash: 2cbf996b98bad78d58e02778cbe5804a51b14b62ad9f97f26da05ae85358c70d
  reading_scope: full_text
---

# Google Apps Migration for Microsoft Outlook：面向最终用户的数据迁移工具

博客介绍当时新推出的最终用户工具 Google Apps Migration for Microsoft Outlook，可将 Outlook 配置文件、PST 文件和 Exchange 账户中的邮件、日历和联系人数据迁移到 Google Apps。工具支持整体或分阶段导入、按日期筛选邮件、跳过垃圾邮件和已删除项、排除特定文件夹（需命令行工具）、监控进度、暂停续传，以及只导入新增数据的后续迁移。

**阅读价值：**适合计划从 Outlook 迁移到 Google Apps 的管理员和用户了解迁移功能范围和操作步骤：需在控制面板 Advanced Tools 中勾选允许用户使用 Email Migration API 上传邮件，再下载安装该工具执行迁移。

**证据与限制：**该工具当时仅适用于 Premier 和 Education Edition，语言为 US English。此为2010年5月的历史公告，不代表该工具今天仍可下载或使用。

[原文](https://workspaceupdates.googleblog.com/2010/05/migrating-from-microsoft-outlook-is-now.html)
