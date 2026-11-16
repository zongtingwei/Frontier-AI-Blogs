---
article_id: 23b7db5612d90fac44a9
source_content_hash: 9589eee7b6f804c4e2c0a7d862a462a28d6f54d036ca32b62b2d6c9892c9074e
generated_at: '2026-11-16T12:47:22+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 9589eee7b6f804c4e2c0
source_anchor: we propose a two-stage pretraining method that shows better performance
  than training from scratch
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:22+00:00'
  source_content_hash: 9589eee7b6f804c4e2c0a7d862a462a28d6f54d036ca32b62b2d6c9892c9074e
  reading_scope: full_text
---

# Chinese CLIP：中文对比式视觉-语言预训练模型

博客介绍了Chinese CLIP项目：为解决直接用英文CLIP加翻译在跨模态检索中性能下降的问题，团队提出两阶段预训练方法——先用预训练视觉编码器（如ViT、ResNet）加中文RoBERTa初始化双塔并冻结图像端对比调优语言端，再解锁图像端联合调优。训练使用了约2亿图文对（含LAION-5B中文部分、Wukong及翻译的Visual Genome/MSCOCO数据），发布ResNet-50到ViT-H/14共5个版本。在MUGE、Flickr30K-CN、COCO-CN三个跨模态检索数据集上Chinese CLIP均取得最佳结果，在MUGE上领先幅度最大。

**阅读价值：**适合中文跨模态检索应用选型，也可参考其两阶段迁移CLIP到新语言的训练方法与消融结果；代码和模型权重已在GitHub开源。

**证据与限制：**评测限于三个检索数据集和ELEVATER零样本分类，博客自述其作为视觉基础模型的角色尚待验证；效果基于发布时的公开数据与实验。

[原文](https://qwenlm.github.io/blog/chinese-clip)
