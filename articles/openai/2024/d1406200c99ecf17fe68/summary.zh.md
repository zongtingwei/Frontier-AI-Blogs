---
article_id: d1406200c99ecf17fe68
source_content_hash: 894d64857dba887e8745c305842c2cc1457b8db32daecfbd38011728625a7cbe
generated_at: '2026-12-17T05:39:53+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 894d64857dba887e8745
source_anchor: a first draft of the Model Spec, a new document that specifies how
  we want our models to behave
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:39:53+00:00'
  source_content_hash: 894d64857dba887e8745c305842c2cc1457b8db32daecfbd38011728625a7cbe
  reading_scope: full_text
---

# OpenAI 发布 Model Spec 首版草稿：规范模型行为框架

博客介绍 OpenAI 于 2024 年 5 月 8 日发布的 Model Spec 首版草稿，用于规定模型在 OpenAI API 和 ChatGPT 中的行为方式。文档由三层构成：目标（协助开发者与用户、造福人类、维护 OpenAI 声誉）、规则（遵循指令链、遵守法律、不提供信息危害、尊重创作者权利、保护隐私、不输出 NSFW 内容）和默认行为（如必要时追问澄清、表达不确定性、不试图改变用户观点等）。官方当时计划将其作为研究人员和 AI 训练师开展 RLHF 工作的指南，并探索模型能否直接从该文档学习。

**阅读价值：**可用于了解当时 OpenAI 对模型行为权衡的官方框架，例如开发者指令优先于用户指令、敏感领域仅提供信息而不提供受监管建议等具体处理原则，为讨论 AI 行为规范设计提供参考样本。

**证据与限制：**该文档为 2024 年 5 月的首版草稿，官方明确说明内容不全面且会随时间调整，并于 2025 年 2 月发布过更新版本；文中示例仅为行为规范的说明，不构成任何效果或安全性的实验验证。

[原文](https://openai.com/index/introducing-the-model-spec)
