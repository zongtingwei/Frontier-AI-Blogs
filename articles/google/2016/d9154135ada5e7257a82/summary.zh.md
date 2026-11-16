---
article_id: d9154135ada5e7257a82
source_content_hash: 9d3abae60df7ea03b87623e71c9a48c36ff5d0cf3d7061a25d06e543cd7e756a
generated_at: '2026-11-16T13:13:18+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 9d3abae60df7ea03b876
source_anchor: Starting today, we have enabled logs to remain on a Chromebox for meetings
  device after a crash
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:13:17+00:00'
  source_content_hash: 9d3abae60df7ea03b87623e71c9a48c36ff5d0cf3d7061a25d06e543cd7e756a
  reading_scope: full_text
---

# Chromebox for meetings 新增远程重启、崩溃日志和低带宽共享改进

配合 Chrome OS 48 stable，Chromebox for meetings 支持管理员从 Admin console 远程即时重启设备。设备在发生崩溃后会保留系统日志，便于诊断问题；Chrome 48 还改善了低带宽连接下的屏幕共享性能。远程重启和日志功能面向管理员，屏幕共享改进面向终端用户。

**阅读价值：**适合远程维护会议室设备、排查崩溃原因，并改善网络条件较差时的会议屏幕共享体验。

**证据与限制：**原文明确的是崩溃后保留日志，未说明重启后也会保留；远程重启和日志功能需管理员使用，屏幕共享改进依赖 Chrome 48 更新。

[原文](https://workspaceupdates.googleblog.com/2016/02/whats-new-with-chromebox-for-meetings.html)
