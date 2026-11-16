# 提高 Gmail 限流信息可见性

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-08-27

博客说明，当 Gmail 因异常高的入站邮件速率触发限制并拒收邮件时，如果一小时内对同一收件人拒收至少 25 封邮件，系统可向管理员发送受影响用户及拒收数量清单。管理员需启用 rate-limiting email alert，并可结合 Email Log Search 排查原因和采取措施。

### 用途

帮助管理员识别哪些用户受到邮件限流影响，并结合日志搜索定位攻击或配置错误等可能原因。

### 证据与限制

通知只在管理员启用相关邮件告警后发送，阈值是单个收件人一小时内至少 25 封被拒邮件。文章没有说明告警能自动解除限流或恢复被拒邮件。

[原文](https://workspaceupdates.googleblog.com/2018/08/increased-visibility-into-rate-limiting.html)
