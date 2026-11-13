---
article_id: 303c7f3dc85f3c3be420
source_content_hash: fddca16dea84555f093e6d367bfcd465f3633fa5b271ed9b0b142cd0f6a59c4e
generated_at: '2026-11-13T08:14:42+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: aafc8996cf1c0f
source_anchor: The main change in the J++ lens is to cluster the activations at each
  layer
validation: schema, Chinese text, exact source anchor, source version
---

# 电路研究进展：2026年10月

这篇研究简报介绍 J++ lens：针对 J-lens 平均雅可比矩阵时容易混入噪声的问题，先对各层激活聚类、分别拟合雅可比矩阵，再用学习到的权重组合。方法还结合 R-lens 的逐层相关性传播和伪读出词元过滤，保持每层单一线性映射；团队报告其在所测任务中更可靠地揭示推理中间潜变量，并发布代码、透镜和交互演示。

**阅读价值：**适合研究模型中间表征的读者了解如何过滤噪声梯度，并参考其作为 J-lens 替代组件的实现思路。

**证据与限制：**作者明确将内容定位为初步研究交流；本页没有列出评测规模、具体分数或适用模型范围，不能据此认定读出结果完整解释了模型推理。

[原文](https://transformer-circuits.pub/2026/october-update/index.html)
