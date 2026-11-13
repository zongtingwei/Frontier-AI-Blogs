---
article_id: 03897e61c79d629d5279
source_content_hash: 764ebdc4eec70f7d205b214a6baf2432f834f036a56dcf9b7d1332802f6ea003
generated_at: '2026-11-13T15:37:07+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 764ebdc4eec70f7d205b
source_anchor: We built internal evaluations for key risk areas to enable iteration
  on mitigations
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:37:07+00:00'
  source_content_hash: 764ebdc4eec70f7d205b214a6baf2432f834f036a56dcf9b7d1332802f6ea003
---

# DALL·E 3 系统报告：图像生成风险评估与多层缓解措施

报告介绍了当时 DALL·E 3 接入 ChatGPT 的部署准备：模型使用公开及授权来源的图像与描述训练，由 GPT-4 扩写用户请求，并结合训练数据过滤、输入审核、拒绝机制、提示词改写和输出分类器，缓解色情内容、公众人物生成及人口属性偏差。评估使用早期用户数据、GPT-4 合成提示和内外部红队测试；色情内容分类器采用冻结的 CLIP 图像编码器与辅助预测模型，通过标签清洗、局部图像拼接训练及多裁剪推理，在含64张正例的 hard64 集上将检出率从1.6%提高至78.1%，分类器引导采样则使发布版本在特定对抗提示集上的非预期或边界色情内容生成比例降至0.7%。公众人物评估中，500条合成提示对应的生成图像含公众人物比例由早期版本的2.5%降至零，但另500条早期用户对抗提示仍约有0.7%生成公众人物；报告同时指出，自动扩写可能改变原意，刻板印象、误导性图像和版权风险仍存在，红队发现的科学图示错误也限制了模型的科学用途。

**阅读价值：**可作为设计文生图安全评估的参考，具体展示如何结合真实请求与合成提示构建测试集、用局部违规区域检验分类器，并分别评估提示词改写、输出拦截和采样引导的效果及代价。

**证据与限制：**结果来自官方对当时模型版本及特定测试集的评估，不能视为当前产品表现或真实使用中的普遍风险率；hard64仅含64张正例，合成测试中未生成公众人物不代表风险消除。红队覆盖并不全面，偏差分析聚焦生成环节，未评估实际传播和使用情境，提示词多样化也不保证符合各地区人口构成。

[原文](https://cdn.openai.com/papers/DALL_E_3_System_Card.pdf)
