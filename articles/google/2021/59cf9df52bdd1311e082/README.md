# Gmail 全面支持 BIMI 邮件品牌标识

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-07-12

博客宣布 Gmail 全面开放 Brand Indicators for Message Identification（BIMI）支持。已采用 DMARC 且完成图像验证的发件方，其验证徽标会显示在 Gmail 头像位置；该机制通过强身份验证和徽标验证帮助收件人判断邮件来源，并协助邮件安全系统过滤仿冒和钓鱼邮件。

### 用途

管理员可为发往 Gmail 等平台的邮件部署 BIMI，通过 DMARC 和经 VMC 验证的徽标增强来源识别。

### 证据与限制

徽标显示要求发件组织采用 DMARC，并取得由认证机构签发的 VMC；博客描述的是提高信任和过滤支持，不等于保证邮件安全或阻止所有钓鱼邮件。

[原文](https://workspaceupdates.googleblog.com/2021/07/BIMI-support-across-gmail.html)
