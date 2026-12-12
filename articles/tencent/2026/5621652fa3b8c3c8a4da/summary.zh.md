---
article_id: 5621652fa3b8c3c8a4da
source_content_hash: c45c5f276267beaa080a933c1adfc485804a2168a459bdc066a5e570d3174d72
generated_at: '2026-12-11T03:30:11+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c45c5f276267beaa080a
source_anchor: averaging 55.49% across the four harnesses versus 54.62%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:30:11+00:00'
  source_content_hash: c45c5f276267beaa080a933c1adfc485804a2168a459bdc066a5e570d3174d72
  reading_scope: full_text
---

# Hy-Memory-30B-A3B 技术报告：跨记忆框架的长时记忆写入模型与归因强化学习

报告介绍腾讯混元提出的 Hy-Memory-30B-A3B（基于 Hy3-30B-A3B，约3B激活参数），一个可复用的长时记忆写入模型，能在 Mem0、MemOS 和 Hy-Memory（含 Chat/Working/Coding 三种场景配置）等现有记忆框架内替代通用 LLM，不改动框架原有架构。训练分两阶段：先做 Memory On-Policy Distillation，用冻结的 Hy3 旗舰模型在学生自生成的记忆库状态上以 top-50 reverse KL 蒸馏各框架写入协议；再做 Memory RL，奖励由每 chunk 的失败面探针（PRM）、经 gold fact 归因的跨 chunk 结果题（ORM）和库增长惩罚按 1/2/0.3 加权构成，采用 chunk 级 GRPO 做信用分配，并把最优策略写出的记忆库跨窗口传递。奖励数据含约 16.4 万正探针、8,599 个 trap 和约 6.08 万结果题，覆盖 12,671 个窗口、57,616 个 chunk。在固定 20% 基准子样本的六项指标（LoCoMo Judge、LongMemEval、PersonaMem-v2、Travel SPS、Shopping PS、CMB）上，该模型在全部四个 harness 及未训练的 EverMemOS 上排名第一，宏平均 55.49%，高于 Claude Opus 5 的 54.62%、DeepSeek V4.1 Flash 的 53.64% 和 Hy3-A3B 基线的 47.66%，其中对 Opus 5 的最大优势在 held-out 的 EverMemOS（+2.86 分）。

**阅读价值：**可了解如何用两阶段（on-policy 蒸馏 + 归因强化学习）训练跨框架通用记忆写入器，包括失败面驱动的奖励数据构建流程、chunk 级信用分配与 trap 探针、库增长惩罚等具体技术方案，以及训练系统中的静默失败工程教训；模型权重与评测代码已开源，可作为搭建或优化外部记忆系统的写作端参考。

**证据与限制：**评测基于固定 20% 基准子样本，MemOS 与 Hy-Memory 上 0.01–0.02 分的领先不具统计显著性；归因是基于证据而非反事实，不能证明具体写入导致答案正确；报告未包含 chunk 级与窗口级 GRPO 等消融实验；奖励数据仅覆盖 Chat/Working/Coding 场景，EverMemOS 只是单个 held-out 框架；结果是报告作者的评测管道输出，为固定设置下的确定性分数。

[原文](https://arxiv.org/pdf/2610.22196)
