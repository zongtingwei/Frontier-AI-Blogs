---
article_id: 046b792fcbb07365e7ae
source_content_hash: 85635a2ebd81edf2170b0770aaa9935031ab351d60abc9fdfcbb1f1434ae99f7
generated_at: '2026-12-04T12:16:58+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 85635a2ebd81edf2170b
source_anchor: a session that reaches it pauses with the `budget_reached` stop reason
  instead of starting new model requests
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:58+00:00'
  source_content_hash: 85635a2ebd81edf2170b0770aaa9935031ab351d60abc9fdfcbb1f1434ae99f7
  reading_scope: full_text
---

# Claude Managed Agents 增加会话支出上限

博客介绍，Claude Managed Agents 会话可设置按 list rates 计算的硬性支出预算；达到上限后，会话以 `budget_reached` 为停止原因暂停，不再发起新的模型请求。会话还可配置能力不低于 agent 自身模型的 advisor，在主线程规划或最终审查等轮次中接受咨询，费用按 advisor 费率计算。`inference_geo` 可按 agent 或会话指定推理位置，挂载仓库 `.claude/skills` 中的 skills 会在会话启动时被发现。

**阅读价值：**可用于限制长时会话的预算敞口、在关键环节引入顾问复核，并集中管理推理区域和仓库技能配置。

**证据与限制：**原文未说明预算暂停的时延、支持的地域或 advisor 能力判定方式；预算按 list rates 计算，顾问咨询另计费，不能把上限理解为所有相关成本的统一封顶。

[原文](https://claude.com/changelog/managed-agents-session-spend-limits)
