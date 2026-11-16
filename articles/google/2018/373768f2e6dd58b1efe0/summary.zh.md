---
article_id: 373768f2e6dd58b1efe0
source_content_hash: e1f823e689182d4a04084e4413a905e4a8a0071c1d36f852776bafb3bc31c287
generated_at: '2026-11-16T12:50:50+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: e1f823e689182d4a0408
source_anchor: Now you can also control access to projects that request the following
  scopes
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:50:49+00:00'
  source_content_hash: e1f823e689182d4a04084e4413a905e4a8a0071c1d36f852776bafb3bc31c287
  reading_scope: full_text
---

# 更细致控制组织内可运行的 Apps Script 项目

博客介绍 Admin console 的 G Suite API permissions 设置新增两类控制范围。管理员可限制请求高风险 Apps Script Runtime 作用域（如 UrlFetch、Container UI）的项目，也可限制请求 Apps Script API 作用域（如管理项目和部署）的项目，并通过白名单允许连接应用。

**阅读价值：**组织可据此收紧 Apps Script、App Maker 应用、插件及相关云项目的高风险权限访问，减少未经批准的项目运行范围。

**证据与限制：**这些设置控制的是请求特定 OAuth 作用域的项目，不能概括为阻止所有脚本；功能面向管理员，原文未提供具体默认策略或安全效果数据。

[原文](https://workspaceupdates.googleblog.com/2018/08/apps-script-projects.html)
