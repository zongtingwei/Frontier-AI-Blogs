# Neuron 综述：神经科学启发的 AI（Hassabis 等，DeepMind）

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/24cdd7282acb17d851b84ee27ef05cdeae5c978dd6f4531fbe493b3fce812659.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2017-07-19

这是 DeepMind 团队发表在 Neuron 的综述报告，作者为 Demis Hassabis、Dharshan Kumaran、Christopher Summerfield 和 Matthew Botvinick。报告梳理了神经科学与 AI 交织的历史：深度学习源于 McCulloch-Pitts 神经元、PDP 分布式表征及 V1 视觉皮层研究，强化学习的时序差分（TD）方法源于动物条件化实验。报告用四个'当下'案例说明神经科学持续启发 AI：注意力机制（如 glimpse 模型与 DRAW）、情景记忆与经验回放（DQN 的 experience replay 对应海马-新皮层互补学习系统）、工作记忆（LSTM 与可微分神经计算机 DNC 分离控制与存储）、持续学习（EWC 弹性权重固化对应突触巩固）。'未来'部分讨论直觉物理理解、高效学习、迁移学习、想象与规划等方向；并指出反向传播可由随机反馈权重和预测编码网络近似实现。报告还提出'虚拟脑分析'概念及 AI 反哺神经科学的例子（多巴胺神经元活动与 TD 误差吻合、CNN 解释腹侧视觉流表征）。

### 用途

适合想系统了解神经科学思想如何塑造深度学习与强化学习关键机制的读者；可作为 AI 与计算神经科学交叉研究的入门综述和文献索引，其历史脉络梳理和未来方向清单（直觉物理、元学习、持续学习、基于模拟的规划）可直接用于选题参考。

### 证据与限制

属 2017 年发表的综述与观点性报告，列举的技术（如 DQN、EWC、DNC）仅为当时进展，不代表其后领域发展；对 grid code 支持抽象推理等神经科学证据，报告本身注明'需进一步验证'；报告为理论归纳，并非新的实验评测结果，引用的模型性能均来自各自原始论文。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/ai-and-neuroscience-a-virtuous-circle/Neuron.pdf)
