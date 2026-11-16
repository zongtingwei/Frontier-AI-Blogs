---
article_id: 259bbd3bb8aaef121085
source_content_hash: 85339e7c168ef42c72fe8f88fb0b8aba664a460e50df8e8ae9dd7f81445f13af
generated_at: '2026-11-16T11:42:58+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 85339e7c168ef42c72fe
source_anchor: allow any internal app, but still limit the installation of third-party
  apps
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:42:57+00:00'
  source_content_hash: 85339e7c168ef42c72fe8f88fb0b8aba664a460e50df8e8ae9dd7f81445f13af
  reading_scope: full_text
---

# 允许用户安装和运行所有内部 Marketplace 应用

Google Workspace 新增管理员设置，可允许用户安装和运行组织私有发布的所有内部 Marketplace 应用，同时继续限制第三方应用。该设置默认关闭，管理员可在 Admin console 的 Marketplace 应用设置中开启；使用 API 限制应用访问用户数据的组织还应检查 Trust internal apps 设置。

**阅读价值：**管理员可以一次性分发组织内部构建的应用和插件，减少逐个加入 allowlist 的维护工作，并保留对第三方应用的限制。

**证据与限制：**这是2023年10月发布的历史功能介绍；博客只说明逐步推出和适用范围，没有提供实际采用率或安全效果数据。

[原文](https://workspaceupdates.googleblog.com/2023/10/allow-users-to-install-and-run-internal-apps.html)
