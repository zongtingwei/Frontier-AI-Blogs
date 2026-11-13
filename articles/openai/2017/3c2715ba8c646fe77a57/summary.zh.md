---
article_id: 3c2715ba8c646fe77a57
source_content_hash: 9004aab4595f6c2b623418863a7986a4e63ef9ee8407602e28253f2f3eb578c8
generated_at: '2026-11-13T07:52:24+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6c4ae0a508125d
source_anchor: We train on a distribution over tasks, sharing the sub-policies while
  learning a new master policy
validation: schema, Chinese text, exact source anchor, source version
---

# 学习可复用的策略层次

文章介绍分层强化学习算法 meta-learning shared hierarchies（MLSH）：主策略按固定时间间隔选择子策略，将长时程任务转化为较短的高层动作序列。训练时跨任务共享子策略，并为每个采样任务重新学习主策略，以寻找有助于快速适应新任务的行为组件。在九种迷宫组成的 MuJoCo Ant 导航环境中，算法发现不同方向的行走或爬行技能，并将其复用于更大的任务。

**阅读价值：**为长时程控制和跨任务技能复用提供具体结构，可参考其共享子策略、重训主策略的元学习设计。

**证据与限制：**展示主要来自模拟导航环境；正文没有给出系统性量化对照，不能据此推断任意任务或实体机器人上的迁移效果。

[原文](https://openai.com/index/learning-a-hierarchy)
