---
article_id: c2b2087019496a13cac4
source_content_hash: 158f7fcfdc6c11484e66bf7d092fc34f4509bbb6963a8b5dc1cbb71751207063
generated_at: '2026-11-16T11:47:05+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 158f7fcfdc6c11484e66
source_anchor: you can use that CSV file to specify the status of each app
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:47:05+00:00'
  source_content_hash: 158f7fcfdc6c11484e66bf7d092fc34f4509bbb6963a8b5dc1cbb71751207063
  reading_scope: full_text
---

# 批量配置第三方应用访问控制

博客介绍管理员可下载已访问和已配置应用的 CSV，在文件中为每个应用指定 trusted、blocked 或 limited 状态，再上传回 Admin console 批量更新。入口位于 Security > API Controls > App Access Controls，可减少逐个设置应用政策的时间。

**阅读价值：**适合组织集中审查第三方应用，按统一策略批量调整其访问 Google Workspace 数据的权限。

**证据与限制：**功能当时通过 Rapid Release 和 Scheduled Release 逐步发布，适用于列出的 Google Workspace、旧版 G Suite 和 Cloud Identity Pro 客户，不适用于 Essentials。

[原文](https://workspaceupdates.googleblog.com/2022/10/configure-app-access-control-in-bulk.html)
