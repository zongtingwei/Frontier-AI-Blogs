---
article_id: 28cca797df1a552758ff
source_content_hash: 9d7ef28f27ba25938870466f23171f482cb6ceb3709863bedba067450f443c71
generated_at: '2026-11-16T15:45:19+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 9d7ef28f27ba25938870
source_anchor: the actors interact with their own instances of the environment by
  selecting actions according
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:45:19+00:00'
  source_content_hash: 9d7ef28f27ba25938870466f23171f482cb6ceb3709863bedba067450f443c71
  reading_scope: full_text
---

# Ape-X 分布式优先经验回放报告：大规模深度强化学习的行动-学习解耦架构

报告提出 Ape-X 分布式架构，将深度强化学习中的行动（acting）与学习（learning）解耦：数百个 actor 在 CPU 上各自与环境实例交互、按共享神经网络策略生成经验并在线计算初始优先级，写入共享的集中式回放内存；单个 GPU learner 按优先级采样最有用的经验更新网络参数并周期性回传给 actor。报告将此框架分别与 DQN 变体（结合 double Q-learning、多步回报、dueling 网络）和基于 DDPG 的连续控制方法结合，得到 Ape-X DQN 与 Ape-X DPG。在 Atari 的 57 个游戏上，Ape-X DQN 使用 360 个 actor（约 50K FPS 数据生成）、回放内存软上限 200 万条转换，训练 5 天达到 434% 的中位数人类归一化分数（no-op starts）、358%（human starts），超过 Rainbow、C51 等基线且无需逐游戏调参；缩放实验显示性能随 actor 数从 8 增至 256 持续提升。消融分析表明，单纯的经验新近性或策略多样性均不足以解释性能提升，主要收益来自更多数据的探索与防过拟合效果。

**阅读价值：**适合分布式强化学习系统设计者参考：报告给出 actor/learner 伪代码、数据存储与优先级采样的 TensorFlow 实现、批处理通信与压缩策略、系统瓶颈（CPU 为回放服务器主要瓶颈）与容错机制等实践细节，并提供了回放容量、actor 数量、探索策略多样性对性能影响的系统性实验结论。

**证据与限制：**结果基于 Atari 57 个游戏与 DeepMind Control Suite 的四个连续控制任务（Humanoid、Manipulator）模拟环境，非真实世界数据；Ape-X 依赖可并行生成大量数据的场景，报告明确指出数据获取成本高的场景不适用。不同基线分数引自各自原始论文，实验设置可能不完全可比。Figure 5 的回放容量实验中，Wizard Of Wor 在 replay size 250K 时出现过一次训练发散，属辅助实验现象而非主要实验结果。

[原文](https://arxiv.org/pdf/1803.00933)
