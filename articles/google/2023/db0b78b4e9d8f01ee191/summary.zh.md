---
article_id: db0b78b4e9d8f01ee191
source_content_hash: f657bcb755924e0cffdfec0c91a5831309222fad7821c38d58d608366e34770f
generated_at: '2026-11-16T15:43:56+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f657bcb755924e0cffdf
source_anchor: SigLIP-based PaLI shows superior performance across various multimodal
  benchmarks, especially on localization and visually-situated text
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:56+00:00'
  source_content_hash: f657bcb755924e0cffdfec0c91a5831309222fad7821c38d58d608366e34770f
  reading_scope: full_text
---

# PaLI-3 视觉语言模型技术报告：更小、更快、更强

该报告介绍 PaLI-3，一个总参数量约 5B 的视觉语言模型，由 2B 参数的 SigLIP 对比预训练 ViT-G/14 视觉编码器和 3B UL2 编码-解码语言模型组成。训练分为四个阶段：SigLIP 单模态对比预训练（224×224 分辨率，WebLI 数据经模型过滤保留约 40% 图文对）、冻结视觉编码器的多模态训练（含多语言字幕、OCR、跨语言 VQA 等，并加入 100 多种语言的 PDF 文档类数据）、通过分辨率课程提升至 812×812 和 1064×1064，以及针对具体任务的微调。报告在 PaLI 框架内对比了分类预训练（JFT）与对比预训练（SigLIP）的视觉编码器：SigLIP 在少样本线性探测分类上稍差，但接入 PaLI 后在视觉文本理解和定位类任务上大幅领先，如 TextVQA、RefCOCO 提升约 13 至 21 个点。结果方面：在无外部 OCR 输入时，PaLI-3 在 8 个视觉文本理解基准平均超过此前 SOTA 4.4 点（如 TextVQA 79.51、DocVQA 87.6），在有 OCR 输入时仅落后 0.7 点；RefCOCO 引指分割 mIoU 达 77.33（RefCOCO+ 73.53、G-Ref 72.72），小幅超过 PolyFormer；视频 QA 在 MSR-VTT-QA 和 ActivityNet-QA 上取得当时新 SOTA（预训练未用任何视频数据）；2B SigLIP ViT-G 在 Crossmodal-3600 多语言跨模态检索（36 种语言）上达到当时 SOTA，文本到图像平均 recall@1 为 44.0%，明显优于分类预训练的 ViT-e（28.5%）。公平性评估显示在 FairFace 和 MIAP 上毒性、辱骂等比例较低，人物检测错误率在所有亚组中均很低； demographic parity 分析显示多数职业的性别对数困惑度差异落在 95% 置信区间内，但“bodybuilder”“plumber”倾向与男性关联。

**阅读价值：**可用于了解视觉编码器预训练目标（对比式 vs 分类式）对多模态模型下游能力的差异化影响，尤其是定位与视觉文本理解任务；其分阶段训练配方（对比预训练、数据配比、分辨率提升）和 VQ-VAE 掩码 token 生成分割的方法可作为构建中小规模 VLM 的参考；报告还提供了较为系统的公平性与偏差评估协议（MIAP、FairFace、CelebA、Perspective API），可复用于模型审计。

**证据与限制：**结果基于论文发表时的基准与官方评测服务器，是研究预印本（arXiv:2310.09199v2），非产品可用性说明；AI2D 和 ChartQA 上因推理能力不足仍略逊于更大的 PaLI-X（55B），视频字幕平均落后 SOTA 约 3 个 CIDEr 点；视频评测因数据重新采集，部分数据集有效规模比公开划分少 10% 以上；少样本线性探测显示 SigLIP 表征的线性可分性较差；报告未预训练视频数据，视频能力属于泛化表现；公平性评估样本量小于 20 的切片被排除，且 FairFace/MIAP 仅覆盖部分人群属性。

[原文](https://arxiv.org/pdf/2310.09199)
