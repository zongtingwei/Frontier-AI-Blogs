---
article_id: d82bfc8fbf3b10a12df7
source_content_hash: f4fb898e8b0f569c3a53945130fa42469eb3b81f56beefee192230b32e6158bb
generated_at: '2026-11-13T07:52:11+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 9053809617a4d8
source_anchor: Our results show that HER can learn successful policies on most of
  the new robotics problems
validation: schema, Chinese text, exact source anchor, source version
---

# 机器人研究的基础组件：仿真环境与 HER

文章介绍八个基于 Fetch 与 ShadowHand 的机器人仿真环境，以及 Hindsight Experience Replay（HER）的 Baselines 实现。HER 将失败轨迹中实际达到的目标重新作为训练目标，使智能体从稀疏奖励中获得学习信号；官方报告 DDPG 加 HER 在多数新任务中表现良好。文章还提出目标选择、偏差修正和多步回报等后续研究方向。

**阅读价值：**为目标条件强化学习提供环境、接口与经验重标记思路，研究建议可用于设计稀疏奖励和样本效率方面的实验。

**证据与限制：**主要比较结果来自仿真任务；文中虽称相关环境训练的模型曾用于实体机器人，却未详述实机验证。HER 的目标替换存在分布偏差，且当时主要适用于离策略算法，后续方向尚属建议。

[原文](https://openai.com/index/ingredients-for-robotics-research)
