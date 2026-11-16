# Google Workspace 管理控制台新增 AppSheet 访问控制设置

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-12-02

博客介绍当时于 2020 年 12 月 14 日起，Google Workspace 管理员可在管理控制台的 Additional Google services 部分看到新的 AppSheet 控制项，可在域名、组织部门（OU）、群组或用户级别启用或禁用用户访问。新控制的默认值取决于“管理未单独受控服务的访问”设置及是否有 AppSheet 付费订阅，例如已付费订阅时默认对所有人开启。关闭该服务会禁用所有应用创建者和用户的访问并停止应用运行，管理员可通过 Token Audit Log 查询组织内使用 AppSheet 的用户。

### 用途

管理员可据此了解各默认配置情形、影响通知邮件的发送条件（2021 年 1 月 5 日前）、关闭服务的影响，以及在 Reports > Audit Log > Token 中筛选 Application name 为 AppSheet 查找使用者。

### 证据与限制

博客描述的是 2020 年 12 月至 2021 年 2 月间的发布进度（其间曾于 2021 年 1 月 12 日暂停、2 月 8 日恢复，2 月 25 日宣布完成），不反映当前产品状态；适用范围限定于所列 Google Workspace 和 G Suite 订阅版本。

[原文](https://workspaceupdates.googleblog.com/2020/11/admin-control-appsheet.html)
