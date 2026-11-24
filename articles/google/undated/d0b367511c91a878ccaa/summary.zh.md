---
article_id: d0b367511c91a878ccaa
source_content_hash: dea05d43ae7b945cb1668c5f1430c40178bd08e05d3d7e4d125915655c7e6d41
generated_at: '2026-11-24T06:25:53+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: dea05d43ae7b945cb166
source_anchor: This technique allows the models to operate at an effective size of
  2B and 4B parameters
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:25:53+00:00'
  source_content_hash: dea05d43ae7b945cb1668c5f1430c40178bd08e05d3d7e4d125915655c7e6d41
  reading_scope: full_text
---

# Gemma 3n 模型卡：面向低资源设备的多模态开源模型技术报告

报告介绍 Gemma 3n 系列，为 Google 基于 Gemini 相关技术构建的轻量开源模型，提供预训练与指令微调两种开放权重变体，支持文本、图像、视频和音频输入并生成文本输出，训练数据含超过 140 种语言、约 11 万亿 token，知识截止日期为 2024 年 6 月。模型采用选择性参数激活技术，以低于总参数量的有效规模（E2B 与 E4B，即 2B 和 4B 有效参数）在低资源设备上运行；输入上下文为 32K token，图像归一化为 256x256 至 768x768 分辨率并编码为每图 256 token，音频按单声道每秒 6.25 token 编码。训练使用 TPUv4p、TPUv5p 和 TPUv5e 硬件，基于 JAX 与 ML Pathways。评测以 float32 全精度进行，预训练模型在 HellaSwag 10-shot 上 E2B 为 72.2、E4B 为 78.6，BIG-Bench Hard 上为 44.3 与 52.9；指令微调模型在 MMLU 0-shot 上为 60.1 与 64.9，HumanEval pass@1 为 66.5 与 75.0，AIME 2025 准确率仅 6.7 与 11.6。安全评测覆盖儿童安全、内容安全和代表性伤害等类别，结果显示相对此前 Gemma 模型在高严重性违规上有明显改善，但评测提示词主要为英文。

**阅读价值：**可用于了解 Gemma 3n 的输入输出规格、有效参数机制、训练数据构成与清洗流程，以及 E2B/E4B 两个变体在各基准上的具体分数，为在低资源设备上选型或复现评测提供依据。

**证据与限制：**基准分数由 Google 在 float32 全精度下自报，不同基准使用的 n-shot 设置不同；安全评测提示词以英文为主；训练数据偏差、事实准确性（可能生成错误或过时信息）与常识推理局限均在报告中明确列出。ECLeKTic 等部分多语言基准分数很低（2.5 与 1.9），说明部分语言能力有限。

[原文](https://ai.google.dev/gemma/docs/gemma-3n/model_card)
