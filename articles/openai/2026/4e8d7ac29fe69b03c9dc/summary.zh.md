---
article_id: 4e8d7ac29fe69b03c9dc
source_content_hash: 20b92cd1eee27db9242ea5a25442ec517e2add5c4d48acd0dbaa0f71f30d6920
generated_at: '2026-12-16T03:45:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 20b92cd1eee27db9242e
source_anchor: Meesho tracks the share of bugs mReview catches on its own
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:45:13+00:00'
  source_content_hash: 20b92cd1eee27db9242ea5a25442ec517e2add5c4d48acd0dbaa0f71f30d6920
  reading_scope: full_text
---

# Meesho 用 GPT-6.1 Sol 与 Codex SDK 让 AI 自动审核低风险拉取请求

印度电商平台 Meesho 介绍其基于 GPT-6.1 Sol 和 Codex SDK 构建的代码审核系统 mReview。多个 agent 分别检查功能错误、安全问题和性能影响，再由独立 agent 追踪调用链验证证据，无法指向具体代码的发现不会出现在评论中；另一个 agent 去重并只发布 blocker 和 warning。博客举例说明 mReview 发现一个所有商品同价、无法失败（catch blind spot）的自动化测试，并在合并前由工程师修复。系统还会评估每个 pull request 的风险，仅在低风险且所有评论已解决时自动批准，高风险变更留给人工审核。

**阅读价值：**了解多 agent 代码审核的流水线设计：先广撒网找疑似问题，再要求可验证证据、去重分级，以及用“开发者解决评论的比例”衡量工具可信度的指标思路；对搭建 AI 辅助代码审核流程的工程团队有直接参考价值。

**证据与限制：**内容来自 OpenAI 发布的客户案例，效果由 Meesho 工程师自述，博客未给出具体的 bug 捕获率或评论解决率数字；仅覆盖该公司的内部使用场景，不代表其他环境下的可复制结果。

[原文](https://openai.com/business/customer-stories/meesho-code-review-codex)
