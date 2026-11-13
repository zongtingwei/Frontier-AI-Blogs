# 高效训练语言模型补全中间文本

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-07-28

这篇研究摘要介绍 fill-in-the-middle（FIM）训练：把文档中间的一段文本移到末尾，使自回归语言模型学习利用上下文补全缺失内容。作者报告，在多种模型规模的困惑度和采样评测中，大比例采用此类数据变换未损害原有从左到右生成能力，并通过消融研究考察变换频率、结构与补全片段选择方法；当时还通过 API 提供模型并发布补全基准。

### 用途

为需要同时支持续写和中间补全的模型训练提供数据构造思路，以及选择训练配置的研究参考。

### 证据与限制

所给页面仅包含摘要，没有具体模型规模、消融数值或最佳参数；默认采用 FIM 是作者建议，其证据范围限于文中所述评测。

[原文](https://openai.com/index/efficient-training-of-language-models-to-fill-in-the-middle)
