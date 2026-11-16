---
article_id: c2b097aba503108a47e4
source_content_hash: 9f817af5e5139f68097d131b53f2abe765eee08e515a0b5fdeca9ba09236d2a4
generated_at: '2026-11-16T11:46:50+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 9f817af5e5139f68097d
source_anchor: When enabled, users can preview or download client-side encrypted files
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:46:50+00:00'
  source_content_hash: 9f817af5e5139f68097d131b53f2abe765eee08e515a0b5fdeca9ba09236d2a4
  reading_scope: full_text
---

# 在 Android 和 iOS 版 Google Drive 中预览或下载客户端加密文件

博客介绍部分 Google Workspace 版本的管理员可更新客户端加密配置，使 Android 和 iOS 版 Drive 支持预览或下载客户端加密文件。支持 Google Drive 可处理的文件类型，包括 Microsoft Office 和 PDF，但当时不支持 Google Docs、Sheets 和 Slides；管理员需要在身份提供商设置中加入新的 Drive Android & iOS Client ID。

**阅读价值：**适合在移动设备上访问客户端加密的 Office 和 PDF 文件，同时延续组织的客户端加密配置。

**证据与限制：**管理员配置仅面向 Enterprise Plus、Education Standard 和 Education Plus；终端用户功能虽列为面向所有 Workspace 及旧版 G Suite 客户，但必须先完成 CSE 配置。Google Docs、Sheets、Slides 尚不支持，Google identity 支持计划在未来版本提供。

[原文](https://workspaceupdates.googleblog.com/2022/10/preview-download-client-side-encrypted-files-drive-android-ios.html)
