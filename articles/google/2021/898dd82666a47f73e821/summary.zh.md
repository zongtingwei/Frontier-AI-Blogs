---
article_id: 898dd82666a47f73e821
source_content_hash: 91d7e92533929efb698fdaeaa9310b9010833439cbe4194133fd0599d0c5e3f4
generated_at: '2026-11-16T11:07:11+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 91d7e92533929efb698f
source_anchor: a scalable evaluation suite for multi-agent reinforcement learning
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:11+00:00'
  source_content_hash: 91d7e92533929efb698fdaeaa9310b9010833439cbe4194133fd0599d0c5e3f4
  reading_scope: full_text
---

# Melting Pot：多智能体强化学习的社会泛化评估套件

博客介绍Melting Pot，一个用于多智能体强化学习（MARL）的可扩展评估套件，重点测试智能体对陌生社会情境的泛化能力。它提供21个训练用MARL底层环境和85个以上的独立测试场景，覆盖合作、竞争、欺骗、互惠、信任等社会互动类型，用保留测试场景上的表现对算法进行排名。

**阅读价值：**为MARL研究者提供一个系统性的社会泛化基准，可用于比较不同算法与陌生人（包括人类）互动的有效性，代码在GitHub上公开。

**证据与限制：**当时官方计划持续维护与扩展；分数反映特定测试场景上的社会泛化能力，不等同于真实世界部署表现。

[原文](https://deepmind.google/blog/melting-pot-an-evaluation-suite-for-multi-agent-reinforcement-learning)
