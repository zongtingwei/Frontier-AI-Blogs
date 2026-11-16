---
article_id: b3056f19030fb540c494
source_content_hash: 695cd7ce87308accaea7a673bd6bc912da2123f49fad3efc35184738895197d3
generated_at: '2026-11-16T11:12:00+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 695cd7ce87308accaea7
source_anchor: the first deep reinforcement learning agent to obtain a score that
  is above the human baseline
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:00+00:00'
  source_content_hash: 695cd7ce87308accaea7a673bd6bc912da2123f49fad3efc35184738895197d3
  reading_scope: full_text
---

# Agent57：全面超过Atari57人类基线

博客介绍，Agent57是首个在全部57款Atari 2600游戏中得分超过人类基线的深度强化学习智能体。它在Never Give Up的长期与短期新颖性奖励、分布式离策略学习之上加入元控制器，用滑窗UCB为各执行者选择探索程度和回报时间尺度。它不仅改善均值和中位数，还提升最难游戏的第5百分位表现。

**阅读价值：**可用于研究探索与利用、回报时间尺度的自适应调度，也提醒评测不能只看均值，应检查最差百分位和逐游戏覆盖。

**证据与限制：**结论限于Atari57；官方称训练耗费大量计算和时间、数据效率可改进，平均表现仍可更高，且部分游戏远未最优，不能据此推断通用智能。

[原文](https://deepmind.google/blog/agent57-outperforming-the-human-atari-benchmark)
