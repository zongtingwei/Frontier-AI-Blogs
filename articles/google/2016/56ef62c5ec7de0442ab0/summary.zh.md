---
article_id: 56ef62c5ec7de0442ab0
source_content_hash: aef2d24dbcdd9d667835ff72b34541b63b354b524306e0d97d28c4de59a78152
generated_at: '2026-11-16T12:54:36+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: aef2d24dbcdd9d667835
source_anchor: Those metrics did not paint a complete picture, because they did not
  include sharing with consumer accounts
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:35+00:00'
  source_content_hash: aef2d24dbcdd9d667835ff72b34541b63b354b524306e0d97d28c4de59a78152
  reading_scope: full_text
---

# Google Admin 控制台调整 Drive 外部共享报告

Google 将移除 Admin 控制台 Highlights 报告中的“Shared outside domain”指标，以及 Security 报告中的“Externally shared files”列，因为原统计未覆盖消费者账号和含外部成员的 Google Groups。与此同时，多个共享类别和审计事件被重命名，以区分外部链接共享、内部链接共享及链接共享权限变化。Drive 审计报告仅面向 Google Apps Unlimited 客户。

**阅读价值：**管理员应更新报告解读和内部监控映射，避免把移除的指标当作完整外部共享统计，并使用新的类别名称区分公开、域内和特定收件人共享。

**证据与限制：**该公告说明的是当时的报告移除、命名调整和后续改进计划，没有给出新的完整外部共享统计方案或历史数据迁移方式。

[原文](https://workspaceupdates.googleblog.com/2016/02/more-accurate-reporting-on-google-drive.html)
