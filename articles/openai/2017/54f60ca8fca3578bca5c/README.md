# PixelCNN++：通过离散化逻辑斯蒂混合似然等改进 PixelCNN

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-01-19

文章摘要介绍 PixelCNN++ 的五项改动：以离散化逻辑斯蒂混合似然替代像素上的256分类 softmax，按完整像素而非 RGB 子像素建模，加入下采样、更多捷径连接及 dropout。作者表示，这些调整简化了结构，并通过不同机制改善训练和优化。官方报告，该实现在 CIFAR-10 上取得当时领先的对数似然结果，并提供了实现代码链接。

### 用途

为复现和改进自回归图像生成模型提供具体方向，包括输出分布设计、多尺度结构建模和优化路径调整。

### 证据与限制

摘要未给出对数似然数值、训练加速幅度或各项改动的独立贡献；CIFAR-10 似然结果不等同于全面的视觉质量评价。

[原文](https://openai.com/index/pixelcnn-plus-plus)
