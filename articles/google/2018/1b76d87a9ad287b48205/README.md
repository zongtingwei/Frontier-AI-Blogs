# 通过受管应用保护员工 iOS 设备上的企业数据

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-08-14

博客介绍当时针对启用高级移动设备管理的域，管理员可将 iOS 应用指定为“受管”：阻止应用数据备份到 iCloud、阻止未受管应用打开受管应用的文件，并可设置移除 MDM 配置文件时自动删除应用。用户需在 Google Device Policy 应用中确认；12 小时未处理会再次提醒，24 小时未处理则设备上任何位置都无法访问企业数据。管理状态同时影响受管应用中的个人和企业数据。

### 用途

管理员可据此配置 iOS 应用白名单的受管选项，并了解用户通知时间线（12/24 小时）与访问限制后果。

### 证据与限制

为 2018 年公告，适用于已启用高级移动设备管理的域，扩展推出可能超过 15 天；将受管应用改为未受管需用户先移除 Device Policy Payload Profile。

[原文](https://workspaceupdates.googleblog.com/2018/08/secure-corporate-data-on-employee-ios-devices-with-google.html)
