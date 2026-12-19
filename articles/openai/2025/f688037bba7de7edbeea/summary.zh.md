---
article_id: f688037bba7de7edbeea
source_content_hash: d7308fd0c458841b640650d1b10c054c2c5235befb69b93c13a094f7644bdc35
generated_at: '2026-12-19T06:32:08+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d7308fd0c458841b6406
source_anchor: IndQA is not a language leaderboard; cross-language scores shouldn't
  be interpreted as direct comparisons
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:32:08+00:00'
  source_content_hash: d7308fd0c458841b640650d1b10c054c2c5235befb69b93c13a094f7644bdc35
  reading_scope: full_text
---

# IndQA：评估印度语言文化理解的新基准

博客介绍 IndQA 基准，包含 2,278 道题，覆盖 12 种语言和 10 个文化领域，由 261 位印度领域专家撰写，涵盖建筑、饮食、历史、宗教等主题。每题含本地语言提示、英文翻译、评分标准和理想答案，采用按专家标准加权打分的 rubric 评分方式。题目经对抗性过滤，仅保留当时 GPT-4o、OpenAI o3、GPT-4.5 及部分 GPT-5 等模型无法给出合格答案的问题。

**阅读价值：**可用于了解该基准的构建方法与评分机制，以及如何用 rubric 式 culturally grounded 题目评估模型在非英语语言上的文化与推理能力；研究社区可参考其方法为覆盖不足的语言或领域创建类似基准。

**证据与限制：**各语言题目不完全相同，IndQA 不是语言排行榜，跨语言分数不应解读为语言能力的直接比较，官方计划仅用于衡量同一模型家族内的进步。题目筛选对抗 OpenAI 模型，可能不利于 OpenAI 模型与外部模型的相对比较。基准发布时的评测结论不代表后续模型表现。

[原文](https://openai.com/index/introducing-indqa)
