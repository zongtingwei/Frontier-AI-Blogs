---
article_id: 096ba98353654ef89b0d
source_content_hash: a6ecd12b92be158bbdfa9f474b422b1124967eaf9c0d13b9f21389cc96c88321
generated_at: '2026-11-16T12:47:10+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: a6ecd12b92be158bbdfa
source_anchor: process 1M-token inputs **3x to 7x** faster
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:10+00:00'
  source_content_hash: a6ecd12b92be158bbdfa9f474b422b1124967eaf9c0d13b9f21389cc96c88321
  reading_scope: full_text
---

# Qwen2.5-1M：开源百万 token 长上下文模型

博客介绍开源的 Qwen2.5-7B-Instruct-1M 和 14B-Instruct-1M，首次将开源 Qwen 模型上下文扩展到 1M token，并开源基于 vLLM 的推理框架。训练采用渐进式扩展（4K 到 256K 预训练、两阶段 SFT、短文本 RL），配合 Dual Chunk Attention 长度外推和基于 MInference 的稀疏注意力改进，1M token 输入的预填充加速 3.2 至 6.7 倍。官方评测称 14B 版在多数长文本任务上超过 Qwen2.5-Turbo 并优于 GPT-4o-mini。

**阅读价值：**可了解长上下文训练、长度外推与稀疏注意力推理的具体技术方案；提供本地部署的分步指南，含显存要求（7B 至少 120GB、14B 至少 320GB）与 vLLM 启动参数示例。

**证据与限制：**长文本评测为官方自报；博客给出的最终指令模型训练上下文为 256K，1M 依赖外推技术；显存与加速数据为特定 GPU 配置下的官方测试结果。

[原文](https://qwenlm.github.io/blog/qwen2.5-1m)
