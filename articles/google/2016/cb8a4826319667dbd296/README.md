# Google Drive 审计日志和 Reports API 增强

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-09-22

Google 改进了 Admin console 的 Drive 审计日志和 Reports API。域外用户访问或操作明确共享给个人或特定群组的文件时，日志会显示该用户及事件；对公开链接文件的域外操作则记录为匿名编辑事件。Reports API 还新增创建、编辑、查看和移入回收站等用户行为聚合统计。前两项功能仅面向 Google Apps Unlimited 和 Google Apps for Education 客户。

### 用途

管理员可用更具体的共享文件事件追踪外部访问，并通过 API 汇总组织内 Drive 使用行为。

### 证据与限制

外部用户身份显示和公开链接事件增强仅限文中列出的两个版本；新增聚合指标只能通过 Reports API 获取，且博客未说明数据保留期或精度。

[原文](https://workspaceupdates.googleblog.com/2016/09/better-google-drive-auditing-and.html)
