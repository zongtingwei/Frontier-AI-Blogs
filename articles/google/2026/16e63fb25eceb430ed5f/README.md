# Google Calendar 数据防泄漏策略正式发布

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-03

博客宣布 Google Calendar 的数据防泄漏功能由测试版转为正式发布，可扫描活动标题、描述和地点中的信用卡号、身份证明号码等敏感内容。管理员可选择审计、警告或阻止创建及更新，规则按活动组织者或日历所有者所属组织单位应用。网页端通过弹窗反馈；Android、iOS 或 Calendar API 的会议更新被阻止时，用户会收到解释违规原因的邮件。

### 用途

可用于将敏感信息检查纳入会议邀请流程，并根据组织需要配置记录、提醒或拦截措施。

### 证据与限制

功能默认关闭，可按组织单位或群组启用，无用户端设置。当时适用 Enterprise Standard/Plus、Education Fundamentals/Standard/Plus、Enterprise Essentials 和 Frontline Standard/Plus；自2026年6月3日起逐步推出，最长15天可见。正文未报告检测准确率。

[原文](https://workspaceupdates.googleblog.com/2026/05/data-loss-prevention-policies-for-Google-Calendar-now-available-in-GA.html)
