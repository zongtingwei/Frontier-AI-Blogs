# Google Apps Password Sync 1.4 修复崩溃问题

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2015.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2015-06-17

博客介绍 Google Apps Password Sync 1.4，修复 GAPS 从 Active Directory 获取账户电子邮件地址属性失败后静默崩溃的问题。该问题当时仅在 Windows Server 2003 上被观察到，但官方仍建议无论 Windows Server 版本如何都升级。

### 用途

适用于使用 GAPS 与 Active Directory 同步账户的管理员，减少特定属性读取失败导致的无提示退出。

### 证据与限制

博客仅说明问题曾在 Windows Server 2003 上观察到，未给出其他版本是否受影响或更多修复内容。

[原文](https://workspaceupdates.googleblog.com/2015/06/updated-version-of-google-apps-password.html)
