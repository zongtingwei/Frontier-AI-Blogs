---
article_id: 0ec1aa4d25c6af09dde1
source_content_hash: d58d65f9a92e54da936db6eefe6c4a5bb62c2f72b4a7c3aea6a77d4ac0218bac
generated_at: '2026-11-13T07:54:29+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2e8e01345af147
source_anchor: We also point out a connection between Q-learning methods and natural
  policy gradient methods.
validation: schema, Chinese text, exact source anchor, source version
---

# 策略梯度与软 Q-learning 的等价关系

研究摘要指出，在熵正则化强化学习设定下，软 Q-learning 与一种策略梯度方法存在精确等价关系，并讨论了与自然策略梯度的联系。作者报告，熵正则化版本在 Atari 上达到与标准版本相当或略好的表现，还构造了无需目标网络或 ε-greedy 探索调度、学习动态接近 A3C 的 Q-learning 方法。

**阅读价值：**为统一理解价值学习与策略优化提供理论视角，可作为比较算法更新机制和探索正则化作用的研究参考。

**证据与限制：**等价结论有熵正则化等设定约束，不能泛化为所有 Q-learning 与策略梯度实现都相同；页面未提供证明、具体分数或实验细节。

[原文](https://openai.com/index/equivalence-between-policy-gradients-and-soft-q-learning)
