---
article_id: d2b5b29b4c8155256199
source_content_hash: f5b0beecc557a4316f75df8880c799471e0de64c0d470da64797a9201bf6abc0
generated_at: '2026-12-03T01:53:00+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f5b0beecc557a4316f75
source_anchor: adds an invisible statistical signal to the model’s word choices
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:53:00+00:00'
  source_content_hash: f5b0beecc557a4316f75df8880c799471e0de64c0d470da64797a9201bf6abc0
  reading_scope: full_text
---

# OpenAI 应对 EU AI Act 的文本溯源与 textGrain 水印方案

博客介绍 OpenAI 为响应 EU AI Act 对生成文本可机器识别的要求推出的文本水印方案：textGrain 在模型选词中嵌入不可见统计信号，检测器据此判断文本是否含 OpenAI 水印。欧盟内 ChatGPT 与 Codex 的合格文本输出将加入不可见水印，全球 API 客户可对选定模型选择启用水印，检测器初期仅向获批的研究者与专家机构开放。官方评测显示水印对模型基准表现影响很小，但短文本、数学等措辞受限内容检测率明显下降，替换 10% 同义词即把 400-token 段落检出率从约 92% 降至 66%。

**阅读价值：**了解文本水印技术的实际检测能力边界：不同文本长度与主题的检出率数据、编辑对水印的削弱程度，以及水印不能证明人类作者、用户身份、内容准确性等结论限制，可用于评估 AI 文本溯源方案的适用场景。

**证据与限制：**检测率与编辑削弱数据来自 OpenAI 基于 ELI5 数据集的自报评测；水印检出只能说明文本由 OpenAI 系统生成或处理，不能衡量人类贡献、确定归属或验证准确性；未检出水印不代表文本为人类撰写；textGrain 技术报告当时计划后续更新并开源。

[原文](https://openai.com/index/eu-text-provenance)
