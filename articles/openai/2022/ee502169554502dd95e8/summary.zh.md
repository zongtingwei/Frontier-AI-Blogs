---
article_id: ee502169554502dd95e8
source_content_hash: 4419fe9f858d7b8f68e766f8267837860dad0bb70b4c333fecdcecf892548ed7
generated_at: '2026-11-13T07:47:41+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2d24642e800dc8
source_anchor: The models take either text or code as input and return an embedding
  vector.
validation: schema, Chinese text, exact source anchor, source version
---

# 推出文本与代码嵌入

文章介绍当时发布的文本相似度、文本搜索和代码搜索三类嵌入模型，将文本或代码映射为向量，用于检索、聚类和分类。官方报告其在三项标准基准上优于此前方法，其中代码搜索相对提升 20%；文中还列举天文报告检索、教材与学习目标匹配、客户需求标注等案例，展示向量表示在超越关键词匹配方面的应用。

**阅读价值：**帮助按文本比较、文档检索和自然语言找代码选择嵌入用途，并理解预计算向量及相似度比较的基本流程。

**证据与限制：**基准成绩与客户案例属于不同证据，案例中的准确率和效率提升不保证迁移到其他数据；模型系列与接口说明均为历史发布信息。

[原文](https://openai.com/index/introducing-text-and-code-embeddings)
