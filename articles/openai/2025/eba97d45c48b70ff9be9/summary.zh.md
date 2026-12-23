---
article_id: eba97d45c48b70ff9be9
source_content_hash: dae5c70f150980034b302822f1719c99d7020a7da30ff6f4a720f26b995294f5
generated_at: '2026-12-23T01:39:58+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: dae5c70f150980034b30
source_anchor: Built in partnership with 262 physicians who have practiced in 60 countries,
  HealthBench includes 5,000 realistic health conversations
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:58+00:00'
  source_content_hash: dae5c70f150980034b302822f1719c99d7020a7da30ff6f4a720f26b995294f5
  reading_scope: full_text
---

# OpenAI 发布 HealthBench：医疗健康领域 AI 基准测试

博客介绍 HealthBench，这是由 262 名在 60 个国家执业的医生参与构建的基准，包含 5,000 段多轮、多语言的真实健康对话，每段对话配有医生撰写的评分细则，共 48,562 条，由基于模型的评分器（GPT-4.1）按细则打分。对话分为紧急情况、处理不确定性、全球健康等七个主题，细则按准确性、沟通质量、寻求背景信息等维度分级。官方报告 o3 优于 Claude 3.7 Sonnet 和 Gemini 2.5 Pro；GPT-4.1 nano 以 25 倍更低的成本超过 2024 年 8 月的 GPT-4o。另推出 HealthBench Consensus（3,671 例经多名医生共识验证）和 HealthBench Hard（1,000 例当前前沿模型仍表现不佳）两个变体，基准与数据已在 GitHub 开放。

**阅读价值：**模型开发者可用该开放基准量化医疗场景下的模型表现，研究者可利用主题、维度及 Consensus/Hard 子集定位薄弱环节（如查询背景不足时的表现和 worst-of-n 可靠性），官方报告的分数可作为比较基线。

**证据与限制：**评测结果由基于模型的评分器（GPT-4.1）给出，官方通过元评测显示其与医生评分的一致性接近医生之间的一致性，但仍属模型自动评分而非医生逐一人工判定。博客强调对话是合成生成加人工对抗测试制作，模拟真实使用而非真实临床数据；基准得分高不等于临床安全或疗效。官方声明即使是最新模型在为信息不足的查询寻求必要背景及最坏情况可靠性上仍有较大改进空间。

[原文](https://openai.com/index/healthbench)
