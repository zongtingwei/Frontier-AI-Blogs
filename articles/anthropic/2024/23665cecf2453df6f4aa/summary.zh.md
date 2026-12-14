---
article_id: 23665cecf2453df6f4aa
source_content_hash: 50b55265722aad73728940bf0214133c0b41e7114ad9d9ddc2393edbf2b7305f
generated_at: '2026-12-14T12:41:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 50b55265722aad737289
source_anchor: each successive model generation is rated to be more persuasive than
  the previous
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:41:20+00:00'
  source_content_hash: 50b55265722aad73728940bf0214133c0b41e7114ad9d9ddc2393edbf2b7305f
  reading_scope: full_text
---

# 测量语言模型的说服力：Anthropic 跨代模型评测

Anthropic 设计了一套三步实验：让参与者先对某条声明打分，阅读一段约250词的论证后再重新打分，以立场变化幅度作为说服力指标。研究覆盖28个较少极化的话题、56条声明，比较 Claude 1/2/3 三代模型的紧凑与前沿两类模型，并招募3,832名参与者撰写或评分论证。结果显示同类模型逐代说服力上升，Claude 3 Opus 的论证与人类写作者的论证说服力无统计学显著差异；控制条件（反驳不容置疑的事实声明）得分接近零。

**阅读价值：**提供了可复用的说服力测量方法与公开数据集（Hugging Face），可用于研究 AI 说服力评估、模型规模与能力的关系，以及误导性信息风险；文中还发现允许编造事实的 Deceptive 提示策略整体最具说服力，提示人们往往不核实信息。

**证据与限制：**实验仅测试单轮论证、以英文和美国文化语境为主，人类写作者非专业说服专家，且未测量实验后的行为改变；说服力基于自我报告的立场变化，可能受锚定效应和参与者期望影响，结果未必能推广到真实世界或其他语言文化环境。

[原文](https://www.anthropic.com/research/measuring-model-persuasiveness)
