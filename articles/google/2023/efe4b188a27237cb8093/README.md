# Google Calendar 移动端客户端加密正式可用

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-07-07

Google Calendar 移动端客户端加密在符合条件的 Workspace 版本中正式可用，支持 Android 和 iOS。启用后，日历事件描述、附件和 Meet 数据会在到达 Google 服务器前加密，组织可以控制加密密钥及访问密钥的身份服务；事件标题、时间和参与者仍使用标准加密。

### 用途

管理员可为受监管或有数据主权要求的组织配置移动端 Calendar 客户端加密，用户可在创建事件时通过盾牌图标启用加密内容。该设置适合需要控制密钥和身份提供商的日历协作场景。

### 证据与限制

博客说明该功能默认关闭，并且仅面向 Enterprise Plus、Education Standard 和 Education Plus。Android 当时已可用，iOS 从 2023 年 7 月 7 日起分阶段推出；用户必须登录身份提供商，管理员还需为 Android 和 iOS 客户端配置客户端 ID 与重定向 URL。

[原文](https://workspaceupdates.googleblog.com/2023/07/client-side-encryption-for-google-calendar-on-mobile.html)
