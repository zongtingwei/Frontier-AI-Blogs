---
article_id: aa0466963d7a78244dec
source_content_hash: 927a342a3c408d6fa8f4fbc6ded93ba318ba8dab42c13ef566a242feb3503bb9
generated_at: '2026-12-18T02:47:05+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 927a342a3c408d6fa8f4
source_anchor: The new model, `text-embedding-ada-002`, replaces five separate models
  for text search, text similarity, and code search
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:47:05+00:00'
  source_content_hash: 927a342a3c408d6fa8f4fbc6ded93ba318ba8dab42c13ef566a242feb3503bb9
  reading_scope: full_text
---

# OpenAI 发布新嵌入模型 text-embedding-ada-002

OpenAI 当时发布 text-embedding-ada-002，将 text-similarity、text-search-query、text-search-doc、code-search-text 和 code-search-code 五个模型合并为一个。博客介绍其在文本搜索、代码搜索和句子相似度任务上优于旧模型，上下文长度从 2048 提升到 8192，嵌入维度为 1536，价格比 Davinci 低 99.8%。

**阅读价值：**需要在文本搜索、句子相似度或代码搜索场景选型嵌入模型时，可据此对比旧模型的性能、上下文长度、维度与价格；文中给出两行 Python 调用 /embeddings 端点的示例，并附 Kalendar AI（在 3.4 亿用户档案中减少 40–56% 无效投放）和 Notion 搜索等应用案例。

**证据与限制：**博客官方自报的评测基于旧嵌入论文所用数据集；该模型在 SentEval linear probing 分类基准上未超过 text-similarity-davinci-001，对需在嵌入向量上训练线性分类层的任务，官方建议两个模型实测比较后择优。博客内容反映当时情况，不代表现状。

[原文](https://openai.com/index/new-and-improved-embedding-model)
