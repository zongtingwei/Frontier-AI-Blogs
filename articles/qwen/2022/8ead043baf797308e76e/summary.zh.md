---
article_id: 8ead043baf797308e76e
source_content_hash: 8c867995d0447ed44a000208fd6dc6e8ca439df53d08fa391ab66c43992160f7
generated_at: '2026-11-16T13:02:51+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 8c867995d0447ed44a00
source_anchor: The multitask learning is the key innovation of OFA
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:02:51+00:00'
  source_content_hash: 8c867995d0447ed44a000208fd6dc6e8ca439df53d08fa391ab66c43992160f7
  reading_scope: full_text
---

# OFA：构建统一多模态模型

OFA将视觉语言、视觉和语言任务统一到一个基于Transformer的编码器—解码器框架中，把图像和边界框离散为序列，并用任务指令进行八任务多任务预训练。博客报告OFA在VQA、视觉蕴含、图像描述、视觉定位、文本任务和图像分类上具有竞争力，并展示了向未见任务和领域迁移的案例。

**阅读价值：**可用于研究统一多模态建模、指令驱动多任务学习、跨模态序列化和组合泛化；博客同时列出33M至930M的开源模型规模。

**证据与限制：**结果依赖公开数据集、具体任务和模型规模；文中所称SoTA或可比性能是博客当时的实验报告，不代表所有数据集或现实应用效果。

[原文](https://qwenlm.github.io/blog/ofa)
