---
article_id: 37b1c9a41d5c3da582c2
source_content_hash: 4b9a4fb23b6c7d3aad849127865a1b13ecae2d155632c77f1b1e52421b226f4e
generated_at: '2026-11-13T15:47:55+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 4b9a4fb23b6c7d3aad84
source_anchor: that the best features often lie in the middle of the network.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:47:55+00:00'
  source_content_hash: 4b9a4fb23b6c7d3aad849127865a1b13ecae2d155632c77f1b1e52421b226f4e
---

# 像素生成式预训练：iGPT的图像表征学习与评测

报告研究像素预测能否学到可迁移的图像表征：将图像缩小并展开为一维序列，在不使用ImageNet标签的条件下，以自回归预测或掩码预测训练Transformer，再通过固定特征的线性分类器、全模型微调和少标签分类评估；为降低注意力开销，低分辨率输入采用颜色聚类，更高分辨率输入采用VQ-VAE压缩，最大模型iGPT-L约有14亿参数。报告给出的CIFAR-10线性评估准确率为96.3%，全模型微调为99.0%，CIFAR-100对应为82.8%和88.5%；ImageNet采用VQ-VAE并拼接11层特征后，线性评估达到69.0%，每类仅4个标签的CIFAR-10线性分类达到73.2%，但仍落后于当时的FixMatch。实验发现最优分类特征通常位于网络中部，生成损失下降及模型扩大会伴随表征改善，掩码预测的线性评估弱于自回归预测、微调后差距缩小；这些结果受分辨率、特征维度和计算预算限制，且极少标签下全模型微调容易过拟合。

**阅读价值：**为研究生成目标与视觉表征的关系提供实验参考，尤其适合比较线性评估和全模型微调、检查不同网络层的特征质量，并评估少标签场景下固定特征分类的作用。报告也展示了比较模型时同时控制输入分辨率、特征维度和参数规模的必要性。

**证据与限制：**结论来自报告中的图像分类基准，不能直接推广到其他视觉任务。iGPT-L参数量约为ImageNet上性能相近模型的2至3倍，计算需求也更高；密集注意力随序列长度呈平方增长。69.0%的ImageNet结果依赖VQ-VAE和多层特征拼接，不能归为纯像素单层特征的表现，且VQ-VAE引入了局部空间结构；CIFAR-100微调结果也未超过表中AutoAugment和EfficientNet。

[原文](https://cdn.openai.com/papers/Generative_Pretraining_from_Pixels_V1_ICML.pdf)
