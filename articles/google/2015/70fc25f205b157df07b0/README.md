# 密码变更后自动撤销 OAuth2 令牌

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2015.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2015-12-02

博客介绍一项当时的安全策略：用户或管理员修改密码后，部分产品的 OAuth2 令牌会被撤销，设备和应用需重新认证才能继续访问数据。受影响示例包括 Gmail、Google Calendar、GASMO 及使用部分 Google APIs 的应用；所有密码变更方式都可能触发撤销。

### 用途

适合管理员评估定期改密对移动设备、同步客户端和 API 应用的影响，并提前安排重新认证提示。

### 证据与限制

文末说明该发布后来于 2016 年 2 月取消，并于 2016 年 9 月 21 日公布修订版；受影响范围需以当时 Help Center 的端点和 scope 列表为准，博客未给出实际中断比例。

[原文](https://workspaceupdates.googleblog.com/2015/12/increased-account-security-via-oauth2.html)
