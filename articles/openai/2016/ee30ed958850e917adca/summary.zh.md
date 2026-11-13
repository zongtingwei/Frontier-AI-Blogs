---
article_id: ee30ed958850e917adca
source_content_hash: d3160f053c84ee0814d219bf0216d4007d72ebe3360963b540e6d3c81dca684e
generated_at: '2026-11-13T07:54:21+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 967947ca397350
source_anchor: The activations of the RNN store the state of the "fast" RL algorithm
validation: schema, Chinese text, exact source anchor, source version
---

# RL²：通过慢速强化学习获得快速强化学习能力

文章提出 RL²，用循环神经网络表示快速强化学习算法，再通过通用强化学习算法缓慢学习其权重；网络接收观察、动作、奖励和终止标记，并在同一任务的不同回合间保留状态。官方报告，在随机多臂老虎机与有限 MDP 实验中，训练后的模型在新任务上接近具有最优性保证的人工设计算法，并在视觉导航中展示了处理高维问题的能力。

**阅读价值：**提供以网络状态承载任务内学习、以权重承载跨任务经验的设计思路，可用于研究少量交互下的任务适应。

**证据与限制：**接近具有最优性保证的算法不意味着 RL² 自身具备相同保证；摘要未给出具体指标，也未证明其能泛化到任意新任务。

[原文](https://openai.com/index/rl2)
