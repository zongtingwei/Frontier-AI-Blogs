# Google Apps 支持 2048 位 DKIM 密钥以防范邮件伪造

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-05-11

博客宣布 Google Apps 客户现在可以使用 2048 位 DKIM 密钥为邮件进行数字签名，并建议将其作为域内所有邮件的标准。文中说明 DKIM 自 2011 年起可供管理员设置，用于让收件方服务器验证邮件确实来自该域且未被篡改，并降低被收件方垃圾邮件过滤器拦截的概率；由于伪造工具增强，1024 位密钥已不够安全。

### 用途

管理员可按文中建议操作：未启用 DKIM 的在管理控制台直接设置 2048 位密钥；已用 1024 位的先确认 DNS 服务商是否支持 2048 位再升级，从而加强域名邮件的防伪造能力。

### 证据与限制

为 2016 年公告；部分域名注册商当时尚不支持 2048 位 DKIM 密钥，此类域仍可从下拉菜单选择 1024 位密钥签名。

[原文](https://workspaceupdates.googleblog.com/2016/05/getting-rid-of-spoofers-digitally-sign.html)
