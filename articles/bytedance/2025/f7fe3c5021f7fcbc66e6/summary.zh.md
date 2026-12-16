---
article_id: f7fe3c5021f7fcbc66e6
source_content_hash: f0c4e3205ca392b4a76ed46a661e67558da98496043dbf5f7a6b41f451284727
generated_at: '2026-12-16T04:06:53+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f0c4e3205ca392b4a76e
source_anchor: achieves an inference speed of 2,146 token/s over H20 GPUs while maintaining
  competitive
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:06:53+00:00'
  source_content_hash: f0c4e3205ca392b4a76ed46a661e67558da98496043dbf5f7a6b41f451284727
  reading_scope: full_text
---

# Seed Diffusion Preview 技术报告：高速推理的离散扩散代码大模型

报告介绍 ByteDance Seed 与清华 AIR 合作发布的 Seed Diffusion Preview，一个基于离散态扩散、聚焦代码生成的大语言模型，采用 Seed Coder 的数据管线和标准密集 Transformer 架构。训练包含三个关键设计：两阶段课程（前 80% 步使用 mask 型前向加噪，后 20% 加入基于 Levenshtein 距离控制噪声的 edit 型加噪作为增广，避免模型误信未掩码 token 必然正确）；基于 ELBO 筛选的约束顺序轨迹蒸馏微调；以及以轨迹长度为目标的 on-policy 学习，用模型验证器保证采样收敛。推理采用块级并行扩散采样并配合 KV 缓存与系统优化，在 H20 GPU 上达到 2,146 token/s，显著高于报告对比的 Mercury Coder 和 Gemini Diffusion。评测覆盖 HumanEval、MBPP、BigCodeBench、LiveCodeBench、MBXP、NaturalCodeBench、Aider、CanItEdit 等，报告称在保持与同量级自回归模型相当质量的同时建立速度-质量 Pareto 前沿新纪录，代码编辑任务（CanItEdit pass@1 54.3）亦有提升。

**阅读价值：**了解离散扩散语言模型在代码场景落地的完整技术方案：两阶段前向加噪设计、约束顺序轨迹蒸馏、on-policy 加速训练与块级并行推理的具体做法与消融分析，可复用于扩散语言模型训练与推理加速研究；表格数据可用于与自回归代码模型横向对比。

**证据与限制：**速度对比条件不一致：Mercury Coder 在专有数据集与 H100 上评测，Gemini Diffusion 速度基于混合任务与未知硬件，且基准速度可能受益于格式约束系统提示；模型为实验性 Preview 版本，仅覆盖代码任务，未含 LongCoT 推理等组件；编辑能力与评测分数均为报告自报结果，泛化与扩展性质有待后续验证。

[原文](https://arxiv.org/pdf/2508.02193)
