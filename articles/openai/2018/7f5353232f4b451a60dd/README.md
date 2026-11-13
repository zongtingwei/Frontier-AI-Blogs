# 自动发现类型以消解实体歧义

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-02-07

文章介绍利用约一百个自动发现的非互斥类型消解词语所指实体：从 Wikipedia 链接与 Wikidata 类别关系构造监督数据，再由神经网络根据上下文预测类型，结合链接频率进行实体排序。官方报告系统在 CoNLL（YAGO）和 TAC KBP 2010 上的准确率分别为 94.88% 与 90.85%，超过文中所列既有结果。

### 用途

为结合知识图谱、类型预测与概率推断的实体链接提供具体方案；类型表示也支持通过指定类别归属加入新实体。

### 证据与限制

结果限于所列数据集，链接频率含噪声且需要启发式修正；类型系统基于较小 Wikipedia 子集发现。完美类型预测下的准确率上限是理想化估计，不是实际模型结果。

[原文](https://openai.com/index/discovering-types-for-entity-disambiguation)
