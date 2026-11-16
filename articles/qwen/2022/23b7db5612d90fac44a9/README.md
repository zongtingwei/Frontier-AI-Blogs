# Chinese CLIP：中文对比式视觉-语言预训练模型

[阿里 Qwen 博客索引](../../../../indexes/zh/qwen/README.md) · [按年份浏览](../../../../indexes/zh/qwen/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-12-24

博客介绍了Chinese CLIP项目：为解决直接用英文CLIP加翻译在跨模态检索中性能下降的问题，团队提出两阶段预训练方法——先用预训练视觉编码器（如ViT、ResNet）加中文RoBERTa初始化双塔并冻结图像端对比调优语言端，再解锁图像端联合调优。训练使用了约2亿图文对（含LAION-5B中文部分、Wukong及翻译的Visual Genome/MSCOCO数据），发布ResNet-50到ViT-H/14共5个版本。在MUGE、Flickr30K-CN、COCO-CN三个跨模态检索数据集上Chinese CLIP均取得最佳结果，在MUGE上领先幅度最大。

### 用途

适合中文跨模态检索应用选型，也可参考其两阶段迁移CLIP到新语言的训练方法与消融结果；代码和模型权重已在GitHub开源。

### 证据与限制

评测限于三个检索数据集和ELEVATER零样本分类，博客自述其作为视觉基础模型的角色尚待验证；效果基于发布时的公开数据与实验。

[原文](https://qwenlm.github.io/blog/chinese-clip)
