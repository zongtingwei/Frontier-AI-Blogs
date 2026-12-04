---
article_id: f86c1b16bcaf59354d72
source_content_hash: ab2f74abe3443b1f086841e23fd263d02e33bea6824bfb3424c638c172d5d29f
generated_at: '2026-12-04T12:16:44+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: ab2f74abe3443b1f0868
source_anchor: With the `auto` permission policy, the server evaluates each agent
  or MCP tool call
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:43+00:00'
  source_content_hash: ab2f74abe3443b1f086841e23fd263d02e33bea6824bfb3424c638c172d5d29f
  reading_scope: full_text
---

# Claude Managed Agents 支持自动权限策略

博客介绍，当时 `auto` 权限策略可让 Claude Managed Agents 继续处理常规工作，并在服务器无法决定时暂停；服务器会评估每次 agent 或 MCP 工具调用，选择执行、拒绝或等待用户批准，工具使用事件也会报告评估结果。`ant` CLI 1.32.0 版新增 `ant beta:sessions connect`，可实时跟随会话、发送消息并允许或拒绝等待中的工具调用；传入 `--web` 可在本地打开 Console 会话查看器。

**阅读价值：**适合减少常规工具调用的人工干预，同时保留服务器不确定时的审批入口和终端实时接管能力。

**证据与限制：**自动策略并非一律放行，服务器可拒绝或暂停调用；会话连接命令处于 beta，且博客未提供权限判断准确性评测。

[原文](https://claude.com/changelog/managed-agents-auto-permission-policy)
