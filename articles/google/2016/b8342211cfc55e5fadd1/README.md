# Google Apps Password Sync (GAPS) 1.6 版更新

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-07-06

博客介绍 GAPS 1.6 版的新增功能与修复：新增对 Windows Server Core 2008/2012 的支持（Core 安装需用服务账号认证）、支持命令行安装和配置、LDAP 配置可用 GAPS 服务安全上下文而无需提供 AD 管理员凭据、新增崩溃报告（仅存于 GAPS 服务器，不上传 Google），并停止支持 Windows Server 2003。修复包括 OAuth 访问令牌刷新时的网络超时和 5xx 错误重试，以及非域管理员无法再启动配置向导等。

### 用途

管理员可了解是否需要下载更新版本，以及 Core Server 安装、命令行部署和服务账号认证等配置方式的变化。

### 证据与限制

仅影响管理员，官方要求管理员执行操作（下载最新版本）；描述为当时的版本功能。

[原文](https://workspaceupdates.googleblog.com/2016/07/updated-version-v16-of-google-apps.html)
