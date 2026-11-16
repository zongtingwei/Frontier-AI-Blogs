---
article_id: 9a9e60f0e8dd849abe0c
source_content_hash: 90368b13fcb2f92488c366e60cc0a2e84383bccf7c2b51eb86f3f75b34ea4acc
generated_at: '2026-11-16T11:05:45+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 90368b13fcb2f92488c3
source_anchor: each connection is protected from modification by an amount proportional
  to its importance
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:45+00:00'
  source_content_hash: 90368b13fcb2f92488c366e60cc0a2e84383bccf7c2b51eb86f3f75b34ea4acc
  reading_scope: full_text
---

# 弹性权重巩固（EWC）：缓解神经网络灾难性遗忘

博客介绍Elastic Weight Consolidation（EWC）算法，用于解决神经网络学习新任务时覆盖旧知识的“灾难性遗忘”问题。方法借鉴神经科学中的突触巩固机制：学习完一个任务后为每个连接计算重要性，学习新任务时按重要性比例保护旧连接不被修改。在Atari游戏序列学习实验中，未用EWC的智能体几乎学不会多个游戏，而使用EWC后可依次学会多个游戏。

**阅读价值：**提供了一种低计算开销的持续学习方法，论文发表于PNAS；对研究多任务学习、智能体增量学习以及检验突触巩固理论的读者有直接参考价值。

**证据与限制：**实验限于Atari游戏序列学习等场景，博客未给出在更广泛任务上的结果；算法效果与连接重要性估计相关，属于方法层面参考，非通用解决方案。

[原文](https://deepmind.google/blog/enabling-continual-learning-in-neural-networks)
