# Gmail SMTP Relay 滥用检测更新

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-10-18

博客介绍 Gmail 检测到域内用户滥用 SMTP Relay 服务时，会向管理员发送受影响用户名单及排查步骤。管理员应扫描这些用户的所有设备并要求更改密码，以阻止继续滥用；文章强调垃圾邮件可能损害域名对其他邮件服务商的信誉并影响邮件流转。

### 用途

可作为管理员处理 SMTP Relay 账号泄露或滥发邮件事件的响应依据，帮助定位账户、执行设备扫描和密码轮换。

### 证据与限制

这是当时首次推出的滥用通知步骤，文章未说明检测准确率、误报率或后续防护机制；建议属于运维响应措施，不代表已证明能避免所有邮件信誉损害。

[原文](https://workspaceupdates.googleblog.com/2016/10/updates-to-gmails-smtp-relay-abuse.html)
