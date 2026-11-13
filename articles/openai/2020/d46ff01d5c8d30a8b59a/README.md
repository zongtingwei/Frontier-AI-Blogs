# Image GPT：用像素序列学习图像表示

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-06-17

文章将GPT‑2架构直接用于像素序列预测，展示无需图像标签的生成训练也能学到用于分类的视觉特征。研究发现，生成表现与特征质量相关，且中间层特征往往比最后一层更适合分类；官方报告部分小型数据集表现领先，ImageNet线性探针准确率最高达到72%。该工作主要验证通用序列模型跨领域学习的可行性。

### 用途

为研究生成式预训练、特征层选择，以及领域结构先验与计算规模之间的取舍提供实验参考。

### 证据与限制

训练仅使用低分辨率图像，计算开销很大；iGPT‑L约需2500个V100 GPU日，对照MoCo约70个，且ImageNet结果仍低于SimCLR，不宜据此宣称实用优势。

[原文](https://openai.com/index/image-gpt)
