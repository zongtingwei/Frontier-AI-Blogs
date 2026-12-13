---
article_id: c34e3d069dde0bf6be54
source_content_hash: 560bb9e1071cc41089e91c7c0eb451da59c441d29f8571fe106a2bb7346d8b3d
generated_at: '2026-12-13T13:05:17+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 560bb9e1071cc41089e9
source_anchor: models can be made more monosemantic without increas- ing the loss
  by just changing which local minimum the training process finds
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:05:17+00:00'
  source_content_hash: 560bb9e1071cc41089e91c7c0eb451da59c441d29f8571fe106a2bb7346d8b3d
  reading_scope: full_text
---

# Engineering Monosemanticity in Toy Models：用负偏置在玩具模型中工程化单义神经元的技术报告

报告由 Adam S. Jermyn、Nicholas Schiefer、Evan Hubinger 撰写，探索在玩具模型中主动工程化单义性（monosemanticity）。作者使用两层架构（线性层加偏置、非线性激活、线性输出层），非线性维度 k 可独立于输入维度 d 和特征数 N 设置，在三个任务上实验：特征解码器、随机重投影器和绝对值计算器。特征分布模拟语言模型数据性质（N=512、d=64、特征稀疏且频率不均，含均匀和幂律两种）。关键发现：一，在特征稀疏时，不同训练设置可找到损失几乎相同但单义程度差异很大的局部极小值；二，更单义的极小值中神经元带有中等负偏置，多义神经元偏置为正，据此用负初始偏置加仅作用于偏置的慢速权重衰减可稳健地引导训练进入高度单义的极小值，其效果与 L1 正则化相当；三，每层神经元越多模型越单义，但计算成本更高，朴素的稀疏化会显著损害性能；四，结论在 ReLU、GeLU 激活与两种频率分布下均成立（SoLU 实验未得出清晰结果）。机制解释部分发现：单个单义神经元通过去噪干扰并输出特征幅度估计；两个单义神经元则区分特征是真实还是干扰；剩余多义神经元实现近似单位阵的低秩线性映射，用于调整输出置信度。报告还指出方法依赖偏置衰减率与任务学习速度的匹配，较脆弱，且最高度多义模型的算法仍无法解释。

**阅读价值：**为可解释性研究者提供工程化单义神经元的具体训练配方（负初始偏置加偏置专用慢速权重衰减）及其适用条件；提供衡量单义性的定量指标定义，以及对单义与多义神经元分工的机制解释，可用于设计后续稀疏自编码器或特征工程相关实验。

**证据与限制：**所有结论仅基于 N=512、d=64 的合成特征玩具模型与三个特定任务，未在真实语言模型或真实数据上验证；负偏置方法对权重衰减率选择敏感，绝对值任务还需更高学习率或更低衰减率；SoLU 激活下实验未获清晰结果；高度多义模型的内部算法仍未被理解；机制解释仅覆盖特征解码器任务的单义极限模型。

[原文](https://arxiv.org/pdf/2211.09169)
