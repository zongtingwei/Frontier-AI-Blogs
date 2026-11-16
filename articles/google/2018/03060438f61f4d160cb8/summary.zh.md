---
article_id: 03060438f61f4d160cb8
source_content_hash: 4c4e9f417b25eb59b22295eb1cf21885428819ff2dff250c61b48ac5e140e422
generated_at: '2026-11-16T12:52:09+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 4c4e9f417b25eb59b222
source_anchor: We’re now extending the reach of this setting and making it applicable
  in domains that federate to another Identity Provider
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:52:09+00:00'
  source_content_hash: 4c4e9f417b25eb59b22295eb1cf21885428819ff2dff250c61b48ac5e140e422
  reading_scope: full_text
---

# SAML 域名新增会话时长控制

博客介绍，G Suite Business、Enterprise 和 Education 管理员可将 Google 服务的网页会话时长设置扩展到通过 SAML 联邦到其他身份提供商的域名。2018 年 5 月 7 日起，Google 将移除这类域名的基于会话 Cookie；若必须保留浏览器关闭即退出的行为，可配置浏览器退出时删除本地数据或部署 Chrome ephemeral mode。

**阅读价值：**管理员可用明确的会话时长替代不一致的临时 Cookie 行为，并按组织工作流设置安全策略。

**证据与限制：**设置适用于桌面网页会话及部分移动浏览器会话，不影响 Gmail 等原生移动应用；功能仅面向 Business、Enterprise 和 Education 版本。

[原文](https://workspaceupdates.googleblog.com/2018/04/session-length-controls-saml-domains.html)
