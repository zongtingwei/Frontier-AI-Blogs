# 事后经验回放（HER）

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-07-05

这篇摘要提出 Hindsight Experience Replay（HER），以提高稀疏二元奖励下的学习效率，减少复杂奖励设计需求，并可与任意离策略强化学习算法结合。研究在机械臂推动、滑动物体及抓取放置三项任务中，仅用任务是否完成作为奖励；消融实验表明 HER 是这些环境中实现训练的关键组成部分。作者还报告，仿真训练得到的策略能够部署到实体机器人并完成任务。

### 用途

为目标导向机器人任务中的稀疏奖励学习提供方法参考，并展示结合消融实验与实体迁移检验方法作用的路线。

### 证据与限制

页面仅有摘要，未解释经验重标记细节，也未给出成功率、样本量或实体测试规模，不能据此量化收益或泛化范围。

[原文](https://openai.com/index/hindsight-experience-replay)
