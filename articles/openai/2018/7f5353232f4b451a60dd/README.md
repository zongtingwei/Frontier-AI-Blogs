# OpenAI 用自动发现约100个类型做实体消歧

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-02-07

博客介绍一个实体消歧系统：从 Wikipedia 内部链接抽取候选实体，用 Wikidata 知识图谱确定实体所属类别，再通过启发式搜索或进化算法选出约100个非互斥“类型”，训练双向 LSTM 根据上下文预测词语的类型隶属概率，并用贝叶斯定理在候选实体间消歧。数据清洗方面，用 Wikidata 属性图将指代和借代链接转为泛指含义，使 king 的关联实体从974个降到14个，queen 到 monarch 的链接数从32升到3553。报告在 CoNLL (YAGO) 上达到94.88%准确率（此前最好为91.50%和91.70%），在 TAC KBP 2010 challenge 上达到90.85%（此前为87.20%和87.70%）。

### 用途

可用于理解基于类型系统的实体消歧方法流程：类型选取（learnability 用 AUC 评分、oracle accuracy 启发式）、训练数据构造（英语和法语各400M token）、以及 O(N) 推理设计（用 trie 查找并按链接频率和类型分类器加权排序）；文中提供代码链接和交互式类型系统演示。

### 证据与限制

结果基于当时报告的评测数据集，类型系统由约1000篇 Wikipedia 文章的子集发现，博客自述扩展到全部 Wikipedia 可能得到更广泛适用的类型系统尚未完成；准确率数字为官方自报，推理未采用实体间 coherence 指标；实验限于英语和法语数据。

[原文](https://openai.com/index/discovering-types-for-entity-disambiguation)
