# 注意力机制可解释性研究进展

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章汇总注意力可解释性的探索：多词元转码器联合学习移动什么信息及如何移动，实验支持注意力特征跨头叠加、跨层表征，以及 QK 与 OV 条件耦合。将特征限制为单头会恶化稀疏度与重建误差权衡，特征聚类也未显示离散的 OV 维度族群；团队进一步尝试 QK 对角化解释注意力模式如何形成，但低秩方案仍难以兼顾重建质量与稀疏度。

### 用途

为注意力电路分析提供方法比较和研究路线参考，明确 MTC、注意力值 SAE 与输出 SAE 各自能揭示的信息，以及现有工具尚不能回答的问题。

### 证据与限制

属于初步实验更新，多个结果来自18层模型。MTC 继承原模型注意力模式，不能解释其形成原因；QK 对角化的困难可能来自架构限制或训练问题，尚无定论。

[原文](https://transformer-circuits.pub/2025/attention-update/index.html)
