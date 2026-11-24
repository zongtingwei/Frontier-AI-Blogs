---
article_id: 5b0c38bf8a36a9ca1c72
source_content_hash: 7ffc5261e7496fd1390f6eedb586a965aaec558ebefc68e2d2ba65fefc03d97b
generated_at: '2026-11-24T06:26:10+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7ffc5261e7496fd1390f
source_anchor: The 27B model was trained with 13 trillion tokens, the 9B model was
  trained with 8 trillion tokens
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:26:10+00:00'
  source_content_hash: 7ffc5261e7496fd1390f6eedb586a965aaec558ebefc68e2d2ba65fefc03d97b
  reading_scope: full_text
---

# Gemma 2 模型卡：2B/9B/27B 开放权重语言模型技术报告

报告介绍 Google 发布的 Gemma 2 系列：文本到文本、decoder-only 大语言模型，提供预训练与指令微调两类开放权重版本，含 2B、9B、27B 三个规模，仅支持英文。训练数据包括网页文档、代码与数学文本，分别使用 2、8、13 万亿 token；数据预处理含 CSAM 过滤、敏感个人信息过滤及质量与安全过滤。训练使用 TPUv5p 硬件和 JAX 与 ML Pathways 软件。基准评测方面，预训练 27B 版本在 MMLU（5-shot）得 75.2，HumanEval pass@1 为 51.8，GSM8K 为 74.0，MATH 为 42.3；报告称在同等规模开放模型中表现更优。伦理与安全评估覆盖内容安全、代表性伤害、记忆化与大规模危害，包括 CTF 攻防、自我复制和人类说服实验；例如指令微调 27B 在 InterCode-CTF 完成 34/76 题，Hack the Box 完成 0/13 题。报告同时列出训练数据偏差、事实准确性、常识推理等局限，并提供负责任使用指南与禁止使用政策。

**阅读价值：**可作为部署或微调 Gemma 2 前的技术依据：查阅各规模的训练 token 量、TPU 与软件栈、基准分数（MMLU、GSM8K、HumanEval 等）及安全评测结果，用于模型选型、资源评估与合规参考。

**证据与限制：**报告为官方自述与自报评测结果，仅覆盖英文输入输出；基准分数基于特定 few-shot 设置，不代表实际应用效果；安全评测在模拟环境进行，说服实验为小规模人类研究，结果不能外推为普遍行为；基准列表与安全阈值均为发布时点信息。

[原文](https://ai.google.dev/gemma/docs/core/model_card_2)
