---
article_id: 04703253d79f040051ff
source_content_hash: dffb824c24584981e3187fd203cbdc1f65d63404590fdb20df424979ef8dcac8
generated_at: '2026-11-16T11:06:09+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: dffb824c24584981e318
source_anchor: an LLM must synthesize the complex information in the document and
  generate a long-form response
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:09+00:00'
  source_content_hash: dffb824c24584981e3187fd203cbdc1f65d63404590fdb20df424979ef8dcac8
  reading_scope: full_text
---

# FACTS Grounding：评估大语言模型事实性的新基准

博客介绍 Google DeepMind 与 Google Research 推出的 FACTS Grounding 基准，包含 1719 个示例，要求模型基于所提供文档生成长篇回答；示例分公开集（860 例）与私有保留集（859 例），文档最长 32000 token，覆盖金融、技术、零售、医学、法律等领域，任务包括摘要、问答和改写，不含需要创造力、数学或复杂推理的任务。评测采用 Gemini 1.5 Pro、GPT-4o 和 Claude 3.5 Sonnet 三个前沿模型作评审，分资格审核与事实准确两阶段打分，成绩公布在 Kaggle 排行榜。

**阅读价值：**了解长文档事实性基准的设计方法（两阶段评审、多评审模型减少同族偏好、公私集防污染），以及如何用公开集评测自己的模型或提交模型上榜。

**证据与限制：**评审为 LLM 自动判断（经与人工评分一致性验证）；基准明确排除需要推理、数学或创造力的示例，仅测基础事实性；博客承认基准会随领域进步而过时，将持续迭代。

[原文](https://deepmind.google/blog/facts-grounding-a-new-benchmark-for-evaluating-the-factuality-of-large-language-models)
