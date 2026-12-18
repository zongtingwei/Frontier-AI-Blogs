---
article_id: f2da50172fdbd808711e
source_content_hash: 042d98d6aff42a765c7ebae4b02aa6323c9ea70d7a9151f8f1601e8c9b61f192
generated_at: '2026-12-18T02:47:34+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 042d98d6aff42a765c7e
source_anchor: the agent plays a sequence of games starting from carefully chosen
  states from the demonstration
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:47:34+00:00'
  source_content_hash: 042d98d6aff42a765c7ebae4b02aa6323c9ea70d7a9151f8f1601e8c9b61f192
  reading_scope: full_text
---

# 从单次人类演示学习 Montezuma's Revenge：演示状态重置课程方法

OpenAI 博客介绍用单次人类演示训练智能体在 Atari 游戏 Montezuma's Revenge 上取得 74,500 分，超过此前已发表结果。方法是将每个 RL 回合从演示中的状态重置开始，先用 PPO 从演示末尾附近学习，当智能体在至少 20% 的 rollouts 中追平或超过演示者剩余部分得分时，逐步把起点向游戏开头回移，最终无需演示从起始状态完整通关。这样把探索问题分解为短动作序列的子任务课程，使学习时间从 exp(N) 降为线性 N。

**阅读价值：**可用于理解如何用演示状态重置构造课程来分离并简化 RL 中的探索与学习问题；方法直接优化游戏得分而非模仿演示，避免过拟合次优演示，博客还给出与 DeepMind 模仿学习方法的对比及 PPO 熵系数等超参数调参经验。

**证据与限制：**结果限于 Montezuma's Revenge 等特定 Atari 游戏；该方法需要重置环境到任意状态并访问演示中的完整游戏状态，而模仿学习方法无此要求。方法在 Gravitar 和 Pitfall 等游戏上未能找到有效的课程训练超参数，且不同运行间存在较大随机波动，部分运行不收敛。在扰动评估下泛化仍弱于人类：sticky action 测试平均得 10,000 分，1% 随机动作测试平均 8,400 分。

[原文](https://openai.com/index/learning-montezumas-revenge-from-a-single-demonstration)
