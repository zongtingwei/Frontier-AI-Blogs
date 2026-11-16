# AlphaFold2 在 CASP14 上破解蛋白质折叠难题

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-11-30

博客宣布 AlphaFold 最新版本被 CASP14 评审方认定为蛋白质折叠问题这一 50 年生物学重大挑战的解决方案。在 CASP14 盲测中，AlphaFold 在全部目标上取得 92.4 GDT 的中位数成绩，平均误差约 1.6 埃，最难的非模板（free-modelling）类别中位数也达 87.0 GDT。系统采用基于注意力的神经网络，利用多序列比对和残基对表示迭代推理蛋白质的空间图，训练数据来自约 17 万个 PDB 已知结构，计算量约为 16 块 TPUv3 运行数周。

### 用途

解释 AlphaFold2 的方法框架、CASP14 成绩与置信度机制，可帮助了解计算结构预测如何补充实验测定，尤其对难结晶的膜蛋白等类别。

### 证据与限制

准确性基于 CASP14 盲测评测，并非对所有蛋白都完美；博客当时尚未发表同行评审论文，对蛋白复合物、与 DNA/RNA 相互作用等问题仍未解决；SARS-CoV-2 预测（ORF3a、ORF8）当时刚获实验确认。

[原文](https://deepmind.google/blog/alphafold-a-solution-to-a-50-year-old-grand-challenge-in-biology)
