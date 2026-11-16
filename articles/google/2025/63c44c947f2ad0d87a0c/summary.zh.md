---
article_id: 63c44c947f2ad0d87a0c
source_content_hash: 239f6753dbd9a43f0229d25057b2081216a05090000b372e939d19605ccd0f76
generated_at: '2026-11-16T11:33:48+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 239f6753dbd9a43f0229
source_anchor: The audit events contain quality metrics about both direct media delivery
  from Google's servers
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:47+00:00'
  source_content_hash: 239f6753dbd9a43f0229d25057b2081216a05090000b372e939d19605ccd0f76
  reading_scope: full_text
---

# Google Meet 扩展直播质量指标，辅助管理员调整网络

博客介绍，Meet 为直播观看者记录的审计事件新增了质量指标，帮助管理员了解观看体验，并识别可能改善直播质量的网络配置调整。这些指标同时覆盖 Google 服务器直接传送媒体，以及使用 eCDN 时的对等辅助媒体传送；管理员可通过 Admin SDK 获取，公告当时已开放。

**阅读价值：**可作为排查直播观看质量、比较两种媒体传送路径及确定网络调整方向的参考。

**证据与限制：**原文未提供指标的具体定义、诊断阈值或网络调整后的实测效果。所有 Google Workspace 客户的直播观看者均记录审计事件，但主持直播仍需符合资格的 Workspace 许可。

[原文](https://workspaceupdates.googleblog.com/2025/11/fine-tune-network-meet-live-streaming-metrics.html)
