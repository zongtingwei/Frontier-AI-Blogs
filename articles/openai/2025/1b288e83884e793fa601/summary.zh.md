---
article_id: 1b288e83884e793fa601
source_content_hash: d3652b01b2194c4f1693e8a73667fae77ab14c9973c3bd55620bff9db61ad902
generated_at: '2026-12-23T01:39:46+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d3652b01b2194c4f1693
source_anchor: The full FrontierScience evaluation spans over 700 textual questions
  (with 160 in the gold set)
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:45+00:00'
  source_content_hash: d3652b01b2194c4f1693e8a73667fae77ab14c9973c3bd55620bff9db61ad902
  reading_scope: full_text
---

# FrontierScience：评测AI科研能力的物理化学生物新基准

OpenAI介绍FrontierScience基准，包含超过700道文本题（金集160题），覆盖物理、化学和生物。Olympiad分集由42位国际奖牌得主或国家队教练出题，共109枚奖牌，含100道短答案题；Research分集由45位博士级科学家设计，含60道按10分评分细则打分的多步研究子任务，模型得分至少7/10才算正确。初始评测中GPT-5.2在Olympiad得77%、Research得25%，Gemini 3 Pro在Olympiad得76%。

**阅读价值：**了解评测专家级科学推理能力的方法与评分架构；研究者可使用开源的Olympiad金集100题和Research金集60题复现评测、对比模型表现，并通过失败分析定位推理、逻辑、计算及小众概念上的不足。

**证据与限制：**评分为模型（GPT-5）自动评分而非专家人工逐题批改；任务经过对OpenAI内部模型的筛选，可能偏向不利于这些模型；长任务使用多细则评分客观性低于检查最终答案。基准未覆盖生成真正新假设、视频等多模态及与真实实验系统交互的能力。文中评测数字为官方自报结果。

[原文](https://openai.com/index/frontierscience)
