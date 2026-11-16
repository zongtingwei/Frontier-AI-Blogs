# Imagen 与 Parti 如何从文字生成逼真图像

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-06-22

博客对比了当时 Google Research 的两条文本生成图像路线：Imagen 用扩散模型将随机点逐步转换为图像并提高分辨率；Parti 将图像表示为编码序列，再把文本提示转换为这些编码来生成图像。两者都利用 Transformer 表示文本，但在物体计数、空间关系和复杂提示细节上存在不足；团队当时采用可辨识水印，并开展偏见研究与缓解方法探索。

### 用途

帮助读者理解扩散生成与图像编码序列生成的区别，并为设计包含计数、空间布局和复杂描述的生成质量检查提供参考。

### 证据与限制

文章属于机制概述，未给出定量性能对比；水印和偏见实验不等于风险已消除，文本交互生成与编辑等内容是当时的后续研究方向。

[原文](https://blog.google/innovation-and-ai/technology/research/how-ai-creates-photorealistic-images-from-text)
