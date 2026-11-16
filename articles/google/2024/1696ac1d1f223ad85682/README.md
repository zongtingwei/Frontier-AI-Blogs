# FermiNet：用深度学习从第一性原理求解量子化学

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-08-22

博客介绍 DeepMind 2020 年发表的 FermiNet（费米子神经网络），一种对电子交换反对称的神经网络架构，用于表示多电子体系的量子波函数。结合变分蒙特卡洛（VMC）方法，FermiNet 在第一行元素原子及至 30 电子的双环丁烷等分子上，捕获了 97%–99.8% 的关联能，并在 N2 和 H10 键拉伸基准上优于耦合簇等传统方法。2024 年 8 月发表于 Science 的后续工作提出计算激发态的新方法，在碳二聚体上平均绝对误差达 4 meV。

### 用途

帮助计算物理与化学研究者理解如何用神经网络表示反对称波函数并进行 VMC 训练；代码已开源，可用于原子分子能量计算等问题的复现和扩展。

### 证据与限制

结果为研究报告数据，能量精度以捕获关联能比例和对基准的相对比较衡量；激发态方法经基准验证但博客未报告实际化学应用；博客未声称可即时用于新材料设计的生产流程。

[原文](https://deepmind.google/blog/ferminet-quantum-physics-and-chemistry-from-first-principles)
