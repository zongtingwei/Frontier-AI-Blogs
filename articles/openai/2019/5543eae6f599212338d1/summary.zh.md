---
article_id: 5543eae6f599212338d1
source_content_hash: 61d0d6fec8a680dd3574e576d464a481ee7cd0bf9ebceefb62ae701c50cdd2bf
generated_at: '2026-12-18T02:47:23+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 61d0d6fec8a680dd3574
source_anchor: Our experiments consider up to 100M lifetimes of 128 concurrent agents
  in each of 100 concurrent servers.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:47:23+00:00'
  source_content_hash: 61d0d6fec8a680dd3574e576d464a481ee7cd0bf9ebceefb62ae701c50cdd2bf
  reading_scope: full_text
---

# Neural MMO：面向强化学习的大规模多智能体游戏环境

博客介绍 OpenAI 发布的 Neural MMO，一个用于强化学习智能体的持久开放多智能体游戏环境，支持大量可变数量的智能体（实验中100个并发服务器各128个智能体）。环境包含程序生成的地图、食物与水采集系统和三种战斗方式，官方报告显示增加并发玩家数会扩大探索范围，增加种群数会促进生态位分化。

**阅读价值：**可用于了解多智能体强化学习基准环境的设计标准（持久性、规模、效率、可扩展性），以及源码发布中基于 PyTorch 和 Ray 的分布式训练实现。

**证据与限制：**评测结果为作者在自家环境中的初始实验和锦标赛式对比，非第三方验证；环境当时计划开源扩展，后续维护情况原文未说明。

[原文](https://openai.com/index/neural-mmo)
