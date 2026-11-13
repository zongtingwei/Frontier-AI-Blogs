# 电路研究进展：2024年2月

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

这份研究札记讨论稀疏自编码器中的超低密度特征，提出其编码方向趋同与弱激活神经元、编码前偏置及 L1 惩罚有关，并记录优化器、归一化和学习率调整实验。作者还报告 ghost grads 的实现错误意外改善训练损失，以及 tanh 惩罚虽改善稀疏度与损失恢复的权衡，却产生更多高频、难解释特征，因此暂时搁置该方向。

### 用途

为稀疏自编码器训练提供故障分析与消融实验线索，特别提醒研究者同时检查重建指标、特征存活和可解释性，而非只优化损失。

### 证据与限制

作者明确将其定位为初步实验；正文注明 Beta1、剪枝和 ghost grads 的观点已在后续更新中改变。单层模型收益不能直接外推到大模型。

[原文](https://transformer-circuits.pub/2024/feb-update/index.html)
