# Workspace 在 iOS 上增强账号级数据共享控制

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-09-19

管理员现在可以在 iOS 设备上允许个人 Workspace 账号共享内容，同时阻止企业 Workspace 账号向个人应用发送数据。管理员还可通过 managed configuration，阻止来自未知来源（通常是非 Google Workspace 应用）的数据共享到 Gmail、Drive、Docs、Sheets 和 Chat 等个人 Workspace 账号。相关开关位于 Admin console 的 iOS 数据共享设置中，默认关闭工作数据发送阻止功能。

### 用途

适合企业按组织单位区分个人与企业账号的数据流向，限制工作数据进入个人或未知应用，并配合移动设备管理策略执行。

### 证据与限制

实际共享行为取决于管理员配置；原文未量化数据泄露风险下降幅度。功能范围限于列出的 Workspace 版本和 Cloud Identity Premium。

[原文](https://workspaceupdates.googleblog.com/2024/09/additional-ios-data-exfiltration-enhancements.html)
