---
article_id: c08623db4eadd8ff4fe8
source_content_hash: 04dc828fc612cd9eec0e42c8c8c6271a2aac09afb8a00c05e6e1c9bba3ca3d5c
generated_at: '2026-12-04T12:17:25+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 04dc828fc612cd9eec0e
source_anchor: with substantial gains over Sonnet 4.6 in reasoning, tool use, coding,
  and knowledge work
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:24+00:00'
  source_content_hash: 04dc828fc612cd9eec0e42c8c8c6271a2aac09afb8a00c05e6e1c9bba3ca3d5c
  reading_scope: full_text
---

# Claude Sonnet 5 发布及 Sonnet 4.6 迁移注意事项

官方报告称，Claude Sonnet 5 在推理、工具使用、编码和知识工作方面较 Sonnet 4.6 有显著提升，性能接近 Opus 4.8 且价格更低；截至 8 月 31 日的 introductory pricing 为每百万输入 token 2 美元、输出 token 10 美元。它在所有计划提供，并作为 Free 和 Pro 默认模型。迁移要点包括 1M token 上下文、128K 最大输出、默认启用 adaptive thinking；budget_tokens 手动扩展思考及非默认 temperature、top_p、top_k 会返回 400，新分词器使同一文本约多产生 30% token。

**阅读价值：**可用于比较模型选型、核算限时 API 价格，并在从 Sonnet 4.6 迁移前调整采样参数、思考预算及 token 用量预估。

**证据与限制：**性能和 agentic 能力均为官方表述，博客未列评测数据或独立验证；所列价格为截至 8 月 31 日的介绍价，不能视为长期价格。

[原文](https://claude.com/changelog/claude-sonnet-5)
