---
article_id: 1faeb6d01263ea1fbb87
source_content_hash: 423bec62b484a2666e6d53251bd9ad872b4bec3dd8f2d79332184fa4e3c035b3
generated_at: '2026-11-13T07:54:22+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 967947ca397350
source_anchor: decouples the length of those weight vectors from their direction.
validation: schema, Chinese text, exact source anchor, source version
---

# 权重归一化：加速深度神经网络训练的简单重参数化

文章提出权重归一化，将神经网络权重向量的长度与方向分离，以改善优化问题的条件并加快随机梯度下降收敛。该方法受批归一化启发，但不引入小批量样本之间的依赖；官方报告其计算开销较低、保留了批归一化的较多加速收益，并在监督图像识别、生成建模和深度强化学习中展示了用途。

**阅读价值：**为循环网络及对噪声敏感的训练任务提供一种重参数化思路，可作为比较归一化方法与优化效率的研究参考。

**证据与限制：**摘要未给出加速倍数、具体配置或各任务精度变化；其适用性与优势不能直接外推到所有网络和训练条件。

[原文](https://openai.com/index/weight-normalization)
