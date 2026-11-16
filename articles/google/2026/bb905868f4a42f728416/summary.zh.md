---
article_id: bb905868f4a42f728416
source_content_hash: e427eeed22c964a340fb483a529d3997e0513e5c81ce28c6c9774374452b8177
generated_at: '2026-11-16T11:31:32+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: e427eeed22c964a340fb
source_anchor: Specific application-level policies will still take precedence, allowing
  for granular control where needed
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:31+00:00'
  source_content_hash: e427eeed22c964a340fb483a529d3997e0513e5c81ce28c6c9774374452b8177
  reading_scope: full_text
---

# 为 SAML 应用设置默认情境感知访问策略

博客介绍，管理员可为组织内 SAML 应用配置全局情境感知访问（CAA）策略，自动覆盖未单独分配策略的应用，已有应用级策略仍优先。默认策略支持 Monitor 和 Active 模式，并提供执行事件审计日志及用户访问问题修复提示；功能本身默认关闭，需在组织单位或群组层级启用，当时两类发布域均已开放。

**阅读价值：**为批量管理 SAML 应用提供统一访问基线，同时保留应用级例外；管理员可结合监控模式和审计日志分阶段实施策略。

**证据与限制：**仅管理员可配置，适用 Enterprise Standard/Plus、Education Standard/Plus、Frontline Standard/Plus、Enterprise Essentials Plus 和 Cloud Identity Premium；“默认策略”不表示功能自动启用，原文未提供安全效果实测。

[原文](https://workspaceupdates.googleblog.com/2026/05/default-CAA-for-SAML.html)
