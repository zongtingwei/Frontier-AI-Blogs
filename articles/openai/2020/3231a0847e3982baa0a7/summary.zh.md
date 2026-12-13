---
article_id: 3231a0847e3982baa0a7
source_content_hash: c83c6138d4c97a46cd2a8d5ccaba090bfd05ac6635afbbd7db962270de4be8e6
generated_at: '2026-12-13T13:20:38+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c83c6138d4c97a46cd2a
source_anchor: Leveraging Procedural Generation to Benchmark Reinforcement Learning
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:20:38+00:00'
  source_content_hash: c83c6138d4c97a46cd2a8d5ccaba090bfd05ac6635afbbd7db962270de4be8e6
  reading_scope: full_text
---

# Procgen Benchmark：用程序化生成评测强化学习的样本效率与泛化能力（报告）

该报告（ICML 2020 论文）介绍 Procgen Benchmark：16 个程序化生成的类游戏环境，用于同时评测强化学习智能体的样本效率与泛化能力，每个环境可分别生成训练与测试关卡集。环境统一使用 15 维离散动作空间和 64×64×3 RGB 观测，支持 easy/hard 两种难度，超过 99% 的关卡被认为可解。默认协议用 PPO 训练 200M timesteps（约 24 GPU-hrs 加 60 CPU-hrs），泛化评测推荐在 500 个关卡上训练、在未见关卡上做零样本测试。关键发现：智能体在小型训练集上严重过拟合，需多达 10,000 个关卡才能缩小泛化差距；固定关卡序列训练会让训练表现好但测试几乎为零；放大 IMPALA-CNN 通道数（×1/×2/×4）可同时提升样本效率和泛化，而 Nature-CNN 几乎无法训练；PPO 整体比 Rainbow 更稳定，但 Rainbow 在部分环境更好。

**阅读价值：**可作为 RL 泛化与样本效率研究的开源基准使用（代码在 github.com/openai/procgen），报告给出完整超参数、归一化得分定义和实验协议，可直接复现或引用其结论设计实验；其训练集大小、模型规模消融结果也可作为方法选择的参考依据。

**证据与限制：**结果基于 PPO 与 Rainbow 两者的特定实现，超参数仅做了有限扫描；环境以 Atari/Gym Retro 风格的视觉识别与运动控制为主，默认设计规避了探索与记忆需求（相关变体需另开模式）；训练 200M timesteps、500 关卡等协议选择是实验性约定而非最优标准；泛化结论限于这些游戏化环境，未必直接推广到更复杂或连续控制场景。

[原文](https://arxiv.org/pdf/1912.01588)
