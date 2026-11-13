---
article_id: d3cbea351a466319618c
source_content_hash: d4cbc8c1deb8a693fd752c376d0dcd01e7650e544c3a0405aeb1a78b0c4bda71
generated_at: '2026-11-13T08:34:46+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 3774c0acd52b1f
source_anchor: contrastive pre-training on unsupervised data at scale leads to high
  quality vector representations of text and code.
validation: schema, Chinese text, exact source anchor, source version
---

# 通过对比预训练获得文本与代码嵌入

研究报告，大规模无监督对比预训练可获得适用于分类和语义搜索的文本向量，并可利用文本—代码配对训练代码搜索模型。最佳无监督文本模型在七项线性探测分类任务上的平均准确率，相对既有最佳无监督与监督模型分别提升百分之四和百分之一点八；摘要还报告三个语义搜索基准及代码搜索上的相对提升。

**阅读价值：**为希望复用同一向量表示开展分类、相似度计算与检索的研究者提供方法参考，并展示跨任务评估思路。

**证据与限制：**结果是相对既有基线的基准评测提升，不是百分点增幅或任意应用的保证；摘要未提供完整训练配置和各任务绝对得分。

[原文](https://openai.com/index/text-and-code-embeddings-by-contrastive-pre-training)
