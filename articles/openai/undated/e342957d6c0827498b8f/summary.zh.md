---
article_id: e342957d6c0827498b8f
source_content_hash: d041e46e85c27b8608b2968ba991d72368e99d1cf704cf7080987562f2e5a730
generated_at: '2026-11-13T15:46:57+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: d041e46e85c27b8608b2
source_anchor: we pre-process raw images by resizing to a low resolution and reshaping
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:46:57+00:00'
  source_content_hash: d041e46e85c27b8608b2968ba991d72368e99d1cf704cf7080987562f2e5a730
---

# iGPT：从像素生成预训练中学习图像表征

报告研究将低分辨率图像展开为一维序列，以 Transformer 自回归预测像素或采用 BERT 式掩码预测，在不显式编码二维空间结构的情况下学习表征；为控制稠密注意力开销，输入缩至32、48或64像素边长，并用512色聚类调色板将每个像素压缩为一个词元。模型在无标签 ImageNet 上预训练，以线性探测、全模型微调和少标签分类评估：iGPT-L 在 CIFAR-10 上分别达到96.3%的线性探测准确率和99.0%的微调准确率，最佳固定表征通常位于网络中部，生成损失下降也伴随表征改善。额外使用一亿张筛选网络图像的 iGPT-XL，通过拼接五层共15360维特征在 ImageNet 达到72.0%的线性探测准确率；但参数与计算需求更高，CIFAR-10 仅40个标签时线性分类准确率为73.2%，直接微调却仅为42.1%，说明大模型在极少标签条件下仍会严重过拟合。

**阅读价值：**为研究像素预测能否产生可迁移表征提供完整评估路径；中间层探测、生成目标与分类目标联合微调，以及少标签条件下固定特征和全量微调的对照，可作为实验设计参考。

**证据与限制：**结果主要基于低分辨率输入，稠密注意力的平方级开销限制高分辨率扩展。ImageNet 的72.0%结果使用额外数据和多层拼接，不能与单层、同数据量方法直接等同；极少标签表现仍落后于报告中的最佳专门半监督方法，原文模型参数量表述也存在不一致。

[原文](https://cdn.openai.com/papers/Generative_Pretraining_from_Pixels_V2.pdf)
