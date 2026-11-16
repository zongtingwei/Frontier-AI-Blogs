---
article_id: bfbca5dd2bb34dac588e
source_content_hash: 5b7bd866fb18c82fe1ee7ff3c197c0f060261a8e0281a7d04b907aa313460724
generated_at: '2026-11-16T11:38:17+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 5b7bd866fb18c82fe1ee
source_anchor: developers can add client-side input validation to Chat apps and add-ons.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:16+00:00'
  source_content_hash: 5b7bd866fb18c82fe1ee7ff3c197c0f060261a8e0281a7d04b907aa313460724
  reading_scope: full_text
---

# Workspace 插件与 Google Chat 卡片新增客户端表单验证

博客宣布，Workspace 插件与 Chat 应用开发者可添加客户端输入验证：通过 Action API 为日期时间选择器、多选菜单、下拉菜单和文本输入设置必填校验。文本输入还可通过 Validation API 校验类型、格式和长度，示例类型包括文本、整数、小数、电子邮件和表情符号。公告称功能当时已向快速和定期发布域开放，适用于所有 Workspace 客户，且没有管理员控制项。

**阅读价值：**开发者可在表单提交前提示缺失字段和格式错误，为卡片交互配置明确的输入规则。

**证据与限制：**原文介绍的是客户端验证能力，未报告错误率下降或体验改善的量化结果，也未说明服务端验证行为。

[原文](https://workspaceupdates.googleblog.com/2025/02/add-form-field-validation-to-add-ons-and-chat-apps.html)
