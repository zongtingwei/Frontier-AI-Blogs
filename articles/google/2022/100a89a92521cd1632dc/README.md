# Client-side encryption 支持密钥迁移

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-11-10

Key Migration 允许管理员为 Google Workspace Client-side encryption 增加密钥服务或更换现有服务，并通过备份密钥和回滚控制降低迁移风险。管理员可将新密钥分配给组织单位或群组，再迁移由旧密钥加密的内容；博客称 Google 无法访问这些密钥。

### 用途

适合需要轮换密钥、切换密钥服务提供商、从本地服务迁移到托管服务，或按组织政策管理加密内容的管理员。

### 证据与限制

功能仅面向 Enterprise Plus、Education Standard 和 Education Plus；博客描述的是当时的产品能力和可用范围，迁移仍需按帮助中心配置并验证。

[原文](https://workspaceupdates.googleblog.com/2022/11/add-or-migrate-key-services-for-client-side-encryption.html)
