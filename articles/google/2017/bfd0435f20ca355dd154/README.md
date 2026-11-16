# 用机器学习搜索 Kepler 数据，发现两颗系外行星

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-12-14

博客介绍研究者用逾1.5万个已标注 Kepler 信号训练 TensorFlow 模型，区分行星与星斑、双星等产生的信号，在未见过的测试信号上取得96%的分类正确率。团队随后搜索670颗已知拥有至少两颗系外行星的恒星，报告发现 Kepler 80g 和 Kepler 90i；后者使 Kepler 90 成为当时首个已知的太阳系外八行星系统。

### 用途

展示从标注信号分类到限定恒星样本搜索的工作流程，可为大规模天文观测数据中的候选信号筛选提供方法参考。

### 证据与限制

96%是测试信号分类正确率，不是新行星发现率；实际搜索限于670颗已知多行星宿主恒星，文中未详述测试集构成及新行星验证流程。

[原文](https://blog.google/innovation-and-ai/products/hunting-planets-machine-learning)
