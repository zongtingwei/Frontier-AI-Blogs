---
article_id: 6b5b6ac8b9f01eda0314
source_content_hash: 188663b4fd9cb92beebb305f227ed92dcf447915614f740d802c0ea4c2fc7c8a
generated_at: '2026-11-16T11:34:42+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 188663b4fd9cb92beebb
source_anchor: Delta updates are available to migrate newly added or updated files.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:40+00:00'
  source_content_hash: 188663b4fd9cb92beebb305f227ed92dcf447915614f740d802c0ea4c2fc7c8a
  reading_scope: full_text
---

# Dropbox 文件迁移至 Google Drive 服务进入公开测试

博客介绍，新的 Data Migration Service 当时以公开测试形式支持将 Dropbox 企业账户中的文件、文件夹及相关权限复制到 Google Drive。管理员可指定来源用户或团队文件夹、目标 MyDrive 或共享云端硬盘，以及需复制权限的用户和群组；每次最多迁移100个 Dropbox 用户或团队文件夹。服务提供迁移与跳过数量报告、可导出的排错报告及新增或更新文件的增量迁移，2025年11月10日起逐步推出，最长15天可见。

**阅读价值：**为组织迁移提供批次规模、目标位置和权限映射的规划依据，并可利用进度报告与增量更新检查迁移过程。

**证据与限制：**当时为公开测试，来源要求 Dropbox 企业账户。适用范围为公告列出的 Business、Enterprise、Essentials、Education 系列指定版本及 Nonprofits；原文未给出迁移速度、成功率或全部权限兼容性验证。

[原文](https://workspaceupdates.googleblog.com/2025/11/migrate-files-from-dropbox-to-google-drive.html)
