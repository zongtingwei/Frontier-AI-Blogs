# Image GPT（iGPT）：用 GPT-2 序列 transformer 做无监督图像特征学习

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-06-17

博客介绍 OpenAI 当时将 GPT-2 架构直接应用于像素序列训练出 iGPT 系列（iGPT-S/M/L 分别为 76M、455M、1.4B 参数，iGPT-XL 为 6.8B 参数），在 ImageNet 上以 32x32、48x48、64x64 低分辨率和 9-bit 调色板训练。结果显示线性探针在 CIFAR-10（96.3）、CIFAR-100（82.8）、STL-10（95.5）上超过 SimCLR 等方法，ImageNet 上 iGPT-XL 取 72.0%，但仍低于 SimCLR 的 76.5%。博客还发现生成质量与分类特征质量正相关，且最佳特征位于网络中层。

### 用途

可用于理解将语言序列 transformer 直接迁移到图像域的可行性证据，以及生成式建模与无监督特征质量之间的关联；结果表格便于与同期自监督方法（SimCLR、MoCo、AMDIM 等）对比。

### 证据与限制

方法计算代价极高：iGPT-L 约需 2500 V100 天，而性能相近的 MoCo 约 70 V100 天；仅使用低分辨率输入，参数量远大于对比方法。博客自述该项工作主要是概念验证，当时不适用于实际视觉应用；文中准确率为官方自报的评测结果，且博客提醒生成模型可能继承训练数据中的有害偏见（如性别刻板印象）。

[原文](https://openai.com/index/image-gpt)
