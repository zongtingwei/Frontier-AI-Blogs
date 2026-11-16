---
article_id: 3209fc4f5bdaf1101938
source_content_hash: be1b1391a8f3c333add1c9ccc4385e70a40c1c52db6fdc459ea039743179f77b
generated_at: '2026-11-16T11:42:56+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: be1b1391a8f3c333add1
source_anchor: admins who analyze metrics will have more reporting clarity and can
  better understand activity trends within their domain
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:42:55+00:00'
  source_content_hash: be1b1391a8f3c333add1c9ccc4385e70a40c1c52db6fdc459ea039743179f77b
  reading_scope: full_text
---

# Google Drive 报告指标更新

博客介绍了 Admin Console Apps reports 和 Reports API 中 Drive 指标的调整。指标日期改用太平洋标准时间；团队云端硬盘间移动文件、共享云端硬盘内直接共享会计入共享指标；含嵌入内容的共享只计一次；不影响文件访问权限的权限变更不再计入拥有项目增减。

**阅读价值：**管理员可据此更准确地分析域内 Drive 活动趋势，并通过 Admin Console 或 Reports API 使用调整后的指标。

**证据与限制：**适用于启用 Drive Audit 的 Google Workspace 和 Cloud Identity 相关客户；仅管理员可访问，终端用户没有设置。日期口径和计数规则发生变化，历史趋势比较需注意。

[原文](https://workspaceupdates.googleblog.com/2024/01/updating-metrics-in-google-drive-apps-reports-and-reports-api.html)
