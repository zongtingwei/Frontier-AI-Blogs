---
article_id: 49090b5da7f8294943b4
source_content_hash: 409a21e64d60390f729ec1a0229f5cbb8de573cb424510f83767d38f9ad95f2a
generated_at: '2026-12-18T01:57:07+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 409a21e64d60390f729e
source_anchor: fine-tuning on a curated dataset of <100 examples of those values
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:57:06+00:00'
  source_content_hash: 409a21e64d60390f729ec1a0229f5cbb8de573cb424510f83767d38f9ad95f2a
  reading_scope: full_text
---

# 用小型精选数据集微调改进 GPT-3 的行为价值取向

博客介绍 OpenAI 的一项研究：通过在约80条问答格式的价值定向样本（每条40至340词，约120KB）上微调 GPT-3（参数量125M至175B），可使模型行为更符合特定价值取向。评估包含人工评分、Perspective API 毒性打分及性别、种族、宗教共现指标，结果显示价值定向模型更贴合目标行为，且模型越大效果越好，同时不损害下游任务表现。价值类别基于美国和国际人权法等来源设定，涵盖暴力、健康、歧视、政治、性内容、恐怖主义等八个方面。

**阅读价值：**展示了一种小样本微调调整模型行为的方法，适合研究模型行为定制、小数据微调效果与评估流程设计者参考；给出的类别划分与评估方式可直接作为设计行为评测的样本。

**证据与限制：**当时技术仍处早期，实验仅用问答格式文本，对真实提示分布的稳健性、非英语语言及其他生成模态的适用性均未验证；毒性打分本身存在人口统计偏差；作者也指出价值观设计、问责等开放问题尚未解决，结果属研究报告，不代表当前产品能力。

[原文](https://openai.com/index/improving-language-model-behavior)
