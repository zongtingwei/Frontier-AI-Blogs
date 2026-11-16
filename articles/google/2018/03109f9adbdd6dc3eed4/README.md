# 用可视化理解神经网络的内部决策

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-03-12

博客回顾Google从2015年DeepDream到特征可视化的研究：网络早期层检测边缘和纹理，后续层逐步识别物体部件。随后在Distill发表的交互论文组合多种技术，观察“垂耳”等中间神经元如何影响拉布拉多犬、比格犬等最终分类，并开源可视化库Lucid。

### 用途

可用于理解特征可视化、神经元激活与分类输出之间的关系，并参考Lucid复现博客所述网络可视化。

### 证据与限制

文章以犬类图像等示例解释方法，没有提供量化评测，也不能据此认定所有网络决策都已得到完整解释。

[原文](https://blog.google/innovation-and-ai/products/understanding-inner-workings-neural-networks)
