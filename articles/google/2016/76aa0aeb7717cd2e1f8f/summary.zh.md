---
article_id: 76aa0aeb7717cd2e1f8f
source_content_hash: 40d7400c96ad597d7d0adfa279c9fa8bec987548e330f4938a51659a569de669
generated_at: '2026-11-16T15:47:01+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 40d7400c96ad597d7d0a
source_anchor: Our learned algorithms, implemented by LSTMs, outperform generic, hand-designed
  competitors on the tasks for which
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:01+00:00'
  source_content_hash: 40d7400c96ad597d7d0adfa279c9fa8bec987548e330f4938a51659a569de669
  reading_scope: full_text
---

# Learning to learn by gradient descent by gradient descent：用 LSTM 学习优化算法的技术报告

该报告提出将优化算法的设计本身作为学习问题：用两层 LSTM（每层 20 个隐藏单元）作为可学习的更新规则（LSTM optimizer），对每个参数坐标独立运作并共享权重，通过截断 BPTT 和 ADAM 训练优化器，训练目标为优化轨迹上加权损失之和。训练采用对被优化者梯度不依赖优化器参数的假设以避免二阶导数，并使用带对数压缩的梯度预处理。在 10 维随机二次函数上，学习到的优化器显著优于 SGD、RMSprop、ADAM 和 NAG；在 MNIST 小型 MLP 上也大幅超越基线，并能泛化到不同隐藏单元数（20→40）、层数（1→2）及更长步数（100→200 步），但对 ReLU 激活函数的迁移失败。CIFAR-10 卷积网络实验中，报告使用两个坐标wise LSTM（分别负责全连接层和卷积层参数），在 CIFAR-10、CIFAR-5、CIFAR-2 上均比基线收敛更快，且仅在标签子集上训练的优化器能迁移到完整数据集。Neural Art 实验中，仅在 64x64 分辨率、单一风格上训练的优化器能泛化到 128x128 分辨率、新风格与新内容图，且优于标准优化器。附录 D 还提出带全局平均单元（GAC）和外部记忆的 NTM-BFGS 架构，理论上可模拟（L-)BFGS，但这些扩展未在 CIFAR 等主要实验中使用。

**阅读价值：**帮助机器学习研究者了解'学习优化器'这一元学习思路的原始设定、训练技巧（梯度预处理、轨迹加权目标、早期停止防过拟合）及迁移能力边界，可作为阅读后续 learned optimizer 研究的基础文献参考。

**证据与限制：**报告结果基于当时实验：学习到的优化器仅在训练分布相似的问题上占优，换激活函数（sigmoid→ReLU）即失效；对比基线均只调学习率、其余用默认参数；学习优化器训练本身开销大；附录中的 GAC 与 NTM-BFGS 架构属理论性扩展，未在主实验验证。

[原文](https://arxiv.org/pdf/1606.04474)
