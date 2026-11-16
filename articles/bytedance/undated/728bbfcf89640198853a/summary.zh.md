---
article_id: 728bbfcf89640198853a
source_content_hash: ebc5f4c27a45ce7adf1bd647986c875b17bf617e284aee5c9d2afcf4f4509c2e
generated_at: '2026-11-16T15:48:34+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ebc5f4c27a45ce7adf1b
source_anchor: 'embedding-free image generation using

  bit tokens achieves a new state-of-the-art FID of 1.52 on the ImageNet 256 × 256
  bench-

  mark'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:34+00:00'
  source_content_hash: ebc5f4c27a45ce7adf1bd647986c875b17bf617e284aee5c9d2afcf4f4509c2e
  reading_scope: full_text
---

# MaskBit：基于 bit token 的无嵌入图像生成技术报告

报告系统研究 VQGAN 分词器的设计与训练，逐步改进 Taming-VQGAN（包括移除注意力块、对称架构、增大通道容量、将感知损失从 LPIPS VGG 改为 ResNet50 logits、改进判别器、EMA、延长训练等），得到开源的 VQGAN+，将 ImageNet 256×256 重建 rFID 从 7.94 降至 1.66。在此基础上采用 Lookup-Free Quantization（LFQ）将潜在嵌入按符号二值化为 K 位 bit token，实验显示 bit token 具有结构化语义（翻转单比特仍重建出语义相似图像）。报告据此提出无嵌入生成模型 MaskBit：Stage-II transformer 直接以 bit token 生成图像，掩码位用零表示，并将 token 拆为比特组进行部分掩码（两组效果最佳）。MaskBit 以 305M 参数生成器在 ImageNet 256×256 类条件生成上达到 gFID 1.52（256 步采样），64 步时 gFID 为 1.62–1.65，超越 MAGVIT-v2、MDTv2、MAR-H 等同期方法。消融表明嵌入-free 的 Stage-I 和 Stage-II 均带来增益，14 位比特数最优，采样步数增加可持续提升性能。

**阅读价值：**提供了完全可复现的高性能 VQGAN+ 训练配方和消融路线图，可直接用于搭建图像生成分词器；MaskBit 展示了无嵌入 bit token 生成的可行性，适合研究掩码 transformer 生成与分词器设计的人员参考；代码已在 GitHub 开源。

**证据与限制：**结果限于 ImageNet 256×256 类条件生成，继承了数据集偏置（单一前景物体），未与在大规模数据集（如 LAION）训练的文本到图像方法定性比较；因计算成本未探索将 VQGAN+ 与扩散模型结合；FID 仅衡量分布相似度，作为评测指标本身受批评；消融实验使用了较短训练日程，采样结果存在约 ±0.02 FID 的随机波动。

[原文](https://arxiv.org/pdf/2409.16211)
