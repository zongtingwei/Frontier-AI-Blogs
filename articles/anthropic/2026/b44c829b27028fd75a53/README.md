# Claude 加速生物分子建模：优化30余个深度学习模型

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-17

博客介绍 Anthropic 让一个通用研究模型优化了30多个用于蛋白质结构预测、蛋白质设计、蛋白质语言模型和基因组学的开源深度学习模型：平均提速约4倍而精度损失极小，约2倍时输出完全一致；自研 FlashPairformer 内核在 triangle attention 上较 NVIDIA cuEquivariance 平均快2.7-2.9倍。新增低内存“Big”模式可在单节点 GPU 上对超过70,000 token 的体系做推理，并成功折叠人线粒体复合物 I、TRiC、蛋白酶体和细菌核糖体等大型分子机器。结合这些优化，三个 Claude 模型用单个 H200 和约150美元（GPU+token）成本即可在16个靶点上取得与此前 Mythos 5.1 活动（约100倍 GPU 时）相当的 in silico ipSAE 结合分数，优化代码已开源。

### 用途

读者可获取开源的30余个生物模型加速实现和 FlashPairformer 内核，用于降低蛋白质结构预测与设计的计算成本；了解与 Adaptyv Bio 合办的蛋白质设计竞赛（含湿实验验证、Claude 和 Modal 算力奖励）的参与信息。

### 证据与限制

所有加速效果和设计质量均为 Anthropic 自报的 in silico（计算）结果；ipSAE 分数虽据报道与湿实验结合有相关性，但本博客未报告湿实验验证结合剂的功能，结构预测任务结论不代表药物发现中的临床效果；超大体系（超过31,000 token）预测结果并不正确。

[原文](https://www.anthropic.com/research/claude-uplifts-biomolecular-modeling)
