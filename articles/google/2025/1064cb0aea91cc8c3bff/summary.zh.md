---
article_id: 1064cb0aea91cc8c3bff
source_content_hash: c7202ad492e3d2d9e5433464b935e6a7398f15fce4e0c47005ad80370c98741c
generated_at: '2026-11-16T11:36:46+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: c7202ad492e3d2d9e543
source_anchor: This tool can be run on Windows machines and supports migration from
  Microsoft on-premises Exchange servers.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:36:46+00:00'
  source_content_hash: c7202ad492e3d2d9e5433464b935e6a7398f15fce4e0c47005ad80370c98741c
  reading_scope: full_text
---

# 旧版迁移服务停止支持本地 Microsoft Exchange 新迁移

博客公告，自2025年5月31日起，旧版 Data Migration Service 停止支持从本地 Microsoft Exchange 服务器发起邮件、日历和联系人数据迁移，已在进行的迁移可继续完成。官方建议管理员改用可在 Windows 机器上运行的 Google Workspace Migration for Microsoft Exchange（GWMME）；Office 365 在线来源则可使用新版数据迁移服务中的 Exchange Online 迁移工具。

**阅读价值：**帮助管理员按本地服务器和在线来源区分迁移路径，并在旧服务停止接受新任务前安排工具切换。

**证据与限制：**该变更涉及所有 Workspace 客户的相关迁移流程，终端用户无需操作。文章没有提供迁移速度、完整性测试或具体部署步骤，也未表示正在进行的迁移会被中止。

[原文](https://workspaceupdates.googleblog.com/2025/05/upcoming-changes-for-microsoft-exchange-migrations.html)
