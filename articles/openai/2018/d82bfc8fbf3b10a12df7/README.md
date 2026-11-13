# 机器人研究的基础组件：仿真环境与 HER

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-02-26

文章介绍八个基于 Fetch 与 ShadowHand 的机器人仿真环境，以及 Hindsight Experience Replay（HER）的 Baselines 实现。HER 将失败轨迹中实际达到的目标重新作为训练目标，使智能体从稀疏奖励中获得学习信号；官方报告 DDPG 加 HER 在多数新任务中表现良好。文章还提出目标选择、偏差修正和多步回报等后续研究方向。

### 用途

为目标条件强化学习提供环境、接口与经验重标记思路，研究建议可用于设计稀疏奖励和样本效率方面的实验。

### 证据与限制

主要比较结果来自仿真任务；文中虽称相关环境训练的模型曾用于实体机器人，却未详述实机验证。HER 的目标替换存在分布偏差，且当时主要适用于离策略算法，后续方向尚属建议。

[原文](https://openai.com/index/ingredients-for-robotics-research)
