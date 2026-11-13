---
article_id: 2a89049babb7ba4cc73c
source_content_hash: 7e7e7b619285621d2dc8d86ee0e8bf4882f781888bd83c34ace894241778ed87
generated_at: '2026-11-13T15:09:02+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7e7e7b619285621d2dc8
source_anchor: the sample from our model receives the majority vote for
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:09:02+00:00'
  source_content_hash: 7e7e7b619285621d2dc8d86ee0e8bf4882f781888bd83c34ace894241778ed87
---

# DALL-E 技术报告：基于自回归 Transformer 的零样本文本到图像生成

报告介绍 DALL-E 的两阶段方法：先用离散变分自编码器（dVAE）将 256×256 RGB 图像压缩为 32×32 的图像 token 网格（每个 token 取 8192 个码本值之一），再将最多 256 个 BPE 文本 token 与 1024 个图像 token 拼接为单一序列，由 120 亿参数的稀疏 decoder-only Transformer 自回归建模联合分布。训练数据为从互联网收集的 2.5 亿图文对（含 Conceptual Captions 和过滤后的 YFCC100M 子集），不含 MS-COCO 标注。零样本评测中，MS-COCO 上 FID 与最优先前方法差距约 2 分以内；人工评测（每题 5 人投票）中，其样本在 90.0% 的情况下被判定更真实、93.3% 的情况下更贴合文本（对比 DF-GAN），样本经预训练对比模型从 512 个候选中重排序。报告还详述 16 位混合精度训练的 per-resblock 梯度缩放、PowerSGD 梯度压缩（压缩率约 85%）与参数分片等工程细节，并观察到概念组合、文本渲染和初步的零样本图像到图像翻译等涌现能力。

**阅读价值：**了解大规模自回归文生图模型的完整训练流程、架构设计（三类稀疏注意力掩码、logit-Laplace 重建分布）以及超大规模 16 位训练防下溢的实用准则，对复现或设计多模态生成模型和分布式训练方案有具体参考价值。

**证据与限制：**结果基于报告发布时的模型与 2021 年前后的评测设置；零样本优势主要体现在 MS-COCO 这类通用分布，在 CUB 等专门数据集上 FID 落后先前最优方法近 40 分；定性能力（概念组合、图像翻译）以示例呈现，报告称其表现为不稳定、有限可靠；训练数据与 MS-COCO 验证集存在部分图像重叠，报告的去重分析称对结果无显著影响。

[原文](https://arxiv.org/pdf/2102.12092)
