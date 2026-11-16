# 文件附件与邻近匹配的数据防泄漏规则正式发布

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-03

博客宣布面向非 Workspace 文件附件及关联邻近条件的 DLP 规则正式发布，支持按文件名、扩展名、常见或自定义 MIME 类型及系统文件类别匹配，并扫描 Gmail、Drive 和 Chat 的附件。管理员还可结合预定义数据类型、正则表达式或词表，设置匹配内容间最长1000字符的距离，例如识别相距100字符以内的银行账号与路由号码。官方称上下文匹配有助于减少误报。

### 用途

可用于限制特定文件格式的共享，或结合敏感字段之间的距离构建更有针对性的财务信息保护规则。

### 证据与限制

减少误报是官方功能说明，未附量化评测。功能由管理员配置，无用户端设置；当时适用 Enterprise Standard/Plus、Education Fundamentals/Standard/Plus、Enterprise Essentials 和 Frontline Standard/Plus，自2026年5月27日起逐步推出，最长15天可见。

[原文](https://workspaceupdates.googleblog.com/2026/06/new-data-loss-prevention-capabilities-for-file-attachments-and-proximity-conditions-are-generally-available.html)
