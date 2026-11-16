# G Suite 新增员工 ID 登录验证挑战

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-07-03

博客介绍 G Suite 推出新的登录验证方式：用户登录时可能被要求提供员工 ID，以防范账号劫持，因为员工 ID 较难被猜测或钓鱼。管理员可通过三种方式录入员工 ID：直接上传到管理控制台、用 Google Cloud Directory Sync 从 Active Directory 或 LDAP 拉取、或用 Admin SDK Directory API 填入 externalIds[].type 的 organization 字段；该挑战默认关闭，需在管理控制台开启。已启用两步验证的用户不会收到此挑战。

### 用途

帮助管理员评估是否启用员工 ID 登录挑战，并了解部署前提（需先录入员工 ID）和通知用户的注意事项。

### 证据与限制

这是 2018 年 7 月的产品更新公告，描述当时 G Suite 功能；是否适用现版本需查阅官方文档确认。

[原文](https://workspaceupdates.googleblog.com/2018/07/employee-id-login-challenge-g-suite.html)
