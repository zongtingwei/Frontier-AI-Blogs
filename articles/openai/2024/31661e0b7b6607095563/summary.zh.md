---
article_id: 31661e0b7b6607095563
source_content_hash: 57363f4b5ad399ee8028e009b0703131267f95ebc22ed36cbc9537f3d401d6ed
generated_at: '2026-11-13T07:40:46+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 5ff1465f4e18e2
source_anchor: Automatically produce one full fine-tuned model checkpoint during each
  training epoch
validation: schema, Chinese text, exact source anchor, source version
---

# 改进微调 API 并扩展定制模型计划

文章介绍当时新增的逐轮检查点、并排比较界面、完整验证集指标、第三方集成和控制台配置功能，并区分自助微调、协助微调与深度定制训练。Indeed、SK Telecom 和 Harvey 案例用于说明成本、任务质量及领域知识方面的企业自报收益。页面另附2026年5月更新：微调平台正逐步关闭，新用户已无法接入，已有微调模型可推理至其基础模型退役。

**阅读价值：**为比较模型定制深度提供参考，也提示项目应同时规划训练数据、人工评估、检查点选择和服务生命周期。

**证据与限制：**案例指标来自官方与合作企业，任务和评估口径不同，不能直接横向比较；原始功能公告不能作为当前服务可用性的依据。

[原文](https://openai.com/index/introducing-improvements-to-the-fine-tuning-api-and-expanding-our-custom-models-program)
