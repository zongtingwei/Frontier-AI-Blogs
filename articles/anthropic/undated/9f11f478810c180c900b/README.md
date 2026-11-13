# 机制忠实与失真的玩具模型

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章用绝对值计算的玩具模型说明：transcoder 即使准确拟合输出，也可能学到不同于原模型的计算机制。训练数据中的重复样本与稀疏性约束会促使其产生原模型并不存在的记忆特征，因而低重建误差不能保证机制忠实。初步实验显示，加入 Jacobian 匹配损失可明显缓解这种失真，但作者同时讨论了梯度掩蔽，以及特征叠加可能使完全匹配并不合适的问题。

### 用途

为评估稀疏解释模型提供研究参考：除输出重建误差外，还可检查局部导数结构，区分是否恢复真实机制与解释是否简洁，并检验重复数据引入的伪机制。

### 证据与限制

作者明确将其定位为低置信度的初步研究札记。证据来自简单玩具模型，未证明方法适用于真实大模型；记忆度量较粗糙，Jacobian 匹配仍可能被梯度操作绕过，也不是已确立的最优方案。

[原文](https://transformer-circuits.pub/2025/faithfulness-toy-model/index.html)
