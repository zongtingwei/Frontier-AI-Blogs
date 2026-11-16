---
article_id: b03b04dad6a9f62eab0e
source_content_hash: 723f10087543900163a571f8cc785d1fbbb387ba1231f5471fd37f255fc26e30
generated_at: '2026-11-16T11:52:36+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 723f10087543900163a5
source_anchor: Now, this feature is generally available for Google Drive, Docs, Sheets
  and Slides
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:52:36+00:00'
  source_content_hash: 723f10087543900163a571f8cc785d1fbbb387ba1231f5471fd37f255fc26e30
  reading_scope: full_text
---

# Google Workspace 客户端加密正式支持 Drive、文档、表格和幻灯片

Google Workspace 客户端加密从测试版扩展为 Drive、文档、表格和幻灯片的正式可用功能，并支持 Office 文件、PDF 等多种类型。管理员可选择 Flowcrypt、Fortanix、Futurex、Stormshield、Thales 或 Virtru 等密钥访问服务商，也可依据 API 规范自行构建服务；使用客户端加密时，Google 无法在没有密钥的情况下解密文件。

**阅读价值：**适用于需要由组织自行控制加密密钥、加强敏感或受监管数据保密性，并满足数据主权或合规要求的场景。

**证据与限制：**该功能当时默认关闭，仅适用于 Enterprise Plus 和 Education Plus；启用依赖密钥访问服务商或自建实现，博客没有提供独立的安全效果或合规结果评测。

[原文](https://workspaceupdates.googleblog.com/2022/03/stronger-data-security-and-privacy-with.html)
