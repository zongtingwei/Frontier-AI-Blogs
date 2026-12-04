---
article_id: e7adf05dca1a9b2b25f8
source_content_hash: 1c2ee1adc905b6a52e5008a806590d4d8e72f49243356a6da64977704590ffc1
generated_at: '2026-12-04T12:15:42+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 1c2ee1adc905b6a52e50
source_anchor: Every request counts against both the member's own limit and the pool
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:42+00:00'
  source_content_hash: 1c2ee1adc905b6a52e5008a806590d4d8e72f49243356a6da64977704590ffc1
  reading_scope: full_text
---

# 团队可共享每月汇总预算

博客介绍，pooled budget 当时可让一组人共享一个月度额度，减少重度用户过早触及个人限额、同时其他成员额度闲置的情况。每次请求同时计入成员个人限额和预算池；个人限额用尽，或其可用的所有预算池均用尽时，该成员即停止使用，并可在 Claude 内向管理员申请更多额度。设置时会根据团队近期用量建议金额，有账单权限的管理员会在预算达到 50%、75%、95% 和 100% 时收到邮件提醒。

**阅读价值：**管理员可结合个人限额和共享预算池管理团队月度支出，利用用量建议设置初始金额，并通过分级邮件提醒跟踪消耗。

**证据与限制：**适用于按用量计费的 Enterprise 计划，以及启用 usage credits 的 Standard 或 Premium 席位计划；后两类计划中仅适用于 usage credits。

[原文](https://claude.com/changelog/pooled-budgets)
