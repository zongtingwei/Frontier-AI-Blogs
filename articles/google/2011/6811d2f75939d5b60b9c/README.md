# Google Apps Directory Sync 发布性能与同步能力更新

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2011.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2011-06-30

新版 Google Apps Directory Sync 提供多项改进，官方报告整体同步速度提高约 7 至 14 倍，并新增 User Profiles 的 Suppressed Domain、givenName 和 familyName 的多 LDAP 属性支持。版本还为 Profile 和 Contact sync 的 serverbusy 错误增加请求限流，为 UserSync 增加挂起上限，并允许在 config-manager 界面清空缓存。

### 用途

目录同步管理员可用这些选项提升同步效率，处理 LDAP 属性映射、服务器繁忙重试、用户挂起限制和缓存维护。

### 证据与限制

7 至 14 倍是博客自报的整体同步改进范围，未说明测试环境、数据规模或基线；博客也未提供各功能的兼容性细节。

[原文](https://workspaceupdates.googleblog.com/2011/06/updated-version-of-google-apps_30.html)
