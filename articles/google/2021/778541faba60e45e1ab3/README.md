# Gmail IMAP 管理员控制功能增强

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-03-02

博客介绍管理员可在管理控制台中分别启用 Gmail IMAP 和 Gmail POP，并按应用粒度控制 IMAP 访问。新增 OAuth ID 白名单选项，指定用户允许使用的 IMAP 客户端；默认允许所有 IMAP 客户端，且仅支持 OAuth 的客户端可被限制。该功能默认关闭，可在域或组织部门级别启用，2021年3月2日起逐步推出。

### 用途

管理员可据此收紧或细化邮件客户端的 IMAP/POP 访问策略，例如只允许设备默认邮件应用，降低未授权客户端接入风险。

### 证据与限制

功能默认关闭，需管理员手动启用；仅支持 OAuth 的 IMAP 客户端才能被限制；面向特定 Google Workspace 和 G Suite 版本，Google Workspace Essentials 客户不可用；最终用户无独立设置项。

[原文](https://workspaceupdates.googleblog.com/2021/03/enhanced-admin-controls-for-gmail-imap.html)
