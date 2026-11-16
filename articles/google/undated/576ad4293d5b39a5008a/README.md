# RecurrentGemma 模型卡：基于循环架构的开源语言模型

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 HTML](files/6c44648742173373e6578f23d8095df01f151e9f55d708eb2fe1150a4289ac13.html?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：Updated 25 February 2025

该报告介绍 RecurrentGemma，Google 基于 Griffin 循环架构（arXiv:2402.19427）开发的开源语言模型家族，提供预训练与指令微调版本（2B 与 9B），仅支持英文文本输入输出。模型采用与 Gemma 家族相同的训练数据和处理流程，在 TPUv5e 上用 JAX 和 ML Pathways 训练。官方评测显示 2B 版平均 44.6、9B 版平均 56.1（涵盖 MMLU、HellaSwag、HumanEval、GSM8K 等 18 项基准，如 MMLU 5-shot 2B 为 38.4、9B 为 60.5）。报告称该架构使模型内存占用低于 Gemma，长序列生成时推理更快，性能与同规模 Gemma 相当。安全方面进行了内部红队测试及 RealToxicity、BBQ、TruthfulQA 等基准评估，结果处于内部政策可接受范围内。

### 用途

可了解 RecurrentGemma 的架构来源、训练设置和各基准具体得分，便于与 Gemma 及同规模开源模型做选型对比；对需要低内存、长序列推理的场景可参考其架构优势说明，研究者可据此在 NLP 实验中复现或评估该模型。

### 证据与限制

基准结果为 Google 自报的官方评测，具体推理速度和内存优势未在报告中给出数值对比；训练数据细节需另见 Gemma 模型卡；安全评估结果仅说明符合内部政策阈值，非独立第三方验证。模型为 2024 年发布的当时版本，能力描述不代表后续更新。

[原文](https://ai.google.dev/gemma/docs/recurrentgemma/model_card)
