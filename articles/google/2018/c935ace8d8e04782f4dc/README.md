# G Suite 一步导出组织数据

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-05-11

G Suite 新增 Data Export 功能，超级管理员可在 Admin console 的 Tools 中发起导出，涵盖组织内所有用户的 Gmail、Google Contacts、Google Docs 等核心服务数据。导出完成后，管理员会收到指向 Google Cloud Storage 存档的邮件，数据可下载为多种格式并保留 30 天。该功能要求超级管理员账号创建超过 30 天且启用两步验证，其他管理员会收到通知并在审计日志中留下记录；超过 1,000 名用户的域默认关闭此功能。

### 用途

适合组织迁移、合规留档、灾备或集中备份时批量获取全域 G Suite 数据，也可通过 Data Export 工具访问存档并下载。

### 证据与限制

仅超级管理员可发起和访问组织级存档；大于 1,000 名用户的域需联系 Google Cloud 支持临时启用；存档在 Google Cloud Storage 中 30 天后永久删除。博客介绍的是当时 G Suite 的功能和发布条件。

[原文](https://workspaceupdates.googleblog.com/2018/05/export-all-your-g-suite-data-in-one-step.html)
