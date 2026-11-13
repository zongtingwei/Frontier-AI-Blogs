# Claude 如何提升生物分子建模效率

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-17

官方报告，一个内部通用研究模型在人工监督下优化了三十多个生物模型，通过 FlashPairformer 内核及模型专属改动，在轻微精度折损下平均提速约四倍，输出完全一致时接近两倍。低内存模式支持部分超过一万 token 的复合物准确建模，并在单节点上完成超过七万 token 系统的推理。在十六个靶点的结合蛋白设计中，简化流程以约百分之一的 GPU 工时达到与此前相近的 ipSAE 计算评分。

### 用途

为结构预测、蛋白设计和基因组模型的推理优化提供开源实现参考，也展示了如何结合内核优化、缓存与内存管理降低科研计算成本。

### 证据与限制

超过三万至七万 token 的极大系统虽完成推理，结构预测并不正确；结合蛋白结果是计算评分，不能等同于湿实验结合效果或临床疗效。竞赛中的五千余个设计验证属于后续计划。

[原文](https://www.anthropic.com/research/claude-uplifts-biomolecular-modeling)
