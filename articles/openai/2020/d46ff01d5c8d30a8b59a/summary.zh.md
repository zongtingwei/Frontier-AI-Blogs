---
article_id: d46ff01d5c8d30a8b59a
source_content_hash: ce72ae5a5b6b7f8650ff36ed1dcfa4d312650240bba538797e9649a9fdffd0ae
generated_at: '2026-12-11T03:02:06+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ce72ae5a5b6b7f8650ff
source_anchor: the same exact model trained on pixel sequences can generate coherent
  image
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:02:06+00:00'
  source_content_hash: ce72ae5a5b6b7f8650ff36ed1dcfa4d312650240bba538797e9649a9fdffd0ae
  reading_scope: full_text
---

# Image GPT（iGPT）：用 GPT‑2 架构直接建模像素序列实现无监督图像特征学习

OpenAI 官方博客介绍 iGPT，将 GPT‑2 的序列 transformer 直接应用于展开为像素序列的图像，无需卷积或二维位置编码等图像专用设计。该模型可生成连贯的图像补全和样本，其特征在多个分类基准上表现强劲：iGPT‑L 的线性探测在 CIFAR‑10、CIFAR‑100、STL‑10 上分别为 96.3、82.8、95.5，超过 SimCLR 等无监督方法；ImageNet 上 iGPT‑XL 取 15360 个特征达 72.0% top‑1，但仍落后 SimCLR 的 76.5%。博客还建立生成质量与分类精度的正相关，并讨论半监督低数据 CIFAR‑10 上的表现及偏见风险。

**阅读价值：**可用于了解无监督/自监督表征学习中序列 transformer 的通用性路线，以及生成质量与特征质量关联的证据；对在新领域缺乏先验知识时用算力替代人工领域设计有参考价值。

**证据与限制：**该方法计算成本高：iGPT‑L 训练约需 2500 V100‑days，而性能相近的 MoCo 约需 70 V100‑days；模型只能在 32x32、48x48、64x64 低分辨率下训练，基于卷积的方法在视觉领域准确率更高，博客明确指出这些表征当时尚不适用于实际视觉应用。生成模型还可能继承训练数据偏见。结果为博客发布时的实验报告，分类数据上的精度不等于实际应用效果。

[原文](https://openai.com/index/image-gpt)
