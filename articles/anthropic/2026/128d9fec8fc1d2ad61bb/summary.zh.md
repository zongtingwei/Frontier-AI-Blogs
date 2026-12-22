---
article_id: 128d9fec8fc1d2ad61bb
source_content_hash: 709aecf7f84d6bc0c21fba4d727ec58b0fb5d741590d7cf2185b99c1d5bd40e3
generated_at: '2026-12-22T06:21:59+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 709aecf7f84d6bc0c21f
source_anchor: We train our models in three main stages. First, we pretrain a model
  on a large corpus of data.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T06:21:59+00:00'
  source_content_hash: 709aecf7f84d6bc0c21fba4d727ec58b0fb5d741590d7cf2185b99c1d5bd40e3
  reading_scope: full_text
---

# Anthropic 对齐训练干预方法综述

博客介绍 Anthropic 训练 Claude 时的三类主要对齐干预：预训练阶段过滤可能引发失对齐或后门的数据；监督微调阶段使用宪法相关合成文档、对齐示范转录及改写自此前模型 RL 转录的数据；强化学习分两阶段，Phase 1 侧重能力，Phase 2 加入针对性对齐环境与由 LLM 评分器和偏好模型提供的行为奖励。官方报告称这些干预整体上改善了其测量的多项对齐指标，但同时指出测量方法不完善，且方法随各代模型持续变化，2026 年 4 月曾冻结生产环境约一个月以改进审查流程。

**阅读价值：**帮助读者理解前沿模型对齐训练的具体流程、各阶段干预手段及其历史演变，可作为研究对齐训练方法或设计类似训练环境时的参考。

**证据与限制：**报告仅为当时方法的快照，非规范性指南；干预效果基于官方自报的评测，其评测方法存在局限；文中提及的模型（如 Claude Mythos 系列、Claude Opus 5.5）与时间线均为博客当时内容，部分细节如 inoculation prompts 已于 2026 年 10 月后从生产训练中移除。

[原文](https://alignment.anthropic.com/training/interventions)
