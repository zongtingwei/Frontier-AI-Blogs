# Transformer 电路的数学框架

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章从零至两层、仅含注意力模块的简化模型出发，将 Transformer 改写为沿残差流传播的端到端路径之和，并区分决定注意力模式的 QK 电路与决定信息传递及输出影响的 OV 电路。研究将单层模型解释为二元组与跳跃三元组的组合，并展示两层模型如何通过注意力头组合形成归纳头，根据上下文中已有序列预测后续词元。随机重复序列实验与路径消融为这些机制解释提供了支持。

### 用途

为学习和开展机制可解释性研究提供具体分析方法：从权重提取词元关系、区分 Q/K/V 组合，并通过冻结注意力模式与路径消融检验机制假设。

### 证据与限制

主要证据来自不含 MLP 的小型模型，数学处理还简化了层归一化等因素；不能据此宣称完整解释大型语言模型。正特征值只是复制行为的辅助证据，并非充分证明。

[原文](https://transformer-circuits.pub/2021/framework/index.html)
