# Gmail 会话视图调整消息串联回规则

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-03-29

博客介绍 Gmail 会话视图的串联回规则变化：在原有条件（回复关系，或同发件人/收件人、同主题、一周内）基础上，新增要求来信的 Reference 标头若存在，必须引用此前消息的 ID 才会串联。此后同发件人同主题的两封邮件若未显式互相引用，将不再被串为一封会话。功能默认开启，2019 年 3 月 29 日起逐步推出。

### 用途

对发送邮件通知系统的开发者有实用参考：说明如何设置相同主题和引用标头以确保通知在 Gmail 中串联，或用不同主题、唯一 References 值避免串联。

### 证据与限制

仅影响开启会话视图的用户；适用于 Gmail 网页版和移动应用；描述的是 2019 年的行为规则。

[原文](https://workspaceupdates.googleblog.com/2019/03/threading-changes-in-gmail-conversation-view.html)
