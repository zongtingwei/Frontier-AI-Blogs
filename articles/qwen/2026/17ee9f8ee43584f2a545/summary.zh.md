---
article_id: 17ee9f8ee43584f2a545
source_content_hash: 170ee331274bf84a94e46a32e8c85cf5367f3e5d76ceecf2f2e4c62ce02c2d63
generated_at: '2026-11-16T08:43:35+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 170ee331274bf84a94e4
source_anchor: although it comprises 397 billion total parameters, just 17 billion
  are activated per forward pass
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:43:34+00:00'
  source_content_hash: 170ee331274bf84a94e46a32e8c85cf5367f3e5d76ceecf2f2e4c62ce02c2d63
  reading_scope: full_text
---

# Qwen3.5：Qwen 官方发布原生多模态智能体系列模型

博客介绍 Qwen3.5 系列首个开源权重模型 Qwen3.5-397B-A17B，采用 Gated DeltaNet 线性注意力与稀疏 MoE 混合架构，总参数 397B、每次前向仅激活 17B，语言与方言支持从 119 扩展至 201 种。官方评测显示其在推理、编程、通用/搜索/编码智能体及多模态基准上与 GPT5.2、Gemini-3 Pro 等前沿模型对比，多数智能体与多模态任务表现领先；解码吞吐在 32k/256k 上下文下为 Qwen3-Max 的 8.6x/19.0x。后训练增益来自大规模扩展 RL 任务与环境，并配套异构多模态训练基础设施与异步 RL 框架（端到端 3x-5x 提速）。

**阅读价值：**了解 Qwen3.5-397B-A17B 的架构设计、吞吐数据、各基准对比分数及评测设置细节；可通过 Qwen Chat 试用，或经 Alibaba Cloud Model Studio 调用 Qwen3.5-Plus（默认 1M 上下文），示例代码展示了 enable_thinking 等参数用法及与 Qwen Code 等编码工具的集成方式。

**证据与限制：**评测分数为模型厂商自报，部分项目（如 BabyVision、V*）启用了 Code Interpreter，BrowseComp 报告了两种策略的分数；SLAKE 与 PMC-VQA 的历史对比分数曾在 2026 年 3 月 15 日修正。更大规模的扩展结果待后续技术报告，模型能力演示与真实生产效果之间需自行验证。

[原文](https://qwen.ai/blog?id=qwen3.5)
