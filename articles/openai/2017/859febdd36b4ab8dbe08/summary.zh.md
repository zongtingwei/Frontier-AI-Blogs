---
article_id: 859febdd36b4ab8dbe08
source_content_hash: 07afbf1c55a32e30b47d9e98b30c89c131e9dc0f7fb1da869bce892a26a7e419
generated_at: '2026-11-13T07:54:29+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2e8e01345af147
source_anchor: we enhance our critics so they can access the observations and actions
  of all the agents
validation: schema, Chinese text, exact source anchor, source version
---

# 学习合作、竞争与沟通

文章介绍多智能体算法 MADDPG，通过集中训练、分散执行，使智能体学习合作与竞争。训练时，每个智能体的独立 critic 可以访问所有智能体的观察和动作；测试时无需中央 critic，而是依据自身观察及对其他智能体行为的预测行动。官方报告，该方法在所测试任务中均优于 DDPG，并展示了协作追逐、信息传递和避免碰撞的行为。

**阅读价值：**帮助理解多智能体训练中其他策略不断变化带来的困难，以及集中式 critic 如何为协作和通信提供更有效的学习信号。

**证据与限制：**证据限于文中模拟任务，未给出完整数值或统计细节；不能据此推断任意规模、任意真实环境中的多智能体系统都能稳定学习。

[原文](https://openai.com/index/learning-to-cooperate-compete-and-communicate)
