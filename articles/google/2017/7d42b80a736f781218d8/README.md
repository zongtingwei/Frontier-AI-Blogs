# Matching Networks：基于注意力与非参数记忆的单样本学习技术报告

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/b7de55ec0d5ba731f1646e6734167551b98253c2de7a7e8f26944de5c3095844.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2017-12-29

该报告（arXiv:1606.04080，Google DeepMind）提出 Matching Networks，将单样本学习建模为集合到集合的映射：给定小型标注支持集 S 和未标注样本，用基于余弦距离 softmax 的注意力机制输出标签预测，形式上统合了 KDE 与 kNN 方法；嵌入函数 f 和 g 可通过 Full Context Embeddings（双向 LSTM 和带 read-attention 的 attLSTM）以整个支持集为条件。训练采用元学习策略，按“测试与训练条件需匹配”原则，逐 episode 从任务分布中采样类别集和支持集与批次（如 5-way 1-shot）优化目标。评测涵盖 Omniglot、ImageNet（rand、dogs 及新提出的 miniImageNet）和 Penn Treebank 语言任务：Omniglot 20-way 1-shot 从 88.0% 提至 93.8%，miniImageNet 5-way 1-shot 达 46.6%（含 FCE 与微调），randImageNet 5-way 1-shot 从 Inception 基线的 87.6% 提至 93.2%；但 dogsImageNet 上 58.8% 低于基线 59.8%，语言任务上仅为 LSTM-LM oracle 上限（72.8%）的约一半（k=3 时 38.2%）。

### 用途

适合了解少样本/元学习早期代表方法的模型设计与训练策略，包括匹配注意力公式、FCE 结构细节和 miniImageNet 等基准任务的定义与类别划分，可用于复现对比或教学讲解非参数化记忆与度量学习结合的思路。

### 证据与限制

报告自述支持集增大时每次梯度更新计算代价上升；在标签分布偏细粒度（dogsImageNet）时性能反而下降约 1%，作者推测与训练采样策略未针对细粒度标签集有关。语言任务结果与全数据训练的 LSTM-LM 差距大，模型仅用简单编码器；所有结果为报告发布时的实验数值，Full Context Embeddings 在 Omniglot 上未带来明显提升。

[原文](https://arxiv.org/pdf/1606.04080)
