---
article_id: 776f34c26cded627da48
source_content_hash: 28136e95ed4537e3db7fb7662e10f82e211f9c3cdfb508012192d02a59d21a0b
generated_at: '2026-11-13T15:10:16+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 28136e95ed4537e3db7f
source_anchor: we trained a new model using Constitutional AI, aligning the model
  to the publicly-sourced
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:10:16+00:00'
  source_content_hash: 28136e95ed4537e3db7fb7662e10f82e211f9c3cdfb508012192d02a59d21a0b
---

# Collective Constitutional AI：用公众输入对齐语言模型的报告

报告介绍了 Anthropic 与 Collective Intelligence Project 合作的 Collective Constitutional AI 实验：通过开源审议平台 Polis 向约 1,000 名具代表性的美国成年人收集意见，让其提交并投票选出规范性原则，整理成公众设计的 AI 宪法。该宪法与当时 Anthropic 用于训练 Claude 的宪法约 50% 的价值观重合，公众版本更强调客观性、中立性和可及性，且更多倡导希望出现的行为而非仅规避不良行为。团队随后用 Constitutional AI 方法将新模型对齐到公众宪法，并与 Anthropic 宪法训练的模型对比：两个模型在数学和语言理解基准上表现相当，交互测试中同样被认为有帮助和无害，而公众宪法模型在九个社会维度上的负面刻板印象偏差更小。

**阅读价值：**了解如何在模型对齐中纳入公众审议流程的具体做法，包括 Polis 平台的使用、宪法的整理与格式化、对齐训练和下游评测设计，可为设计民主参与式 AI 治理或社区定制宪法提供可参照的流程和结果基准。

**证据与限制：**报告为 2023 年 12 月发布的当时研究摘要；公众样本仅限约 1,000 名美国成年人，代表性局限于该群体，不能直接推广到其他国家和地区；偏差评测基于九个社会维度，覆盖范围有限；报告未详细说明审议样本的抽样细节和长期行为影响。

[原文](https://assets.claude.com/b43359be43cabdbe3a8ffd60ea8a68acf25cb22e.pdf)
