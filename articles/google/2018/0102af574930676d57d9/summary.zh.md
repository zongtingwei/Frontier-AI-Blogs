---
article_id: 0102af574930676d57d9
source_content_hash: e415d9e3880cb4adf0d6f179b6f89a30d8400ad824e1c67f6f20481830225328
generated_at: '2026-11-16T15:45:06+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e415d9e3880cb4adf0d6
source_anchor: stores examples in memory and then uses a context-based lookup to directly
  modify the weights of a neural network
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:45:06+00:00'
  source_content_hash: e415d9e3880cb4adf0d6f179b6f89a30d8400ad824e1c67f6f20481830225328
  reading_scope: full_text
---

# MbPA：基于情景记忆的神经网络参数局部自适应方法（ICLR 2018 报告）

报告提出 Memory-based Parameter Adaptation（MbPA），由 DeepMind 团队发表于 ICLR 2018。方法在标准神经网络之外增加一个情景记忆模块（类似 Differentiable Neural Dictionary），训练时存储嵌入键与标签值对，测试时用 K 近邻检索当前输入的上下文，仅对输出网络参数做带高斯先验正则的局部梯度更新，输出后即丢弃这些更新，从而避免长期过拟合。报告给出该更新的最大后验（MAP）推导，并证明注意力加权预测是 MbPA 拟合常数函数的特例。实验覆盖三类场景：（1）Permuted MNIST 连续学习，20 个任务顺序训练，MbPA 优于 MLP 基线，且在除仅存 100 样例外的大多数记忆规模下优于 EWC，且不依赖任务边界标识；（2）ImageNet 增量学习（ResNetV1，先预训练一半类别再引入全部 1000 类），MbPA 在新类上显著快于参数模型和混合模型，0.1 epoch 时新类 top-1 为 46.2%（参数模型 16.2%），约 30 epoch 后参数模型才追平；在不平衡数据（一半新类只用十分之一数据）下 20 epoch 后 MbPA 仍领先两类基线；（3）语言建模领域迁移，在 PTB 与 WikiText-2 上对 LSTM 输出 softmax 层做测试时自适应，PTB 测试困惑度从 59.6 降至 54.3（LSTM+MbPA，改善 5.3），WikiText-2 上 LSTM+MbPA+cache 达 49.4（较基线降 16.5），且按词频分桶显示低频词改善更明显。

**阅读价值：**适合研究持续学习、增量学习和测试时自适应的读者：报告给出了可复用的记忆增强架构细节、超参设置（如 WikiText-2 最优 N=5000、K=256、T=1、α=0.15）、MAP 推导与注意力等价性证明，可作为设计测试时快速适应机制的参考；附录中的记忆规模、近邻数和学习率敏感性分析对复现有直接帮助。

**证据与限制：**结果基于报告当时的实验设置：连续学习限于 Permuted MNIST 小型 MLP 与像素嵌入，增量学习限于 ImageNet 与 ResNetV1，语言建模基于单层 LSTM 且测试集较小（PTB 不足 8 万词）需额外 L2 正则防过拟合；方法在推理时对每个输入执行多次梯度步骤，会带来额外计算开销；报告未展示强化学习或其他领域的结果，性能随超参（记忆大小、近邻数）变化且在约 40 万条记忆、50 个近邻后饱和，这些边界需在借鉴时考虑。

[原文](https://arxiv.org/pdf/1802.10542)
