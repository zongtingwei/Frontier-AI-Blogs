---
article_id: b44c829b27028fd75a53
source_content_hash: 599e07caea7be86705aefc204fe44c8540f1508c39686885643ad5c37b3471b5
generated_at: '2026-11-13T06:14:36+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 90122f69468f53
source_anchor: On average, Claude was able to speed up such tasks roughly 4x
validation: schema, Chinese text, exact source anchor, source version
---

# Claude 如何提升生物分子建模效率

官方报告，一个内部通用研究模型在人工监督下优化了三十多个生物模型，通过 FlashPairformer 内核及模型专属改动，在轻微精度折损下平均提速约四倍，输出完全一致时接近两倍。低内存模式支持部分超过一万 token 的复合物准确建模，并在单节点上完成超过七万 token 系统的推理。在十六个靶点的结合蛋白设计中，简化流程以约百分之一的 GPU 工时达到与此前相近的 ipSAE 计算评分。

**阅读价值：**为结构预测、蛋白设计和基因组模型的推理优化提供开源实现参考，也展示了如何结合内核优化、缓存与内存管理降低科研计算成本。

**证据与限制：**超过三万至七万 token 的极大系统虽完成推理，结构预测并不正确；结合蛋白结果是计算评分，不能等同于湿实验结合效果或临床疗效。竞赛中的五千余个设计验证属于后续计划。

[原文](https://www.anthropic.com/research/claude-uplifts-biomolecular-modeling)
