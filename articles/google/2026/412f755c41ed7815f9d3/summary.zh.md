---
article_id: 412f755c41ed7815f9d3
source_content_hash: 5e3c3116ac9c19a90d163723f4ae97d7d2367e91a1594829f31eb8bf50dc4583
generated_at: '2026-11-16T11:31:42+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 5e3c3116ac9c19a90d16
source_anchor: A single Google Workspace environment can connect to multiple external
  Microsoft Teams tenants via OpenHub
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:41+00:00'
  source_content_hash: 5e3c3116ac9c19a90d163723f4ae97d7d2367e91a1594829f31eb8bf50dc4583
  reading_scope: full_text
---

# NextPlane OpenHub 支持 Google Chat 与外部 Teams 租户互通

博客宣布 NextPlane OpenHub 当时支持 Google Chat 与外部 Microsoft Teams 租户通信，涵盖在线状态、单聊、群聊、频道与空间、文件共享及发起会议和通话，一个 Workspace 环境可连接多个外部租户。服务采用专用单租户部署，可运行于客户自有 GCP 项目，使用客户管理的身份。双方通过既有 Google 和 Teams 管理控制台配置，无需单独的 OpenHub 管理控制台。

**阅读价值：**可用于评估跨公司项目、客户和供应商沟通方案，让不同平台用户协作，并在既有管理界面中维护连接。

**证据与限制：**需双方管理员同意并在各自平台注册企业应用，且另购 NextPlane 许可。当时适用于 Business 和 Enterprise 的 Starter、Standard、Plus 版本；部署便利和数据控制属于产品描述，未附独立安全或性能评测。

[原文](https://workspaceupdates.googleblog.com/2026/05/google-chat-external-interoperability-with-Microsoft-Teams-via-NextPlane-OpenHub-is-now-available.html)
