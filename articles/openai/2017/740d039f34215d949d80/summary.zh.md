---
article_id: 740d039f34215d949d80
source_content_hash: 76bdc9416e2eabe99d7d59bc9d3d50b7ab95be2043ed9c73d2e7a60bac239514
generated_at: '2026-11-13T07:52:24+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6c4ae0a508125d
source_anchor: We also demonstrate an 80% success rate on real-world grasp attempts
validation: schema, Chinese text, exact source anchor, source version
---

# 用于机器人抓取的域随机化与生成模型

这篇摘要将域随机化用于物体合成，以数百万个程序化生成、外形不真实的独特物体训练抓取规划网络。针对同一物体可能存在多种成功抓取方式，研究提出自回归模型，将场景传感器输入映射为抓取动作的概率分布。作者报告，仅用随机仿真物体训练后，对未见过的逼真物体进行仿真测试时成功率超过 90%，实体抓取尝试成功率为 80%。

**阅读价值：**为缓解抓取训练物体种类不足提供数据生成思路，并展示用概率分布表达多种可行抓取动作的方法。

**证据与限制：**仿真与实体成功率属于不同测试条件；摘要未提供尝试次数、物体构成或不确定性，不能视为任意物体上的通用成功率。

[原文](https://openai.com/index/domain-randomization-and-generative-models-for-robotic-grasping)
