---
article_id: e6d3a48b496e10fea957
source_content_hash: 2c2f113c74701c390a098535795c68e379cb857e4dc9d1d8f2913012c80ec352
generated_at: '2026-11-16T11:06:20+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 2c2f113c74701c390a09
source_anchor: a single agent that can play a whole set of 57 diverse Atari video
  games
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:20+00:00'
  source_content_hash: 2c2f113c74701c390a098535795c68e379cb857e4dc9d1d8f2913012c80ec352
  reading_scope: full_text
---

# PopArt：自适应缩放目标同时精确保留输出

博客介绍DeepMind提出的PopArt技术，用于解决多任务强化学习中奖励尺度差异导致智能体偏向高奖励任务的问题。PopArt通过估计并归一化目标（如分数）的均值与方差来稳定学习，并在更新统计量时反向调整网络，使已学得的输出不被破坏。将PopArt应用于IMPALA后，单个智能体在57款Atari游戏上达到超过人类中位数的成绩。

**阅读价值：**了解多任务强化学习中奖励归一化的具体实现方式，以及其相对奖励裁剪的优势；文中给出的Ms. Pac-Man对比案例可帮助理解裁剪如何改变智能体目标。

**证据与限制：**结果基于DeepMind当时的实验报告与arXiv论文（1809.04474），限于57款Atari游戏和IMPALA架构；博客未提供真实世界多模态任务的验证。

[原文](https://deepmind.google/blog/preserving-outputs-precisely-while-adaptively-rescaling-targets)
