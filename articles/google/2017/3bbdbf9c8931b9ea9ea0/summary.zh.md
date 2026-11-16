---
article_id: 3bbdbf9c8931b9ea9ea0
source_content_hash: 7590794ca95e74c9cb3a51e33e399c283d8c95fe0ed8629c822364f06beaf9e2
generated_at: '2026-11-16T15:45:06+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7590794ca95e74c9cb3a
source_anchor: We use population sizes between 10 and 80, where each member of the
  population is itself a distributed
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:45:05+00:00'
  source_content_hash: 7590794ca95e74c9cb3a51e33e399c283d8c95fe0ed8629c822364f06beaf9e2
  reading_scope: full_text
---

# Population Based Training（PBT）：种群式神经网络权重与超参数联合在线优化技术报告

该报告提出 Population Based Training（PBT），一种异步的种群式优化算法，在固定计算预算下同时优化模型权重和超参数。算法中每个种群成员周期性地执行 exploit（复制种群中表现更优成员的权重与超参数，可用 t-test 选择或 truncation 选择）和 explore（对超参数按 1.2/0.8 等因子扰动或重新采样）操作，从而在训练过程中自动发现超参数调度而非固定的一组超参数。实验方面：UNREAL 在 DeepMind Lab 上以 40 个成员的种群将平均人类归一化成绩从 93% 提升到 106%；FuN 在 4 个 Atari 游戏上从 147% 提升到 181%；A3C 在 StarCraft II 上从 36% 提升到 39%；Transformer 在 WMT 2014 英德翻译上以 32 个成员的种群直接优化 BLEU，验证集从 23.71 提高到 24.23，测试集从 22.30 提高到 22.65；GAN（WGAN-GP，DCGAN 类架构，CIFAR 训练）CIFAR Inception 分数从 6.39 提高到 6.80，对应 ImageNet Inception 分数 6.45 提高到 6.89。消融分析显示种群小于 10 时方差大且效果差，20 至 40 已足够；收益主要来自超参数自适应与模型选择二者的结合。

**阅读价值：**可用于理解如何在并行训练框架内以较小改动实现权重和超参数的联合在线调优；报告中给出了不同领域的具体设置（种群规模、exploit/explore 策略、ready 阈值、评估指标）和实现要点（共享数据存储、检查点恢复），对设计分布式超参数调优系统有直接参考价值；4.4 节的设计空间分析（种群规模、exploit 类型、优化目标、超参数自适应）可用于指导实践配置。

**证据与限制：**结果基于报告当时的实验设置：RL 结果为特定游戏/关卡上的最好成员平均成绩，机器翻译使用的是缩小批尺寸的 Transformer base 单 GPU 配置（非当时最先进水平），GAN 结果限于 CIFAR 上的 DCGAN 类架构并以 Inception 分数衡量，未做人工质量评估；PBT 本质上是贪心算法，种群过小可能陷入局部最优；报告中所有性能提升均为该实验条件下的经验对比，未提供跨更多任务的泛化验证。

[原文](https://arxiv.org/pdf/1711.09846)
