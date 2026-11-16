# AlphaFold高精度蛋白质结构预测与蛋白质组数据库

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-07-22

博客介绍AlphaFold的两阶段网络：由序列和MSA学习残基对表示，再预测各残基的旋转、平移并生成原子坐标。CASP14盲测中多数目标精度较高，最佳预测的95%残基平均RMSD-Cα低于1Å；pLDDT与PAE分别评估局部和结构域相对位置置信度。当时官方开源JAX版本，并与EMBL-EBI通过AlphaFold DB共享全长链预测。

### 用途

可据pLDDT和PAE筛选并解释结构预测，尤其是结构域堆积；开源推理和按物种批量下载当时支持大规模序列数据库的结构研究。

### 证据与限制

坐标仍是预测而非实验结构。pLDDT低于50只能视作可能的无序提示；域间精度评估少于域内精度。复合物、非蛋白成分、动力学和点突变响应仍待研究，V100速度数据也不含MSA组装时间。

[原文](https://deepmind.google/blog/enabling-high-accuracy-protein-structure-prediction-at-the-proteome-scale)
