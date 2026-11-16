# 受管第三方应用支持企业数据流转与个人账号隔离

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-03

博客介绍对企业 Workspace 账号数据传输限制的调整：允许数据流向获授权的受管第三方应用，同时阻止流入同一受管 Google 应用内的个人账号或未受管个人应用。示例中，企业 Gmail 的客户邮箱地址可粘贴到受管 CRM，却不能粘贴到个人 Gmail。该功能默认关闭，管理员可按组织单位启用，并通过 MDM 提供商的 iOS AppConfig 对各 Workspace 应用落实限制。

### 用途

可供管理员配置企业邮件与受管 CRM 等应用间的数据流转，同时维持企业数据与个人账号之间的边界。

### 证据与限制

正文描述 iOS AppConfig 管理场景，无用户端设置；当时适用 Enterprise Standard/Plus、Education Standard/Plus、Frontline Standard、Enterprise Essentials Plus 和 Cloud Identity Premium。示例展示预期行为，未提供独立安全验证。

[原文](https://workspaceupdates.googleblog.com/2026/06/enhanced-data-protection-for-managed-third-party-apps.html)
