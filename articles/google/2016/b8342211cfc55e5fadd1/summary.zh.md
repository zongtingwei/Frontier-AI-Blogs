---
article_id: b8342211cfc55e5fadd1
source_content_hash: f457e231efcfbb52615fa04be0dc3216e3968a671344286d5b172458d3b534f4
generated_at: '2026-11-16T12:44:13+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: f457e231efcfbb52615f
source_anchor: GAPS can now be installed and configured from the command line
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:12+00:00'
  source_content_hash: f457e231efcfbb52615fa04be0dc3216e3968a671344286d5b172458d3b534f4
  reading_scope: full_text
---

# Google Apps Password Sync (GAPS) 1.6 版更新

博客介绍 GAPS 1.6 版的新增功能与修复：新增对 Windows Server Core 2008/2012 的支持（Core 安装需用服务账号认证）、支持命令行安装和配置、LDAP 配置可用 GAPS 服务安全上下文而无需提供 AD 管理员凭据、新增崩溃报告（仅存于 GAPS 服务器，不上传 Google），并停止支持 Windows Server 2003。修复包括 OAuth 访问令牌刷新时的网络超时和 5xx 错误重试，以及非域管理员无法再启动配置向导等。

**阅读价值：**管理员可了解是否需要下载更新版本，以及 Core Server 安装、命令行部署和服务账号认证等配置方式的变化。

**证据与限制：**仅影响管理员，官方要求管理员执行操作（下载最新版本）；描述为当时的版本功能。

[原文](https://workspaceupdates.googleblog.com/2016/07/updated-version-v16-of-google-apps.html)
