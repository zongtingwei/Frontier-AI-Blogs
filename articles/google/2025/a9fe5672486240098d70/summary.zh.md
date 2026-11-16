---
article_id: a9fe5672486240098d70
source_content_hash: 9190564d91842f2451cab66fadc5bb0ceb6878e8b10a3c50e2e11ac4ee502625
generated_at: '2026-11-16T11:34:55+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 9190564d91842f2451ca
source_anchor: we are moving audit logs for certain settings from
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:54+00:00'
  source_content_hash: 9190564d91842f2451cab66fadc5bb0ceb6878e8b10a3c50e2e11ac4ee502625
  reading_scope: full_text
---

# Google Meet 硬件部分设置的审计日志迁移至应用设置事件

博客宣布，Google Meet 硬件的发布渠道、显示器节能、主屏幕、电话呼叫及告警接收者设置，其审计日志将从旧 Chromebox 设备设置变更事件迁移至应用设置的变更、创建或删除事件。迁移自2025年8月7日开始，过渡期内新旧事件位置均会记录；自8月28日起，这些日志不再出现在旧事件下。

**阅读价值：**为管理员调整审计查询、事件筛选和监控规则提供明确的事件名称及切换日期，便于处理过渡期重复记录。

**证据与限制：**范围仅包括公告列出的五类设置，适用于配有 Meet 硬件的所有 Google Workspace 客户；变更自动发生，最终用户无需操作。原文未说明其他设置日志或历史日志的迁移方式。

[原文](https://workspaceupdates.googleblog.com/2025/07/audit-log-changes-for-select-google.html)
