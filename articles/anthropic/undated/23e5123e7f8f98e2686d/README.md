# 上下文学习与归纳头

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章研究归纳头是否构成 Transformer 上下文学习的主要机制：这类注意力头通过匹配此前出现的模式、复制其后续内容来改善预测。研究分析34个模型，结合训练早期的能力突变、架构干预、小模型消融和抽象模式匹配实例，提出六条互补证据。小型纯注意力模型的因果与机制证据较强，大模型中“解释大部分上下文学习”的判断仍属初步假说。

### 用途

为研究上下文学习提供逐位置损失、注意力头行为检测和消融分析方法，也为连接内部电路与训练动态提供具体研究案例。

### 证据与限制

主要指标衡量上下文前后位置的预测损失差，不能直接等同于全部少样本任务能力；完整规模模型未做消融，相关性可能受其他同期形成的机制混淆，安全意义仍属研究启示。

[原文](https://transformer-circuits.pub/2022/in-context-learning-and-induction-heads/index.html)
