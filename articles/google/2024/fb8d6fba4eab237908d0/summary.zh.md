---
article_id: fb8d6fba4eab237908d0
source_content_hash: d345f97d2b1ae1e4bc8c151e9c4251ebdfcc944e6f3b2e370396e388e7711c52
generated_at: '2026-11-16T12:44:51+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: d345f97d2b1ae1e4bc8c
source_anchor: This allows users to securely collaborate with external partners on
  sensitive Google Drive, Docs, Sheets, and Slides files
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:44:51+00:00'
  source_content_hash: d345f97d2b1ae1e4bc8c151e9c4251ebdfcc944e6f3b2e370396e388e7711c52
  reading_scope: full_text
---

# 客户端加密文件支持外部用户安全协作

Google 扩展 visitor sharing，使外部用户也能通过基于 PIN 码的方式协作处理客户端加密的 Drive、Docs、Sheets 和 Slides 文件。协作仍由加密密钥、身份验证和用户权限进行细粒度控制；管理员需要更新 IdP/KACLS 配置，开放外部参与者并指定可用的第三方身份提供商。

**阅读价值：**适合需要与外部合作伙伴共享敏感文档的组织，在保留客户端加密控制的同时提供访客协作，并可按域、组织单位或群组启用客户端加密。

**证据与限制：**可用范围仅列出 Enterprise Plus、Education Standard 和 Education Plus；外部访问依赖管理员更新 IdP/KACLS 配置及身份提供商设置，原文未说明协作内容的其他限制。

[原文](https://workspaceupdates.googleblog.com/2024/06/external-users-can-collaborate-on-cse-files.html)
