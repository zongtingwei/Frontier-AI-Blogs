---
article_id: 7db0b9244bb1fd42ae98
source_content_hash: 385c74b3e7d89f11c152495377249a970b4a22e49ab629d06cfbd7433006a888
generated_at: '2026-11-13T15:09:39+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 385c74b3e7d89f11c152
source_anchor: Given a batch of N (image, text) pairs, CLIP is trained to
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:09:39+00:00'
  source_content_hash: 385c74b3e7d89f11c152495377249a970b4a22e49ab629d06cfbd7433006a888
---

# CLIP 技术报告：基于自然语言监督学习可迁移的视觉模型

报告提出 CLIP（Contrastive Language-Image Pre-training），通过对比目标联合训练图像编码器（ResNet 系列和 ViT 系列）与 Transformer 文本编码器，使每个批内 N 对图文数据中正确配对的余弦相似度最大化、错误配对最小化。训练数据为从互联网收集的 4 亿图文对（WIT 数据集），从零开始训练 5 个 ResNet 和 3 个 ViT 共 32 个 epoch，batch size 为 32768；最大的 RN50x64 在 592 块 V100 GPU 上训练 18 天，ViT-L/14 在 256 块 V100 上训练 12 天。评测覆盖 30 多个数据集：零样本 CLIP 在 ImageNet 上达到 76.2% top-1，与原始 ResNet-50 的全监督结果相当而未使用其 1.28 百万训练样本；线性探针下最佳模型 ViT-L/14@336px 在 27 个数据集的 21 个上达到当时最优；在 7 个自然分布偏移数据集上零样本 CLIP 大幅缩小 ImageNet 模型的鲁棒性差距。报告同时给出局限性：零样本在细粒度分类、计数、卫星图像分类等任务上仍弱，MNIST 上低于原始像素逻辑回归基线，估计需约 1000 倍计算量才能零样本达到整体 SOTA。

**阅读价值：**作为图文对比预训练的原始技术文档，可用于了解 CLIP 的训练方法、超参数、零样本分类与提示工程的机制细节、跨数据集评测结论以及数据重叠、偏见与监控场景的社会影响分析；附录中的数据集清单和线性探针结果可作为复现与对比实验的参考基准。

**证据与限制：**所有结果为报告发布时点的模型评测，零样本性能在部分任务接近随机，且开发过程中反复使用完整验证集调优，与严格零样本设定不完全一致；预训练数据含未过滤网络图文，模型学习到社会偏见；公平性和监控相关探测为初步分析，结果受类别设计和阈值选择影响；报告中的监督学习和零样本对比均为模型评测，不涉及临床或实际部署效果。

[原文](https://arxiv.org/pdf/2103.00020)
