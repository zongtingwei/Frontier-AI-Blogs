---
article_id: f0c49f1b3d2edc36b74b
source_content_hash: 48c43700b032dbe9bbe3406ddaef4d8ba96a57e6c5265b480100ac587dc60692
generated_at: '2026-11-16T15:46:43+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 48c43700b032dbe9bbe3
source_anchor: the learned DNC optimizers are close in performance to the engineered
  optimizers
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:46:43+00:00'
  source_content_hash: 48c43700b032dbe9bbe3406ddaef4d8ba96a57e6c5265b480100ac587dc60692
  reading_scope: full_text
---

# 用梯度下降学习无需梯度下降的学习：RNN 黑盒优化器报告

该报告提出用元学习方法训练 RNN（LSTM 与 DNC）作为无梯度黑盒优化器：以 GP 先验采样大量可微合成函数作为训练分布，用 BPTT 加 Adam 训练，轨迹长度经课程学习从 T=10 渐增至 T=100，并比较求和损失、观测改进（OI）与期望改进（EI）三种元损失。评测显示：在训练分布及 Branin、Hartmann 等基准上，维度 6 以上时 DNC 优化器在 T=100 步训练视界内收敛快于 Spearmint、TPE 和 SMAC；运行 100 步（不含目标函数求值）DNC 约 0.1 秒、LSTM 约 0.02 秒，而 Spearmint 需上千秒。迁移实验覆盖 GP bandit、粒子控制问题（6 参数）与 HPOLib 超参调优及 CIFAR-100 上 6 超参 ResNet 训练，含 5 并行提案版本的表现与串行相当或略好。

**阅读价值：**了解如何用元学习将采集函数策略蒸馏进 RNN，替代逐次优化采集函数的贝叶斯优化流程；报告给出 EI/OI/sum 三种元损失的对比结论（EI 与 OI 优于 sum）、并行评估的输入编码方案，以及各方法在 100 步视界内的运行时间数据，可用于无梯度优化的方法选型与后续元学习优化器研究参考。

**证据与限制：**优势限于训练视界内（T=100）；训练更长视界困难。每种输入维度需单独训练一个模型，架构不支持可变维度。训练时需目标函数可微以反传（测试时不需要），否则需 REINFORCE 近似。对比结果基于报告所述实验设置（随机平移、缩放、翻转、维度置换扰动及特定基准），为作者报告数据，非独立复现；EI 损失依赖 GP 计算且训练成本较高，GP-UCB 损失在初步实验中表现不佳未被采用。

[原文](https://arxiv.org/pdf/1611.03824)
