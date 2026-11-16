# OAuth 2.0 令牌随密码修改撤销的安全策略更新

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-09-21

博客更新了此前宣布又暂缓的安全策略：当用户密码被修改时撤销 OAuth 2.0 令牌，初期仅限 mail scopes，排除 Apps Script 令牌，Google Apps Marketplace 安装的应用也不受影响。策略定于2016年10月5日生效，生效后第三方邮件应用（如 Apple Mail、Thunderbird）及含邮件权限的多权限应用和移动邮件应用在密码重置后需重新授权才能恢复同步。官方提醒不应仅依赖改密码保障账户安全。

### 用途

管理员可提前准备：通知使用第三方邮件应用的用户在改密码后需重新授权，并参考官方账户安全检查清单处理疑似失陷账户。

### 证据与限制

初期仅限 mail scopes；移动端第三方邮件应用的行为与 Gmail iOS/Android 应用要求一致；后续新增 scope 会提前通知；并非账户安全的完整方案。

[原文](https://workspaceupdates.googleblog.com/2016/09/update-increased-account-security-via.html)
