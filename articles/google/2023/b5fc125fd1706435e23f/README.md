# 在 Admin console 直接配置 Android 零接触设备

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-10-02

Google 将 Android Zero-Touch iFrame 集成到 Admin console，管理员可直接为企业自有零接触设备设置 Workspace 配置，并关联或解除 Workspace 与零接触账户的绑定。一个 Workspace 账户可关联多个零接触账户，但一个零接触账户只能关联一个 Workspace 账户；设备会按配置注册到 Google endpoint management，用户即使恢复出厂设置也不能绕过。

### 用途

管理员和企业移动管理伙伴可减少需要使用的门户和 API，并集中处理自动注册配置。查看设备清单、创建多个自定义配置或逐台设置时，仍应使用 Zero-Touch customer portal。

### 证据与限制

设备使用 CloudDPC 作为管理代理；公告仅说明指定 Workspace 版本和 Cloud Identity Premium 的可用性，未报告部署成功率或运营效果。

[原文](https://workspaceupdates.googleblog.com/2023/10/configure-android-zero-touch-devices-from-admin-console.html)
