---
article_id: 8aa53a49520b85f79d24
source_content_hash: 820b00eb8d81b8d6fe8a356799794bb3e8692b37ecc32d1c60293880a9e6759e
generated_at: '2026-11-16T11:44:31+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 820b00eb8d81b8d6fe8a
source_anchor: you can now customize the message shown to users when a message is
  blocked or intercepted
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:44:31+00:00'
  source_content_hash: 820b00eb8d81b8d6fe8a356799794bb3e8692b37ecc32d1c60293880a9e6759e
  reading_scope: full_text
---

# Google Chat DLP 支持自定义拦截提示

Google Chat 的数据保护规则现在可以自定义消息被拦截或阻止时显示给用户的提示内容，管理员可加入解锁方法、安全实践说明或其他资源链接。该功能以开放测试版提供，默认关闭，只在网页端可用，移动用户仍会看到标准警告。

**阅读价值：**管理员可以按域、组织单位或群组为规则配置更具体的用户提示，帮助员工理解触发原因并修改消息；对于仅用于提醒风险的规则，也可以在发送前说明潜在风险。

**证据与限制：**这是当时的 open beta，管理员无需加入专门测试计划即可使用，但功能默认关闭且仅支持网页端。适用范围限于列出的 Workspace 版本，以及符合条件并拥有相关 Workspace Chat 和审计能力的 Cloud Identity Premium 用户；博客没有提供降低数据泄露的实测结果。

[原文](https://workspaceupdates.googleblog.com/2023/07/custom-error-messages-google-chat-data-loss-prevention-rules-beta.html)
