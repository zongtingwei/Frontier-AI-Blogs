# 用AI在量子尺度模拟物质：DM21改进密度泛函理论

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-12-09

博客介绍DeepMind发表于Science的DM21，一种以神经网络表示密度泛函（DFT核心映射）的方法。通过在训练数据中纳入分数电子行为等精确数学性质，DM21解决了传统泛函的离域化误差和自旋对称性破缺两个长期问题，并在大规模化学基准上达到当时最先进的精度，代码已开源。

### 用途

理解DM21如何以数据驱动方式构建密度泛函近似，可用于化学模拟研究中参考其思路与开源代码。

### 证据与限制

精度结论基于论文发表时的基准评测；DFT本身仍是近似方法，博客未给出电池、太阳能电池等复杂应用的实际验证结果。

[原文](https://deepmind.google/blog/simulating-matter-on-the-quantum-scale-with-ai)
