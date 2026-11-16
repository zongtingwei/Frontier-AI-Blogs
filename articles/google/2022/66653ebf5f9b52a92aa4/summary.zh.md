---
article_id: 66653ebf5f9b52a92aa4
source_content_hash: 2cb93c920033688a89cd44ce814bf61cf867e1f26e8c71fe5abfcb6c13be97bd
generated_at: '2026-11-16T15:44:09+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2cb93c920033688a89cd
source_anchor: violating our rules only 8% of the time when probed
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:09+00:00'
  source_content_hash: 2cb93c920033688a89cd44ce814bf61cf867e1f26e8c71fe5abfcb6c13be97bd
  reading_scope: full_text
---

# Sparrow 技术报告：用规则化人类反馈与证据检索对齐信息检索对话代理

报告介绍 Sparrow，一个基于 Chinchilla 70B 的信息检索对话代理，通过 RLHF 训练使其更有帮助、更正确、更无害。方法上有两项新增：一是把对话要求拆解为 23 条自然语言规则（如不得提供财务建议、不得声称有身体），让标注者逐条评判并训练规则条件奖励模型，用 A2C 强化学习同时优化偏好奖励与规则遵守；二是借鉴 GopherCite，使代理生成搜索查询并引用 Google 搜索片段作为行内证据。关键结果：对事实问题，带证据的回答有 78% 被评为有证据支持且合理；在人类对抗探测下规则违反率降至 8%，且偏好率高于 prompting 基线；规则条件分类器比通用安全分类器 AUC 更高（0.85 对 0.77）且更省数据。报告还发现 RL 调优会放大数据集偏差：BBQ 歧义题偏差分数从约 0.05 升至 0.10，模型更少回答“不知道”；对刻板印象、医疗/法律建议等规则改善有限。

**阅读价值：**可了解早期 RLHF 对话代理的完整工程管线：规则化对抗探测、多目标奖励建模、self-play RL、reranking@8 及共享冻结层的多模型内存优化；其“规则条件奖励模型优于通用安全分类器”和“实例性伤害缓解可能加剧分布性偏差”的结论对安全对齐研究设计有直接参考价值。

**证据与限制：**规则集仅 23 条，报告明确表示非全面、需扩展后才能实际部署；证据每次只用一个约 500 字符的搜索片段，不支持多步检索；78% 支持率与 8% 违反率均来自自建的标注者评测，正确性小规模评估由论文作者标注；分布性偏差分析限于 Winogender、Winobias、BBQ 等基准；数据为 2022 年状态，属历史研究报告。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Authors-Notes/sparrow/sparrow-final.pdf)
