---
article_id: 220d1e8322e43e6537ec
source_content_hash: fe9c6e2d4f9837f2bf424541712110ca4b7724191c61ed02a8b149d36f9280a4
generated_at: '2026-11-16T11:40:00+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: fe9c6e2d4f9837f2bf42
source_anchor: Meet hardware log events are now captured in the security investigation
  tool
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:39:59+00:00'
  source_content_hash: fe9c6e2d4f9837f2bf424541712110ca4b7724191c61ed02a8b149d36f9280a4
  reading_scope: full_text
---

# Meet Hardware 日志接入安全调查工具和 BigQuery

博客介绍 Meet hardware 日志事件现在可在安全调查工具中查看历史记录并创建自定义提醒，也可从单个设备页面跳转查看。通过 BigQuery 集成，管理员能批量导入日志，构建整个设备群的历史视图，并按使用量、特定时间段故障等维度进行分析。

**阅读价值：**适合对 Meet Hardware 设备群进行历史审计、异常提醒、故障定位和规模化使用分析，尤其可将设备日志纳入 BigQuery 查询流程。

**证据与限制：**需要有效的 Google Meet hardware license 和相应 Security Center 权限；安全调查工具与 BigQuery 日志报告支持的 Workspace 版本并不完全相同，且本文描述的是 2024 年 8 月起逐步发布的功能。

[原文](https://workspaceupdates.googleblog.com/2024/08/google-meet-hardware-logs-security-investigation-tool-big-query.html)
