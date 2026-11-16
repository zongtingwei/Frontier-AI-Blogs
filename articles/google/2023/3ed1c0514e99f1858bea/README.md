# SARA-RT 技术报告：用自适应鲁棒注意力将机器人 Transformer 缩放为线性注意力

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/b9aec586c915b42251651f928a202f1d8b21febc36b5ad4cdd2e45746a422bdd.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2023-12-04

该技术报告提出 SARA-RT（Self-Adaptive Robust Attention for Robotics Transformers），通过名为 up-training 的微调方法，将二次复杂度的预训练或已微调的 Transformer 机器人策略转换为高质量的线性注意力版本。方法核心是把输入先经过可学习矩阵 G 与向量 v 的预处理（m = d），使 ReLU 等简单映射能近似常规 softmax 注意力；报告从核化视角给出数学分析，证明随机化 exp 映射可无偏估计 softmax 核。在 Point Cloud Transformer 抓取任务上（模拟器中用 blackbox 优化训练，Kuka IIWA 机械臂上部署），200 次随机物体配置的 AB 测试中 SARA-PCT 平均奖励 0.75，高于常规 PCT 的 0.64，且推理时间在点云规模从 0 到约 5000 点时保持在约 100ms，注意力模块不再成为瓶颈。在 RT-2（5B PaLI-X 骨干）上对 ViT 编码器注入 SARA 后，七个操作任务平均准确率 65.1% 对比常规 RT-2 的 65.8%，泛化任务 diverse pick 48% 对 33%，TPU 前向传播 45.7ms 对 53.2ms（14% 提速）；结合历史帧 H=3 与向量动作表示的变体平均准确率达 76.4%，其中 pick 任务在 36 次评测中 100%。

### 用途

为需要在机器人本体上部署的大规模 Transformer 策略提供了可行的加速路径：可在不重训整个模型的情况下，把已有 RT-2 或点云 Transformer 策略的注意力模块改造成线性注意力，同时了解 up-training 流程、向量动作表示等可复用的工程细节，以及可学习预处理优于固定随机特征的原因。

### 证据与限制

所有结果来自报告作者在特定机器人平台（Kuka IIWA、移动操作机器人数据）和特定任务集合上的评测；RT-2 对比仅在 PaLI-5B 变体上进行，fuser 注入线性注意力的效果未测试（留作未来工作）；更高分辨率图像输入与线性注意力结合仅为规划；up-training 需要下游机器人任务数据进行微调，不同任务和模型架构上的效果未验证。

[原文](https://arxiv.org/pdf/2312.01990)
