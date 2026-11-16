---
article_id: c14af885ed4c8e06704f
source_content_hash: 7e930e638d4ce91b8d15b1b673dbf3481ddc7b088d2d2d5af9bf8171800d7b39
generated_at: '2026-11-16T11:39:25+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 7e930e638d4ce91b8d15
source_anchor: admins can turn on client debug logs in the Admin console to get detailed
  information
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:39:25+00:00'
  source_content_hash: 7e930e638d4ce91b8d15b1b673dbf3481ddc7b088d2d2d5af9bf8171800d7b39
  reading_scope: full_text
---

# Google Meet eCDN 新增客户端调试日志

博客介绍 Google Meet Enterprise Content Delivery Network 的客户端调试日志，帮助管理员了解 eCDN 配置如何影响私有网络不同位置的客户端。日志包括设备状态、客户端所属网络，以及传输速率和对等连接等性能统计，可用于监控对等规则、优化带宽目标和排查问题。

**阅读价值：**管理员可用这些信息验证 eCDN 规则是否按预期工作，并在部署和支持排障时定位配置影响。

**证据与限制：**日志提供配置和性能信息，但博客没有给出具体带宽节省数值或独立性能评测；功能当时面向所有 Workspace 客户逐步推出。

[原文](https://workspaceupdates.googleblog.com/2024/10/google-meet-ecdn-client-debug-logs.html)
