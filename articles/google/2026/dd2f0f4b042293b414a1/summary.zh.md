---
article_id: dd2f0f4b042293b414a1
source_content_hash: cd51a7703763b4f45f87aa40e304564e8cb3f3b3e74ae55b0438ae63b5985dd9
generated_at: '2026-11-16T11:33:53+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: cd51a7703763b4f45f87
source_anchor: During the rollout, you may see different IDs for the same device in
  different locations
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:53+00:00'
  source_content_hash: cd51a7703763b4f45f87aa40e304564e8cb3f3b3e74ae55b0438ae63b5985dd9
  reading_scope: full_text
---

# Google Meet 硬件更换设备 ID 及迁移安排

博客宣布以新 Device ID 替换 Google Meet 硬件的 Legacy ID，覆盖管理控制台设备页面、设备链接、审计日志及 BigQuery 导出、批量操作和质量工具筛选。新日志采用新 ID，历史日志不变；推出期间同一设备可能显示不同 ID，完成推出后设六个月兼容期，期间链接、批量上传、设备列表和质量工具接受两种 ID，之后停止支持旧 ID。

**阅读价值：**可据此检查设备清单、批量更新文件、管理链接和日志关联流程，安排旧 ID 向新 ID 的迁移。

**证据与限制：**适用于拥有 Meet 硬件的 Workspace 客户，终端用户无需操作。当时计划2026年3月23日开始、4月6日前完成；六个月兼容期取决于实际完成时间，原文未确认实际完成日期。

[原文](https://workspaceupdates.googleblog.com/2026/03/new-device-id-for-google-meet-hardware.html)
