---
article_id: 49bd957aa3cd1509fccc
source_content_hash: a57023e9228e1a2562e7a47c632078b0db19c1a5e5119102d49b2ebb8531bdd0
generated_at: '2026-11-13T07:52:11+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 9053809617a4d8
source_anchor: EPG trains agents to have a prior notion of what constitutes making
  progress on a novel task.
validation: schema, Chinese text, exact source anchor, source version
---

# 进化策略梯度：学习用于快速适应的损失函数

文章介绍实验性元学习方法 Evolved Policy Gradients（EPG），把任务经验编码为可学习的损失函数，而非直接编码为策略或策略初始化。内层从头训练策略，外层依据训练后回报用进化策略优化损失网络。官方实验中，在场地右侧目标上学习的损失可帮助智能体学会走向左侧新目标，并在测试中比 PPO 学得更快。

**阅读价值：**为研究学习算法本身的优化、探索先验和任务分布外适应提供参考，尤其适合比较学习损失与学习策略两类元学习路径。

**证据与限制：**泛化证据来自小范围相关任务；学得的损失不太可能直接适用于截然不同的任务。文中明确承认 EPG 以降低通用性换取性能，不能概括为普遍优于标准强化学习。

[原文](https://openai.com/index/evolved-policy-gradients)
