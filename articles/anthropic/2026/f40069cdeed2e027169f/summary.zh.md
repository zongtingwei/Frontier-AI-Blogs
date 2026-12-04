---
article_id: f40069cdeed2e027169f
source_content_hash: 435e84fffa5acb07232d65098335006c52a6af2631f0eb7df4e40b58ae6f99fb
generated_at: '2026-12-04T12:16:42+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 435e84fffa5acb07232d
source_anchor: You can now decide what a Claude Managed Agents agent reads on the
  web
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:41+00:00'
  source_content_hash: 435e84fffa5acb07232d65098335006c52a6af2631f0eb7df4e40b58ae6f99fb
  reading_scope: full_text
---

# Claude Managed Agents 支持限制网页域名

博客介绍，可通过 `web_search` 和 `web_fetch` 工具的 `allowed_domains` 或 `blocked_domains` 控制代理读取的网站。自托管沙盒会话还可挂载记忆存储，由 Python、TypeScript 和 Go worker 下载并同步变更；Console 会话查看器则提供时间轴缩略图、按模型请求分组的记录，以及成本、原始事件、工具统计和线程活动检查面板。

**阅读价值：**用于限定代理的网页访问范围、维护沙盒记忆，并排查会话耗时、费用和工具调用。

**证据与限制：**域名控制仅涉及所述网页工具；记忆存储功能限定于自托管沙盒会话。

[原文](https://claude.com/changelog/managed-agents-web-domains)
