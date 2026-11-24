---
article_id: efb900b213d6d9f166f6
source_content_hash: 09965d8a1dcc76f3cfae5b6587d7e00c3d2aa21b746eb092b6d22d67e0df2d31
generated_at: '2026-11-24T06:25:31+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 09965d8a1dcc76f3cfae
source_anchor: The 27B model was trained with 14 trillion tokens, the 12B model was
  trained with 12 trillion tokens
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:25:31+00:00'
  source_content_hash: 09965d8a1dcc76f3cfae5b6587d7e00c3d2aa21b746eb092b6d22d67e0df2d31
  reading_scope: full_text
---

# Gemma 3 模型卡：多模态开源模型系列规格与评测报告

报告介绍 Google DeepMind 发布的 Gemma 3 开源模型系列，含 270M、1B、4B、12B、27B 五种规格，支持文本与图像输入（图像归一化为 896x896 并编码为 256 个 token）、生成文本输出，提供预训练（PT）与指令微调（IT）两种变体。4B/12B/27B 支持 128K token 上下文，1B 和 270M 为 32K，官方称支持 140 余种语言。训练数据包含网页文本、代码、数学文本和图像，知识截止日期为 2024 年 8 月，27B 用 14 万亿 token 训练，12B 用 12 万亿，4B 用 4 万亿，1B 用 2 万亿，270M 用 6 万亿。数据预处理包括 CSAM 过滤、敏感数据过滤和按内容质量与安全策略的过滤。训练使用 TPUv4p、TPUv5p、TPUv5e 硬件及 JAX 和 ML Pathways 软件。评测覆盖推理与事实性、STEM 与代码、多语言和多模态基准：IT 27B 在 GPQA Diamond 为 42.4、MMLU Pro 为 67.5、GSM8K 为 95.9、MMMU 为 64.9；IT 4B 在 IFEval 为 90.2。安全方面通过红队测试和独立保障评估，官方报告在儿童安全、内容安全和代表性伤害类别上较前代 Gemma 有明显改进，且违规极少；但安全评测仅使用英文提示。报告还说明模型在事实准确性、常识推理、语言歧义等方面的局限，并给出预期用途与禁止使用政策。

**阅读价值：**为选择和部署 Gemma 3 提供官方规格依据：可据此对比各规格的上下文长度、训练规模、基准成绩（PT 与 IT 分列）和图像输入规格，判断在笔记本、桌面或自有云等资源受限环境下选哪个规格；安全评估方法与数据过滤流程可作开源模型责任评估的参考框架。

**证据与限制：**各项基准成绩为官方在特定 n-shot 设置下的自报结果，未含第三方复现；安全评测仅用英文提示；基准分数随模型规格差异大（如 1B 在多数基准表现较弱）；报告所述训练数据统计、性能和安全结论均反映发布时情况，不代表当前可用状态；模型可能生成错误或过时事实，不具备常识推理保证。

[原文](https://ai.google.dev/gemma/docs/core/model_card_3)
