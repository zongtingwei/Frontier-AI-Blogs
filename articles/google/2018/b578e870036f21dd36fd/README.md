# G Suite 新增三项 Gmail 委派管理员权限

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-01-08

博客介绍 G Suite 超级管理员可将三项 Gmail 权限委派给普通用户而无需授予超级管理员身份：(1) 邮件日志搜索，用于追踪邮件投递、查看策略影响和识别连接服务器 IP；(2) 访问管理员隔离区，可放行或阻止被隔离邮件，但不能查看或修改隔离设置；(3) 访问受限隔离区，仅限用户所在审核组的隔离区。委派方式是在管理控制台的“管理角色”中创建新角色并选择 Services > Gmail 下的具体权限。

### 用途

帮助 G Suite 管理员将邮件安全运维（日志排查、隔离区审核）分配给非超级管理员，降低权限过度授予的风险。

### 证据与限制

发布于 2018 年 1 月，面向 Rapid 和 Scheduled 两个发布通道及所有 G Suite 版本，功能可见性完整推送需 1–3 天，仅影响管理员；为当时官方报告，现状以当前官方文档为准。

[原文](https://workspaceupdates.googleblog.com/2018/01/gmail-delegated-admin.html)
