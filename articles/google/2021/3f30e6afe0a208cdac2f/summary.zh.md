---
article_id: 3f30e6afe0a208cdac2f
source_content_hash: 6e2893c08487428f95aa3664ee95c93ba01b46878a1a38219863c8e5545c29b3
generated_at: '2026-11-16T12:47:49+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 6e2893c08487428f95aa
source_anchor: analyzed a recipe’s ingredient amounts and predicted whether it was
  a recipe for cookies
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:49+00:00'
  source_content_hash: 6e2893c08487428f95aa3664ee95c93ba01b46878a1a38219863c8e5545c29b3
  reading_scope: full_text
---

# 用 AutoML Tables 分析烘焙配方并生成“cakie”“breakie”混合新配方

博客作者收集数百个饼干、蛋糕、面包配方，统一换算为盎司并精简为主要原料，用 Google Cloud 的 AutoML Tables 训练模型根据配料量预测配方类别。模型能识别“混合”配方，作者据此命名并实际烘烤验证了 cakie（蛋糕-饼干混合）和 breakie（面包-饼干混合）。特征重要性分析显示黄油、糖、酵母和鸡蛋含量是区分品类的主要信号。

**阅读价值：**展示无代码 AutoML Tables 处理表格数据的完整流程，附 cakie 和 breakie 两份配方卡片；特征重要性方法可借鉴用于理解类别差异。

**证据与限制：**模型结论基于数百份配方的小样本，口味验证为作者个人烘焙体验，非系统性感官评测。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/just-desserts-baking-ai-made-recipes)
