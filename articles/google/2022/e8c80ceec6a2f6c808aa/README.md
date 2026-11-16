# 安全调查工具显示 Gmail 代理用户活动

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-03-18

博客介绍，管理员现在可在 Security Investigation Tool 中查看邮件投递后的代理用户操作，包括打开、回复、标记未读、移动到垃圾箱或收件箱、点击链接或附件，以及下载附件。日志可区分实际执行操作的代理用户与账户所有者。

### 用途

管理员可在 Gmail log events 中使用 Delegate 和 Has delegate 列，核查调查或审计中的具体操作主体。

### 证据与限制

功能适用于 Google Workspace Enterprise Standard、Enterprise Plus、Education Standard 和 Education Plus；其他列出的套餐及旧版 G Suite Basic、Business 不支持。

[原文](https://workspaceupdates.googleblog.com/2022/03/gmail-delegate-logging-security-investigation-tool.html)
