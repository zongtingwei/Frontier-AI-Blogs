# 叠加表示、记忆与双下降

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-01-05

文章介绍在有限数据上训练简单玩具模型的初步研究，将神经网络的叠加表示与过拟合、记忆联系起来。作者观察到，随数据集规模变化，模型可分别处于以叠加方式存储数据点的过拟合状态，或存储特征的泛化状态，并在两者转换过程中出现双下降。文中对语言模型逐字记忆的讨论用于说明研究动机，并非已验证的大模型机制。

### 用途

为从表示机制角度研究记忆与泛化提供参考，尤其是区分模型存储具体样本还是可泛化特征。

### 证据与限制

结论来自极简玩具模型的初步探索，不能直接推广到实际大型语言模型；输入未提供实验参数或完整定量曲线。

[原文](https://www.anthropic.com/research/superposition-memorization-and-double-descent)
