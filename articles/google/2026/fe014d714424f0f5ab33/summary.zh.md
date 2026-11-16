---
article_id: fe014d714424f0f5ab33
source_content_hash: 33132dd952103a03e9b8e182f17e4ca2c8af55285ad9c09894e86b62f75acaa6
generated_at: '2026-11-16T11:34:04+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 33132dd952103a03e9b8
source_anchor: Additionally, we have also added filtering support for the Actor application
  info attribute for Gmail log events.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:03+00:00'
  source_content_hash: 33132dd952103a03e9b8e182f17e4ca2c8af55285ad9c09894e86b62f75acaa6
  reading_scope: full_text
---

# Workspace 审计日志扩展筛选与事件字段

博客介绍 Workspace 审计日志四项增强：安全调查工具支持更细的 Gmail、Drive 资源筛选，包括分类标签，并增加 Gmail 操作者应用信息筛选；发送至 SecOps 的适用事件扩展应用和网络字段。AdminSDK 的 Activities.List 可按 RegionCode、OAuthClientId 筛选，分别使用 networkInfoFilter、applicationInfoFilter；发布至 AdminSDK 和 BigQuery 的事件新增 OwnerDetails，记录资源所有者类型及身份。

**阅读价值：**管理员可按敏感内容标签、地区或应用缩小调查范围，并利用所有者信息追踪资源归属，调整日志查询与分析流程。

**证据与限制：**仅适用于具备审计日志资格许可的 Workspace，分类标签只在部分版本提供；无终端用户设置，当时两个发布轨道均为最长15天的逐步推出。SecOps 具体新增字段仅以图片列出，所给文本无法确认完整清单；Owner Type 列表中的 SHARED_DRIVE 未获进一步解释。

[原文](https://workspaceupdates.googleblog.com/2026/03/workspace-audit-logs-new-functionality.html)
