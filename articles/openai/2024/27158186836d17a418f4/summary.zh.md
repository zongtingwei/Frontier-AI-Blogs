---
article_id: 27158186836d17a418f4
source_content_hash: 81d8e0913fef320d753e4f4cccd4786bb0bb04b30f0415dc058660ca1b2d9565
generated_at: '2026-12-13T13:05:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 81d8e0913fef320d753e
source_anchor: 'SimpleQA, which contains 4,326 short, fact-seeking ques-

  tions'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:05:15+00:00'
  source_content_hash: 81d8e0913fef320d753e4f4cccd4786bb0bb04b30f0415dc058660ca1b2d9565
  reading_scope: full_text
---

# SimpleQA：OpenAI 测量大语言模型短问答事实性的基准技术报告

报告介绍 SimpleQA，一个包含 4,326 道短事实问答题的基准，用于评估模型回答简短事实性问题的能力及是否“知道自己知道什么”。题目由 AI 训练员针对 GPT-4 的回答对抗式收集，要求每题只有单一、无争议且不随时间变化的答案，并由两名训练员独立作答一致后才保留；使用提示 ChatGPT 分类器将回答评为正确、错误或未作答，作者基于 1,000 题抽查估计基准本身错误率约 3%。评测结果显示更大模型准确率更高：OpenAI o1-preview 正确率 42.7%（F-score 44.8）最高，GPT-4o 为 38.2%，GPT-4o 和 Claude 均低于 50%；Claude 模型倾向更少作答，如 Claude-3.5-Sonnet 正确率 28.9% 但未作答率达 35.0%。报告还用两种方式测量校准：模型自报置信度、以及同一问题重复提问 100 次的答案频率，发现更大模型（如 o1-preview）校准更好，但自报置信度普遍高于实际准确率。

**阅读价值：**可用于评估模型在短事实问答上的准确性与弃答行为，以及衡量模型置信度校准；报告给出了题目设计标准、判分提示模板和 F-score 及带罚分指标的公式，研究者可据此复现评测或构建类似基准。

**证据与限制：**仅覆盖有单一可验证答案的短事实问答，能否推广到长篇回答的事实性是未解决的开放问题；题目要求在 2023 年 12 月 31 日前可回答，不覆盖新知识；评分依赖 ChatGPT 分类器，报告未对其做正式研究（人工抽检 300 条仅 2 处分歧）；基准自身参考答案估计约有 3% 错误率；判分提示词在附录中说明对数字、姓名拼写等有具体宽松规则，结果对这些设定敏感。

[原文](https://arxiv.org/pdf/2411.04368)
