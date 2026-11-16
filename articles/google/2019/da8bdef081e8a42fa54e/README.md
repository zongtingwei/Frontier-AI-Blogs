# 管理员须在 2019 年 7 月 8 日前处理访问 Gmail 数据的第三方应用

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-06-12

博客介绍了针对通过 G Suite API 和 OAuth2 访问 Gmail 数据的第三方应用的新要求。2019 年 7 月 8 日后，未验证且未被管理员明确信任的应用将阻止新用户安装；7 月 8 日前已安装的应用可继续使用，除非管理员进一步限制 API 访问。

### 用途

管理员可借此盘点组织中的未验证应用，按需在 Admin console 的 API Permissions 中加入信任名单，并据此控制 Gmail 数据访问。

### 证据与限制

信任应用会允许其访问用户同意范围内、且被 API Permissions 限制的部分 G Suite 数据；Apps Script 和域内 App Maker 应用不在此次限制范围内。

[原文](https://workspaceupdates.googleblog.com/2019/06/third-party-apps-gmail-data.html)
