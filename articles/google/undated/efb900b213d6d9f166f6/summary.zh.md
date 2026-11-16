---
article_id: efb900b213d6d9f166f6
source_content_hash: 0e7f3b1ce3f75a603c671f47c3edf5a3a8bdcb9e5c806f4668049de75ae09d15
generated_at: '2026-11-16T15:47:06+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0e7f3b1ce3f75a603c67
source_anchor: Gemma 3 models are multimodal, handling text and image input and generating
  text output, with open weights
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:06+00:00'
  source_content_hash: 0e7f3b1ce3f75a603c671f47c3edf5a3a8bdcb9e5c806f4668049de75ae09d15
  reading_scope: full_text
---

# Gemma 3 模型卡：多模态开源模型系列规格与评测

报告介绍 Google DeepMind 的 Gemma 3 开源模型系列，含 270M、1B、4B、12B、27B 五种规模，均开放预训练与指令调优权重，支持文本与图像输入、文本输出。图像输入归一化为 896x896 并编码为 256 token；4B/12B/27B 上下文为 128K token，1B/270M 为 32K token；训练数据覆盖 140 余种语言，知识截止日期为 2024 年 8 月，各规模训练 token 量分别为 6、2、4、12、14 万亿。训练使用 TPU（v4p/v5p/v5e）及 JAX 与 ML Pathways。评测涵盖推理、事实性、STEM 与代码、多语言和多模态基准，如 IT 27B 在 GPQA Diamond 得 42.4、GSM8K 得 95.9、MMLU Pro 得 67.5，MMMU 得 64.9；270M 模型仅给出少量基础基准结果。安全方面通过 CSAM 过滤、敏感数据过滤及红队测试，报告称在儿童安全、内容安全与代表性伤害类别较前代 Gemma 有改进。

**阅读价值：**可用于对比 Gemma 3 各规模在不同基准上的具体得分，了解其上下文长度、输入输出格式与训练配置，为选型部署（如笔记本、桌面或自有云环境）及微调前的数据与安全评估提供参考。

**证据与限制：**评测分数为官方自报结果，指令调优与预训练版本评测设置不同；安全评测仅使用英文提示；报告明确指出模型可能产生错误或过时事实、受训练数据偏差影响，且对开放性复杂任务能力有限。

[原文](https://ai.google.dev/gemma/docs/core/model_card_3)
