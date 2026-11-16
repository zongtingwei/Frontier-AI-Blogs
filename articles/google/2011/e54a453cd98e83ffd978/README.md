# Google Apps Connector for BlackBerry Enterprise Server 3.2.25 更新

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2011.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2011-05-10

博客介绍了 Google Apps Connector for BlackBerry Enterprise Server 3.2.25，新增在通过该连接器运行的 BlackBerry 设备上使用 Gmail “Send As”功能。启用方法是下载新版，并在 HKCU\Software\Google\Google Apps Sync\EmailSync 下创建 DWORD 键 SendAsEnabled，将值设为 1；博客同时提示 BlackBerry Enterprise Server 4.1.7 MR 3 的支持将于 7 月 2 日结束，建议规划升级到 5.0.2。

### 用途

适用于需要在 BlackBerry 设备上指定 Gmail “Send As”用户名的 Google Apps 管理员，可按原文配置注册表键并规划服务器版本升级。

### 证据与限制

原文没有说明该功能的安全影响、设备兼容性、配置失败处理或升级后的实际结果；7 月 2 日支持结束提示未注明年份，且仅针对博客所述历史版本。

[原文](https://workspaceupdates.googleblog.com/2011/05/updated-version-of-google-apps_10.html)
