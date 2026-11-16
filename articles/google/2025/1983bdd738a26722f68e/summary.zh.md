---
article_id: 1983bdd738a26722f68e
source_content_hash: 0e9ede7eacb3a22a1039d0a1183a82bfc5712e9ef5e73fc1cd4c964fa9bb288c
generated_at: '2026-11-16T11:34:49+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 0e9ede7eacb3a22a1039
source_anchor: The updates involve changes to event names, event types, and the volume
  of these affected log events.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:48+00:00'
  source_content_hash: 0e9ede7eacb3a22a1039d0a1183a82bfc5712e9ef5e73fc1cd4c964fa9bb288c
  reading_scope: full_text
---

# Google Workspace 更新管理员审计日志事件结构

博客介绍了部分管理员审计日志的结构与事件建模更新，涉及账号安全、Gmail、Drive 设置及其他管理员定义的设置，目标是让日志更清晰、详细和精确。更新会改变事件名称、类型和数量，部分旧事件可能冗余；管理员可能需要调整查询、告警和报告，新旧事件当时将继续并存，以便完成迁移。

**阅读价值：**可作为审计查询与告警迁移的规划依据，帮助管理员利用更细粒度日志调查安全事件和数据使用情况。

**证据与限制：**原文未列出具体事件变更，完整清单需参阅其链接的帮助文档。适用范围限具备审计日志资格的 Workspace 许可；当时计划自2025年10月29日起逐步推出，最长15天可见。

[原文](https://workspaceupdates.googleblog.com/2025/10/enhanced-admin-audit-log-events.html)
