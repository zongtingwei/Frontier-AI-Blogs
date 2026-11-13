---
article_id: 91278540ba0226570b0c
source_content_hash: 394eb05045f6f6be1f17199d4ea710ea3ffb896b38cacc72d0f6be1cfa4b9f23
generated_at: '2026-11-13T08:05:20+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ea2ec57ee9999b
source_anchor: DPI is a method for initializing our weight matrices with a noisy version
  of true data points.
validation: schema, Chinese text, exact source anchor, source version
---

# 电路研究动态：2025年10月可解释性实验

文章汇报两组初步研究：在 Haiku 3.5 至 Sonnet 4.5 的稀疏自编码器中，研究者发现跨自然语言、ASCII 和 SVG 激活的概念特征，部分特征干预还能改变文本图画的表情或部件。另一组实验提出数据点初始化 DPI，用真实激活与随机向量混合初始化字典。最大 SAE 实验中，L0 约下降17%、重建均方误差改善约4%，弱因果 crosscoder 的收益较小。

**阅读价值：**为研究文本视觉表征、特征干预和稀疏字典训练提供实验思路；DPI 仅改变初始化，可作为复现实验中值得比较的训练设置。

**证据与限制：**作者明确将结果定位为实验室交流式的初步发现。视觉实验主要涉及具体实体，特征激活机制及抽象语义尚未厘清；L0 与重建误差改善不等于特征解释正确性已得到验证。

[原文](https://transformer-circuits.pub/2025/october-update/index.html)
