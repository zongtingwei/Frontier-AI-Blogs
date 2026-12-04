---
article_id: 62ece83077a3358bc6ee
source_content_hash: a9fdb14de5d168707d93d6eee61d338cf859e12d7343aab6cb35b8d0d5154b9a
generated_at: '2026-12-04T12:18:25+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a9fdb14de5d168707d93
source_anchor: A `modelPicker` setting curates the list with an ordered, labeled set
  of models
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T12:18:24+00:00'
  source_content_hash: a9fdb14de5d168707d93d6eee61d338cf859e12d7343aab6cb35b8d0d5154b9a
  reading_scope: full_text
---

# Claude Code 更新：组织可自定义模型列表并显示合同价格

博客介绍 Claude Code 新增 modelPicker 管理设置，组织可决定开发者在 /model 下看到的模型列表，包括 Amazon Bedrock 和 Google Cloud 模型 ID，可添加或替换内置模型。modelPricing 设置使 /cost、状态栏和遥测数据按组织合同价格而非标价计算。此外不允许 API 密钥的组织中，开发者可通过 /login 直接用 Console 账户登录。

**阅读价值：**管理员可据此配置企业环境下的模型白名单、按实际合同价显示费用统计，并简化无 API 密钥团队的登录流程。

**证据与限制：**属于官方 changelog 中的产品更新说明，描述当时新增的管理设置与登录方式，不涉及功能效果评测数据。

[原文](https://claude.com/changelog/claude-code-model-picker-setting)
