---
article_id: 0789c0c0fa499e1565cd
source_content_hash: 8be600379b2428d3b3e4324c43ac015a69fdffe50fadd34c34ce9f60c09a573b
generated_at: '2026-11-16T11:05:40+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 8be600379b2428d3b3e4
source_anchor: 'the imagination-augmented agents outperform the imagination-less baselines
  considerably: they learn with less experience'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:40+00:00'
  source_content_hash: 8be600379b2428d3b3e4324c43ac015a69fdffe50fadd34c34ce9f60c09a573b
  reading_scope: full_text
---

# 会想象和规划的智能体：基于想象的规划架构

博客介绍DeepMind两篇论文提出的基于想象的规划方法。智能体配备“想象编码器”神经网络，学习从内部模拟中提取对未来决策有用的信息并忽略无关内容，从而容忍不完美的环境模型、按任务调整想象轨迹数量、并学习不同的规划策略。在Sokoban推箱子和飞船导航两个任务上，想象增强智能体显著优于无想象基线，使用更少想象步数即可完成任务。

**阅读价值：**说明了在模型不完美的环境中如何利用学习的内部模拟进行规划，其架构设计（编码器、manager组件、多模型权衡）可作为model-based RL研究的参考。

**证据与限制：**实验仅在Sokoban和飞船导航等模拟任务上进行，且每关只能尝试一次的设置是实验设计的一部分；博客承认可扩展的rich model-based智能体仍需进一步研究。

[原文](https://deepmind.google/blog/agents-that-imagine-and-plan)
