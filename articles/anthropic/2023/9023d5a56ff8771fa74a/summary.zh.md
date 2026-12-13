---
article_id: 9023d5a56ff8771fa74a
source_content_hash: 76cab8ebbd5e92246bf629925e6c2985863cad8c180f6011c09e36bcccdb04a4
generated_at: '2026-12-13T12:38:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 76cab8ebbd5e92246bf6
source_anchor: achieving 58.7% on the Codex evaluation compared to 52.8% in our previous
  model
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:38:19+00:00'
  source_content_hash: 76cab8ebbd5e92246bf629925e6c2985863cad8c180f6011c09e36bcccdb04a4
  reading_scope: full_text
---

# 发布 Claude Instant 1.2：更快低价模型的数学、编程与安全性升级

Anthropic 通过 API 发布 Claude Instant 1.2，定位为更快速、低价且能力较强的模型，适用于日常对话、文本分析、摘要和文档理解。官方称其吸收了 Claude 2 的优点，在数学、编程、推理、安全性、引用提取、多语言和问答方面均有提升，并生成更长、更结构化、更遵循格式指令的回答。评测上，Codex 得分 58.7%（1.1 为 52.8%），GSM8K 得分 86.7%（1.1 为 80.9%）；自动红队评估显示幻觉更少、抗越狱能力更强。

**阅读价值：**开发者可通过 Anthropic API 调用该模型；博客给出的两项基准分数可用于了解 Instant 1.2 相对 1.1 在编程与数学任务上的官方对比数据，对选型有参考意义。

**证据与限制：**数据为官方自报的基准与自动红队评估结果，仅对比上一代 1.1，未提供与第三方模型的对比或第三方复现。

[原文](https://www.anthropic.com/news/releasing-claude-instant-1-2)
