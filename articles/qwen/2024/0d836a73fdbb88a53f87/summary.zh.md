---
article_id: 0d836a73fdbb88a53f87
source_content_hash: 5737be5e3216798db03a06238d8674ee2d40fb19f094ae0aeb6947cd98e9b800
generated_at: '2026-11-16T12:47:31+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 5737be5e3216798db03a
source_anchor: The size of the pre-training dataset is expanded from 7 trillion tokens
  to a maximum of 18 trillion
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:31+00:00'
  source_content_hash: 5737be5e3216798db03a06238d8674ee2d40fb19f094ae0aeb6947cd98e9b800
  reading_scope: full_text
---

# Qwen2.5-LLM 发布：0.5B 至 72B 七款开源模型与基准评测

博客介绍 Qwen2.5 系列语言模型，开源 0.5B/1.5B/3B/7B/14B/32B/72B 七个尺寸，预训练数据从 Qwen2 的 7 万亿 token 扩展至最高 18 万亿。官方评测显示 Qwen2.5-72B 基础模型 MMLU 86.1、MATH 62.1，Instruct 版 MATH 83.1、LiveCodeBench 55.5、Arena-Hard 81.2；长文本生成从约 1K 提升到 8K token，多数模型上下文 128K。文中还报告多语言指令遵循、知识问答（AMMLU、JMMLU 等）与 BLEnD 文化理解评测结果。

**阅读价值：**为模型选型提供完整的参数表（上下文长度、许可）、各尺寸 Base 与 Instruct 模型在同一基准上的横向对比数据，以及 Qwen-Turbo 等 API 模型的评测位置，适合做开源模型替换或部署决策参考。

**证据与限制：**所有分数为官方自报评测，含与 GPT-4o-mini、Llama-3 等模型的对比，均为其指定设置下的结果；72B 与 3B 的许可为 Qwen 许可与 Qwen Research 许可，非全部 Apache 2.0；多语言评测中的扩展 MGSM8K 与多语 IFEval 为团队自建翻译集。

[原文](https://qwenlm.github.io/blog/qwen2.5-llm)
