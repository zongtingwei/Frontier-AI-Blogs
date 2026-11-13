---
article_id: c1af6b88bb0c5265898e
source_content_hash: 1906e36794914b7939cc20aa7f7db5380ab2a679bbaf29723f811c05017973c7
generated_at: '2026-11-13T07:52:24+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6c4ae0a508125d
source_anchor: It can be combined with an arbitrary off-policy RL algorithm and may
  be seen as
validation: schema, Chinese text, exact source anchor, source version
---

# 事后经验回放（HER）

这篇摘要提出 Hindsight Experience Replay（HER），以提高稀疏二元奖励下的学习效率，减少复杂奖励设计需求，并可与任意离策略强化学习算法结合。研究在机械臂推动、滑动物体及抓取放置三项任务中，仅用任务是否完成作为奖励；消融实验表明 HER 是这些环境中实现训练的关键组成部分。作者还报告，仿真训练得到的策略能够部署到实体机器人并完成任务。

**阅读价值：**为目标导向机器人任务中的稀疏奖励学习提供方法参考，并展示结合消融实验与实体迁移检验方法作用的路线。

**证据与限制：**页面仅有摘要，未解释经验重标记细节，也未给出成功率、样本量或实体测试规模，不能据此量化收益或泛化范围。

[原文](https://openai.com/index/hindsight-experience-replay)
