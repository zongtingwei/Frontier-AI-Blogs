---
article_id: cc8649b58329bb2d77b4
source_content_hash: f4c2ac51ae9db1e70fc0676928b4e3a52bcd6dec1c8d99b4f0d4445f50b0554d
generated_at: '2026-11-16T11:35:39+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: f4c2ac51ae9db1e70fc0
source_anchor: This allows admins to track user activity and interactions with Gemini
  in the Gemini app and Workspace apps
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:38+00:00'
  source_content_hash: f4c2ac51ae9db1e70fc0676928b4e3a52bcd6dec1c8d99b4f0d4445f50b0554d
  reading_scope: full_text
---

# Gemini 审计日志接入 Reports API 与调查工具

博客介绍管理员通过 Admin SDK Reports API 获取 Gemini 审计日志，追踪 Gemini 应用及 Workspace 中的用户活动，包括执行动作、所在应用和使用功能。日志可用于统计活跃用户、功能使用频率与最后使用时间，辅助识别培训需求及高频用户；相关信息也计划接入审计调查和安全调查工具，用于活动审查及潜在安全、隐私问题排查。

**阅读价值：**可据此规划组织级 Gemini 使用统计、培训资源分配和审计流程，并将日志接入现有管理分析系统。

**证据与限制：**日志反映使用行为，不证明生产力提升；当时 API 已提供，调查工具自2025年7月1日起延长推出。Gemini 日志需相应产品资格，安全调查工具另受版本限制，不能将所有工具视为全客户通用。

[原文](https://workspaceupdates.googleblog.com/2025/07/gemini-audit-logs-reporting-api-audit-and-security-invesitgation-tools.html)
