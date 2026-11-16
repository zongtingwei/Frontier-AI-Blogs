---
article_id: d65c1601d701412dea89
source_content_hash: ff8d16ce655ad5a58af0ddc9db579547e8a67cb83f70188f1886b53e6807432b
generated_at: '2026-11-16T11:39:25+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: ff8d16ce655ad5a58af0
source_anchor: super admins can now migrate all your files and folders, as well as
  their corresponding access permissions with shared members
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:39:25+00:00'
  source_content_hash: ff8d16ce655ad5a58af0ddc9db579547e8a67cb83f70188f1886b53e6807432b
  reading_scope: full_text
---

# OneDrive 文件迁移到 Google Drive 开放 beta

博客介绍 Admin console 中的 OneDrive 到 Google Drive 文件迁移服务，超级管理员每次最多可为 100 名用户迁移文件、文件夹及共享成员访问权限。管理员需连接源账号、设定用户范围并建立身份映射；控制台提供进度和错误报告，并支持 delta updates 迁移后续新增或更新的文件。

**阅读价值：**适合组织批量迁移 OneDrive 数据，保留共享权限，并通过报告和增量更新减少重复操作。

**证据与限制：**该功能当时处于 open beta，仅能由超级管理员执行；博客所述节省成本、减少中断等是产品用途说明，不是独立验证的结果，且 rollout 可能超过 15 天。

[原文](https://workspaceupdates.googleblog.com/2024/10/migrate-files-from-microsoft-one-drive-to-google-drive-open-beta.html)
