---
article_id: 48f3b1e45618b47845e9
source_content_hash: a132e15f7dd5a241c29ac000ae37bd877f43296561b7eb47225523b660c64788
generated_at: '2026-11-16T11:12:19+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: a132e15f7dd5a241c29a
source_anchor: there is in fact a variant of Bellman's equation which predicts all
  possible outcomes
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:19+00:00'
  source_content_hash: a132e15f7dd5a241c29ac000ae37bd877f43296561b7eb47225523b660c64788
  reading_scope: full_text
---

# 超越平均奖励的分布式强化学习

博客介绍将强化学习从预测平均奖励改为建模完整价值分布的方法，并用分布式Bellman方程分别保留不同结果。研究者在DQN中把单一输出改为51个可能值并更换学习规则，报告其用25%的训练时间达到已训练DQN的75%性能，且大幅超过可比方法。Atari实验还显示，分布可呈现部分可观测性和智能体自身行为造成的不确定性。

**阅读价值：**为区分安全与风险选择、拆解随机性来源，以及设计辅助预测和分布式价值学习提供具体方法与实验参照。

**证据与限制：**结果来自论文中的Atari 2600等实验，作者也指出方法仍处早期；不能据此推断所有环境或实际任务都会获得同等收益。

[原文](https://deepmind.google/blog/going-beyond-average-for-reinforcement-learning)
