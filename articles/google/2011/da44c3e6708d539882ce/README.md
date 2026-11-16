# 通过非加密连接发送 Custom From 邮件

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2011.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2011-04-07

Gmail 当时支持通过未加密的 25 端口使用 Custom From 和出站中继连接。无法支持 SSL/TLS 的设备和服务器可以使用该方式连接 Gmail 服务器，配置新自定义地址邮件连接时选择端口 25。

### 用途

可用于连接不支持 SSL/TLS 的旧设备或服务器，并配置 Gmail 的自定义发件地址连接。

### 证据与限制

该方式使用未加密端口 25，博客未说明安全影响、身份验证细节或投递结果；功能当时面向 Rapid Release 轨道和列出的 Google Apps 版本。

[原文](https://workspaceupdates.googleblog.com/2011/04/send-custom-from-messages-via-unsecured.html)
