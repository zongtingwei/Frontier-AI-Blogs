---
article_id: a9b4e165aa7658eb16e8
source_content_hash: c77e2fa25a21e8c489aed3977429caee72d2a47cd061e658809e3bae527f6835
generated_at: '2026-11-16T11:05:55+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: c77e2fa25a21e8c489ae
source_anchor: it can process one-to-two orders of magnitude more experience compared
  to similar agents
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:55+00:00'
  source_content_hash: c77e2fa25a21e8c489aed3977429caee72d2a47cd061e658809e3bae527f6835
  reading_scope: full_text
---

# IMPALA：用于分布式训练的可扩展智能体架构与V-trace

博客介绍DeepMind发布的DMLab-30任务集——基于开源环境DeepMind Lab构建、视觉与动作空间统一但目标多样的30个任务——以及面向多任务训练的Importance Weighted Actor-Learner Architecture（IMPALA）。该架构将行动者与学习者完全解耦：行动者仅收集经验，由一个或多个学习者计算梯度，配合新提出的off-policy校正算法V-trace弥补策略滞后。官方报告称其数据处理量比同类智能体高一到两个数量级，在DMLab-30上数据效率是分布式A3C的10倍、最终分数为其两倍，且吞吐量随行动者和学习者数量近乎线性扩展。

**阅读价值：**了解大规模分布式强化学习的架构设计（解耦actor-learner、off-policy校正）及其吞吐与数据效率数据，DMLab-30可作为多任务RL研究的评测环境。

**证据与限制：**效率与分数提升数据来自DeepMind官方报告，限于DMLab-30等所述环境下的对比；软件发布状态为当时情况，不保证当前可用。

[原文](https://deepmind.google/blog/scalable-agent-architecture-for-distributed-training)
