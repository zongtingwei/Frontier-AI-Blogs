# SCAN网络：通过重组已有概念创造新视觉概念

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-07-12

博客介绍DeepMind论文提出的Symbol-Concept Association Network（SCAN），一个能学习有根基的视觉概念层级的神经网络组件。SCAN先在DeepMind Lab模拟3D世界中从观察学习可解释的视觉基元（颜色、形状、位置等），再通过少量图像-语言标签对学习概念及其重组算子（如“and”“ignore”），之后可仅凭语言指令想象从未见过的新概念，如蓝色苹果。官方称每个概念仅需约五个图像-标签对即可学习。

### 用途

展示了以极少监督样本学习可组合视觉概念的具体方法，对研究组合性、少样本概念学习与视觉-语言关联的工作有参考价值。

### 证据与限制

训练与演示均在DeepMind Lab的受限模拟环境（帽子、行李箱、冰棒等少数物体）中进行，概念范围有限；结果为当时的研究演示，不意味着可推广至开放世界的真实视觉概念。

[原文](https://deepmind.google/blog/imagine-this-creating-new-visual-concepts-by-recombining-familiar-ones)
