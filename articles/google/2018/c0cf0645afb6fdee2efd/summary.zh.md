---
article_id: c0cf0645afb6fdee2efd
source_content_hash: 6f16a131195efe7d649fc2cf631bdb640602a38742d126f538edeba4250524e4
generated_at: '2026-11-16T12:53:25+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 6f16a131195efe7d649f
source_anchor: changes made inside this folder will no longer sync to Drive
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:24+00:00'
  source_content_hash: 6f16a131195efe7d649fc2cf631bdb640602a38742d126f538edeba4250524e4
  reading_scope: full_text
---

# 旧版 Google Drive 桌面同步客户端 5 月 12 日停用的补充说明

博客详细介绍旧版 Drive 桌面同步客户端（Google Drive for Mac/PC）自 2018 年 5 月 12 日开始停用的具体事项。官方建议 G Suite 组织迁移到 Drive File Stream，非 G Suite 用户改用 Backup and Sync；停用为渐进式，可能数周才波及所有组织，但 5 月 12 日后文件更新可能停止同步，建议在此之前完成升级。客户端停用后本地 Google Drive 文件夹不会被删除，但更改不再同步；Drive File Stream 会将旧文件夹重命名为附加 (Not Syncing) 的名称（按界面语言本地化）并弹出对话框。官方提醒删除旧文件夹需谨慎，因其可能含未同步内容，并建议教育用户使用 Drive File Stream。

**阅读价值：**为管理员提供停用时间线、迁移方案选择、旧文件夹默认路径（Windows 与 macOS）和自动化清理注意事项。

**证据与限制：**为 2018 年 5 月的停用公告，涉及的是当时的客户端名称和行为，现产品已另有版本与命名。

[原文](https://workspaceupdates.googleblog.com/2018/05/important-additional-information-about.html)
