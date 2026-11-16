---
article_id: c2d73ee736e9945a1686
source_content_hash: db1d35b8e645a88ed0ae5d5e15032d31f6f6ded893af59ae64bd9e8aec365ff7
generated_at: '2026-11-16T11:37:15+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: db1d35b8e645a88ed0ae
source_anchor: makes it possible to build and maintain one app that works across multiple
  Workspace apps
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:37:15+00:00'
  source_content_hash: db1d35b8e645a88ed0ae5d5e15032d31f6f6ded893af59ae64bd9e8aec365ff7
  reading_scope: full_text
---

# Workspace 插件框架正式支持跨应用构建 Google Chat 应用

博客宣布使用 Workspace 插件框架构建 Google Chat 应用的能力结束开发者预览，正式开放，可维护一个覆盖 Chat、Gmail、Calendar、Drive 等应用的应用。Chat 中可实现链接预览、跨应用自动化、外部服务通知及数据整合；Lucid 已更新插件支持 Chat 内搜索和权限管理，其他合作方集成当时仍属预告，开发可采用 Apps Script 或 HTTP 服务。

**阅读价值：**适合规划跨 Workspace 应用的集成，复用单个应用提供聊天内操作、通知和外部数据访问；文中提供两类开发快速入门入口。

**证据与限制：**官方未量化维护成本下降。Asana、Figma、Miro 等后续集成不能视为当时已发布；用户安装受管理员策略约束，Chat 应用使用面向 Workspace、Individual 及个人账户，而开发资格表述为所有 Workspace 客户。

[原文](https://workspaceupdates.googleblog.com/2025/07/build-and-deploy-single-app-across-chat.html)
