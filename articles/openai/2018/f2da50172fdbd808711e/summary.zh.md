---
article_id: f2da50172fdbd808711e
source_content_hash: f50c120c1ffd6dd977289e7a1cf902edc4cd6b27eb3a52133ff28ab2388b4216
generated_at: '2026-11-13T07:50:17+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 1442c1ffb9df3f
source_anchor: Early on in training, the agent begins every episode near the end of
  the demonstration.
validation: schema, Chinese text, exact source anchor, source version
---

# 从一次示范中学习 Montezuma’s Revenge

文章介绍利用一次人类示范构造逆向课程：先从示范末尾状态启动游戏，再随能力提高逐步前移起点，用 PPO 直接优化得分。官方报告最高分74500，说明在该任务中绕过困难探索后可学到较强策略；但粘滞动作测试平均分降至10000，随机动作扰动下为8400，反映最高成绩与稳健泛化之间仍有明显差距。

**阅读价值：**为稀疏奖励任务提供分离探索与策略学习的实验思路，也展示如何借助示范状态设计课程，而不要求智能体逐步模仿示范动作。

**证据与限制：**训练需要访问示范中的完整游戏状态并将环境重置到这些状态；结果对超参数和随机运行敏感，部分运行不收敛，在其他所测游戏中也未完成全部课程。

[原文](https://openai.com/index/learning-montezumas-revenge-from-a-single-demonstration)
