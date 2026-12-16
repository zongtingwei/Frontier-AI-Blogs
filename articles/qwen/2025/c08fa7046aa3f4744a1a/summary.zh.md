---
article_id: c08fa7046aa3f4744a1a
source_content_hash: 985dfaf562895c7f28dc8e0a6eeac771e36f4840636383f12186d514c798d557
generated_at: '2026-12-16T04:23:32+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 985dfaf562895c7f28dc
source_anchor: "the integration of thinking mode (for complex,\n                 \
  \                        multi-step reasoning) and non-thinking mode (for rapid,\
  \ context-driven responses) into a"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:23:31+00:00'
  source_content_hash: 985dfaf562895c7f28dc8e0a6eeac771e36f4840636383f12186d514c798d557
  reading_scope: full_text
---

# Qwen3 技术报告：双模式推理与开源模型系列

报告介绍 Qwen3 系列开源大模型，包含 6 个 dense 模型（0.6B 至 32B）与 2 个 MoE 模型（Qwen3-30B-A3B 和旗舰 Qwen3-235B-A22B，总参数 235B、每 token 激活 22B），采用 GQA、QK-Norm、无共享专家的 128 专家 MoE 及 global-batch 负载均衡损失。预训练使用约 36 万亿 token，覆盖 119 种语言和方言，分通用知识、推理增强、长上下文（序列长度从 4,096 扩展到 32,768）三阶段进行。后训练采用四阶段流程（长 CoT 冷启动、推理强化学习、思考模式融合、通用 RL），轻量模型通过强到弱蒸馏训练，报告称其仅需四阶段训练约 1/10 的 GPU 时数；蒸馏可通过 /think 与 /no think 标志在同一模型内切换思考与非思考模式，并支持思考预算控制。评测显示 Qwen3-235B-A22B 在思考模式下 AIME'24 得 85.7、AIME'25 得 81.5、LiveCodeBench v5 得 70.7、BFCL v3 得 70.8，在多数基准上优于 DeepSeek-R1、Qwen2.5 系列等开源基线，并缩小与闭源模型的差距。报告同时指出：Thinking Mode Fusion 与 General RL 后 AIME'24、LiveCodeBench 等推理任务得分有所下降，是官方接受的通用性权衡；思考模式下 RULER 长上下文成绩略低于非思考模式。全部模型以 Apache 2.0 开源。

**阅读价值：**可用于了解 Qwen3 系列各规模模型的架构参数、三阶段预训练与四阶段后训练细节、思考预算机制实现方式，以及同规模开源与闭源模型的基准对比数据，为模型选型和训练流程设计提供参考。

**证据与限制：**成绩为官方自报的基准评测结果，AIME 等为多次采样平均，部分基线分数取自第三方排行榜，不同基准的评测设置不完全一致；报告承认推理类任务得分在后训练后期下降，且思考模式对长上下文检索任务有负面影响；评测截至报告发布时点。

[原文](https://arxiv.org/pdf/2505.09388)
