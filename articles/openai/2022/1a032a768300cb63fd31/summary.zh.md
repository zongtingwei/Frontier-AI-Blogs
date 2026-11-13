---
article_id: 1a032a768300cb63fd31
source_content_hash: bdfd9f46b58d4c39e4137ff9b5f2b4f5a3c0d668808875597947d6003877809b
generated_at: '2026-11-13T07:45:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6c65d6c471e201
source_anchor: a fixed "gold-standard" reward model plays the role of humans, providing
  labels
validation: schema, Chinese text, exact source anchor, source version
---

# 奖励模型过度优化的缩放规律

研究使用固定的“金标准”奖励模型代替人类提供标签，训练代理奖励模型，考察强化学习与 best-of-n 采样持续优化代理分数时，金标准分数如何变化。结果发现，两种优化方法对应不同函数形式，其系数随奖励模型参数量平滑变化；研究还分析数据规模、策略参数量及 KL 惩罚的影响，以量化代理目标过度优化问题。

**阅读价值：**为比较奖励优化方法、研究优化强度与代理失真之间的关系提供实验参考。

**证据与限制：**实验以模型分数模拟真实偏好，不能直接等同于人类评价或实际对齐程度；所给摘要未提供具体函数、系数及完整实验范围。

[原文](https://openai.com/index/scaling-laws-for-reward-model-overoptimization)
