---
article_id: d75a0405796910c08972
source_content_hash: 94f2d95d048861da576bf45e9475d73372ce95abbec67d3180d88d43b2b52a48
generated_at: '2026-11-16T11:35:29+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 94f2d95d048861da576b
source_anchor: Thresholds are applied cumulatively across user actions, not on a per-activity
  basis.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:27+00:00'
  source_content_hash: 94f2d95d048861da576bf45e9475d73372ce95abbec67d3180d88d43b2b52a48
  reading_scope: full_text
---

# Google Workspace 将报告规则合并为活动规则

博客介绍，Workspace 将报告规则与活动规则合并，原有报告规则自动转换，管理控制台统一显示“Activity rules”。具备完整活动规则功能的版本新增无阈值规则，阈值按用户操作累计计算；部分商业和教育版本获得通知频率设置及更详细告警，但不能设置阈值和执行动作，拥有 Reports 权限的管理员自动获得活动规则查看与管理权限。

**阅读价值：**帮助管理员梳理规则迁移后的权限、告警频率及版本差异，配置事件发生即触发的规则或减少重复通知。

**证据与限制：**功能权限按版本区分：Business Starter、Standard、Plus，Education Fundamentals、Standard 和 Enterprise Essentials 不支持阈值及规则动作。正文将 Chrome Enterprise Premium 列入保留完整功能的客户，但末尾适用版本清单未列出它；文章称当时已可用，未提供告警效果评测。

[原文](https://workspaceupdates.googleblog.com/2025/09/reporting-rules-are-now-activity-rules.html)
