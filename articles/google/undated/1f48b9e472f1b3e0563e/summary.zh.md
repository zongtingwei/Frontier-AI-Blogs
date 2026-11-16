---
article_id: 1f48b9e472f1b3e0563e
source_content_hash: 146190333b5dbc7226ac0d37315ebf7b822db0bba07a7f334b8e516cb1bdc88c
generated_at: '2026-11-16T15:49:44+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 146190333b5dbc7226ac
source_anchor: replacing the conventional exploration heuristics for A3C, DQN and
  Dueling agents
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:44+00:00'
  source_content_hash: 146190333b5dbc7226ac0d37315ebf7b822db0bba07a7f334b8e516cb1bdc88c
  reading_scope: full_text
---

# NoisyNet：用可学习参数噪声驱动深度强化学习探索

报告提出 NoisyNet，将线性层的权重和偏置表示为 μ + σε，其中噪声方差 σ 为可学习参数，与网络其余权重一起通过强化学习损失用梯度下降优化，从而把探索所需的随机扰动从手工启发式（ε-greedy、熵奖励）改为自动学习的参数空间噪声。噪声分布支持独立高斯和因子化高斯两种，DQN/Dueling 使用因子化噪声并在每次优化后重采样参数，A3C 使用独立噪声并在整个 roll-out 中固定噪声以保持 on-policy 一致性，同时移除熵奖励项。在 57 个 Atari 游戏上的评测显示，中位数人类归一化得分相比基线：NoisyNet-DQN 提高 48%（中位数 83→123），NoisyNet-Dueling 提高 30%（132→172），NoisyNet-A3C 提高 18%（80→94），部分游戏从低于人类提升到超人类水平（如 Beam rider、Asteroids、Freeway），计算开销很小。分析发现网络最后层的噪声参数随训练下降，但倒数第二层不一定，表明 NoisyNet 形成问题特定的探索策略而非固定策略。

**阅读价值：**可用于理解参数空间噪声作为深度 RL 探索机制的原理与实现，包括噪声线性层公式、两种噪声分布的取舍、初始值设置（σ=0.017，因子化 σ0=0.5）以及 DQN、Dueling、A3C 三种算法的具体修改方式；附有完整伪代码，便于在现有深度 RL 算法中替换 ε-greedy 或熵奖励进行探索改进。

**证据与限制：**结果限于 57 个 Atari 游戏，每种配置 3 个种子，报告未在其他环境验证；改进也可能部分来自修改后的损失函数对优化的影响，探索与优化两种效应尚未被严格分离；报告建议该方法可推广到 DDPG、TRPO、C51 等算法及 LSTM，但此类扩展仅为展望，未提供实验证据。

[原文](https://arxiv.org/pdf/1706.10295)
