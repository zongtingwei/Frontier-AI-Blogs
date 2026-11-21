---
article_id: 4bdc56229cf5752d46e3
source_content_hash: 2a8b14860ab055708a35effe4d0a6e2ef8b015b04b11954a3882577276ba3d07
generated_at: '2026-11-21T03:16:46+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2a8b14860ab055708a35
source_anchor: uses GPT to turn unstructured text and images into quantitative measurements
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-21T03:16:46+00:00'
  source_content_hash: 2a8b14860ab055708a35effe4d0a6e2ef8b015b04b11954a3882577276ba3d07
  reading_scope: full_text
---

# GABRIEL：将定性数据转化为定量测量的开源工具包

博客介绍 OpenAI 经济研究团队发布的 GABRIEL，一个开源 Python 工具包，用 GPT 把非结构化文本和图像转为定量测量。研究者用日常语言描述要测量的内容，工具即可在数千到数百万份文档上统一应用该问题并返回分数。它还提供数据集合并、去重、段落编码、理论构思和文本去标识化等辅助功能。

**阅读价值：**经济学家、社会科学家和数据科学家可借此对课程大纲、访谈、评论等定性数据做大规模一致标注，减少重复人工编码；附教程 notebook，技术门槛较低。

**证据与限制：**准确性基于官方论文在多场景的基准测试自报，具体效果随测量任务和数据类型而异；结果仍需研究者自行验证后再下结论。

[原文](https://openai.com/index/scaling-social-science-research)
