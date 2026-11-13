---
article_id: 7f5353232f4b451a60dd
source_content_hash: 1c7a5641a3fe7cfd4709189d29a67f8b739a877f7be6992cd0672048d73c3588
generated_at: '2026-11-13T07:52:11+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 9053809617a4d8
source_anchor: We need to select the best type system and parameters such that disambiguation
  accuracy is maximized.
validation: schema, Chinese text, exact source anchor, source version
---

# 自动发现类型以消解实体歧义

文章介绍利用约一百个自动发现的非互斥类型消解词语所指实体：从 Wikipedia 链接与 Wikidata 类别关系构造监督数据，再由神经网络根据上下文预测类型，结合链接频率进行实体排序。官方报告系统在 CoNLL（YAGO）和 TAC KBP 2010 上的准确率分别为 94.88% 与 90.85%，超过文中所列既有结果。

**阅读价值：**为结合知识图谱、类型预测与概率推断的实体链接提供具体方案；类型表示也支持通过指定类别归属加入新实体。

**证据与限制：**结果限于所列数据集，链接频率含噪声且需要启发式修正；类型系统基于较小 Wikipedia 子集发现。完美类型预测下的准确率上限是理想化估计，不是实际模型结果。

[原文](https://openai.com/index/discovering-types-for-entity-disambiguation)
