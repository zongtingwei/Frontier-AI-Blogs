---
article_id: d6175833cd4b5a214b91
source_content_hash: 08e3f2a15ced8ac438c8dfd1af6d58447061ffec40a86dda764e6e095ba184fc
generated_at: '2026-11-16T11:44:25+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 08e3f2a15ced8ac438c8
source_anchor: admins can import sensitive, encrypted files from third-party storage
  using Client-side encryption
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:44:25+00:00'
  source_content_hash: 08e3f2a15ced8ac438c8dfd1af6d58447061ffec40a86dda764e6e095ba184fc
  reading_scope: full_text
---

# Drive API 测试版支持客户端加密文件导入

针对部分 Google Workspace 版本，管理员可以通过 Drive API 从第三方存储批量导入敏感的加密文件，并使用客户端加密保持内容机密。符合条件的管理员需申请测试版，获准后会收到使用 Drive API 导入客户端加密文档的详细说明；博客称该功能还在接收申请并逐步将客户加入许可名单。

**阅读价值：**可用于把第三方存储中的敏感内容迁移到 Google Drive，同时保留客户端加密，支持数据主权和合规场景下的批量导入。

**证据与限制：**这是测试版，需要申请并获准；仅适用于 Google Workspace Enterprise Plus、Education Standard 和 Education Plus；博客未给出实际迁移规模、性能或安全效果的独立验证；终端用户无需操作。

[原文](https://workspaceupdates.googleblog.com/2023/07/import-files-to-google-drive-with-client-side-encryption-using-the-drive-api-beta.html)
