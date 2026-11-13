# 电路研究更新：2024年6月

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章报告对 Gated SAE 与 TopK SAE 的复现实验：两者相比标准稀疏自编码器改善了活跃特征数量与重建误差的权衡，有限人工盲评未发现明显可解释性差异，但高 K 设置出现较多难以解释的高密度特征。文章还评述属性干预、任务级字典评估及多维特征研究，强调重建指标不能替代对模型机制理解能力的检验。

### 用途

为选择 SAE 训练方法、检查高密度特征及设计评估提供参考，尤其提示应结合人工解释、自动评分与任务干预，而非仅优化重建误差。

### 证据与限制

属于初步研究更新；人工盲评仅涉及100个特征，自动评分可能受低激活分布影响。低误差并不证明学到更好的特征基底，部分结论依赖稀疏度设置。

[原文](https://transformer-circuits.pub/2024/june-update/index.html)
