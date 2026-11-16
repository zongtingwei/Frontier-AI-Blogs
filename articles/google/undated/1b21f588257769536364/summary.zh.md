---
article_id: 1b21f588257769536364
source_content_hash: 102a4178a0cc1e2e4e37d5a2d3e59e13132c638cd0ae2ef2a02118095ebf7afe
generated_at: '2026-11-16T15:49:57+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 102a4178a0cc1e2e4e37
source_anchor: is a 4 billion (4B) parameter model that checks the safety of both
  synthetic and natural images against key categories
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:57+00:00'
  source_content_hash: 102a4178a0cc1e2e4e37d5a2d3e59e13132c638cd0ae2ef2a02118095ebf7afe
  reading_scope: full_text
---

# ShieldGemma 2 模型卡：基于 Gemma 3 4B 的图像安全分类模型

报告介绍 ShieldGemma 2，一个在 Gemma 3 4B IT 检查点上指令微调的 40 亿参数图像安全分类模型，用于判断合成或自然图像是否违反给定安全政策。输入为图像和含政策定义的提示指令，输出为 'Yes'/'No' token 的概率，'Yes' 得分高表示内容违规，两个分数均可用于分类指标与校准。用途建议为视觉语言模型的输入过滤器或图像生成系统的输出过滤器。覆盖三类危害：性相关内容、危险内容、暴力内容，仅限英语。训练数据来自 WebLI 的自然图像子集和内部管道生成的合成图像，并经过 CSAM 过滤；训练使用 TPUv5e、JAX 和 ML Pathways。内部基准约每类 500 个示例（性/危险/暴力的正例比例分别为 39%、67%、32%），报告给出的数值显示 ShieldGemma 2 为 87.6/89.7/88.6（性）、95.6/91.9/93.7（危险）、80.3/90.4/85.0（暴力），对照对象包括 LlavaGuard 7B、GPT-4o mini 和 Gemma-3-4B-IT，但报告未说明这些数值对应的指标名称。

**阅读价值：**可作为构建图像安全过滤器的参考：了解模型输入输出格式（Yes/No token 概率）、官方提示模板写法、三类默认危害政策文本，以及与同规模开源替代模型的内部基准对比数值，用于选型或复现评测设置。

**证据与限制：**内部基准由自家数据管道合成，报告亦指出内容审核可用基准有限，训练与评测数据可能不代表真实场景；模型对用户自定义安全政策描述高度敏感，在需要理解语言歧义与细微差别时可能表现不可预测。表格数值未标注指标名称；外部数据集评测结果仅见于后续技术报告，本页未包含。模型遵循 Google 禁止使用政策。

[原文](https://ai.google.dev/gemma/docs/shieldgemma/model_card_2)
