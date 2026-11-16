---
article_id: 038e9163bb558d7fb378
source_content_hash: de18253c69910aff0b7a53206bcadf524d5191b121328c6ea4d89457fc6cee1e
generated_at: '2026-11-16T11:31:48+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: de18253c69910aff0b7a
source_anchor: Administrators can now gain crucial context about the devices used
  to perform actions.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:48+00:00'
  source_content_hash: de18253c69910aff0b7a53206bcadf524d5191b121328c6ea4d89457fc6cee1e
  reading_scope: full_text
---

# Workspace 审计日志扩展资源所有者、操作主体及设备字段

博客介绍 Workspace 审计日志的三类增强：资源属性新增所有者类型与身份信息，资源和操作主体应用信息覆盖更多日志来源，并新增用户设备信息。设备字段包括设备 ID、操作系统版本及设备类型，可在调查工具、Admin SDK Reports API、SecOps 和 BigQuery 中提供调查线索；当时计划自2026年4月29日起逐步推出，最长15天可见。

**阅读价值：**可用于规划安全调查中的资源归属核查、操作来源追踪和设备上下文分析，并检查现有日志分析流程需要接入哪些新增字段。

**证据与限制：**仅适用于具有合格审计日志许可的 Workspace 版本；各字段支持的数据源不同，不能推断所有日志均包含全部字段。原文未提供检测准确率或调查效率的实测结果。

[原文](https://workspaceupdates.googleblog.com/2026/04/workspace-audit-logs-new-functionality-and-expanded-event-fields-in-the-admin-console.html)
