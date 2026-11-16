---
article_id: 24f3a58610c18d6881a1
source_content_hash: 9c1f9de6e9d668a680b9e9f5d6deb73bf0fa43dfa6ad0083c3b59ae871e6fee6
generated_at: '2026-11-16T11:07:11+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 9c1f9de6e9d668a680b9
source_anchor: we examine what aspects of multimodal transformers – attention, losses,
  and pretraining data
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:10+00:00'
  source_content_hash: 9c1f9de6e9d668a680b9e9f5d6deb73bf0fa43dfa6ad0083c3b59ae871e6fee6
  reading_scope: full_text
---

# 数据、架构还是损失函数：多模态Transformer成功的关键因素分析

博客介绍一项对多模态Transformer预训练的系统分析，考察注意力机制、损失函数和预训练数据三方面的贡献。研究发现多模态注意力（语言与图像transformer相互关注）是关键，甚至比更大更深的模型更重要；同时掩码区域建模损失并非必需，且数据集的噪声水平和语言与评测任务的相似性比数据规模更能预测性能。

**阅读价值：**帮助研究者在设计多模态模型时判断应投入资源于架构（多模态注意力）还是数据清洗，并意识到现有图像损失可能未充分利用图像模态的信号。

**证据与限制：**结论基于博客发表时的模型（如UNITER、CLIP）和数据集分析，属于相关性观察而非因果证明；数据集噪声与性能的关系需针对具体任务验证。

[原文](https://deepmind.google/blog/data-architecture-or-losses-what-contributes-most-to-multimodal-transformer-success)
