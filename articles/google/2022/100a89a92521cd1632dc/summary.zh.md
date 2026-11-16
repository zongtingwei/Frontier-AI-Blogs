---
article_id: 100a89a92521cd1632dc
source_content_hash: 9035643e708254beb067bc181179c52fbb398f3fe52b62fa8b65cfdb4b6fbe5a
generated_at: '2026-11-16T11:46:41+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 9035643e708254beb067
source_anchor: built-in controls ensure key migrations are performed safely
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:46:40+00:00'
  source_content_hash: 9035643e708254beb067bc181179c52fbb398f3fe52b62fa8b65cfdb4b6fbe5a
  reading_scope: full_text
---

# Client-side encryption 支持密钥迁移

Key Migration 允许管理员为 Google Workspace Client-side encryption 增加密钥服务或更换现有服务，并通过备份密钥和回滚控制降低迁移风险。管理员可将新密钥分配给组织单位或群组，再迁移由旧密钥加密的内容；博客称 Google 无法访问这些密钥。

**阅读价值：**适合需要轮换密钥、切换密钥服务提供商、从本地服务迁移到托管服务，或按组织政策管理加密内容的管理员。

**证据与限制：**功能仅面向 Enterprise Plus、Education Standard 和 Education Plus；博客描述的是当时的产品能力和可用范围，迁移仍需按帮助中心配置并验证。

[原文](https://workspaceupdates.googleblog.com/2022/11/add-or-migrate-key-services-for-client-side-encryption.html)
