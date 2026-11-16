# 通过 BIMI 扩展 Gmail 安全识别

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-05-03

在 2021 年引入 BIMI 后，Gmail 进一步为采用 BIMI 的发件人显示勾选图标。BIMI 要求发件人使用强身份验证并验证品牌标志，勾选图标旨在帮助用户区分合法发件人与冒充者。要为发往 Gmail 等平台的邮件使用 BIMI，组织需要采用 DMARC，并通过认证机构签发的 VMC 验证标志。

### 用途

可用于部署邮件身份认证和品牌标志验证，帮助收件人识别经过认证的发件来源。

### 证据与限制

博客描述的是识别辅助机制，没有声称能够消除垃圾邮件或冒充风险；启用 BIMI 需要满足 DMARC、VMC 等前置条件。

[原文](https://workspaceupdates.googleblog.com/2023/05/expanding-gmail-security-BIMI.html)
