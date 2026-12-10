---
article_id: 2f3090a79df6b8bdad14
source_content_hash: 4d6fcf8ca4f882825575d15e49dd76a6a15a3e267044eb66a39df11ff8cab093
generated_at: '2026-12-10T07:39:41+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 4d6fcf8ca4f882825575
source_anchor: Claude can now keep working while it waits for tools, instead
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-10T07:39:41+00:00'
  source_content_hash: 4d6fcf8ca4f882825575d15e49dd76a6a15a3e267044eb66a39df11ff8cab093
  reading_scope: full_text
---

# Claude Messages API 支持异步工具

Claude 当时可在等待工具时继续工作，应用可将自定义工具结果标记为 `"status": "running"`，再在后续消息中发送最终结果；把 `wait_20261101` 加入 `tools` 后，Claude 在无其他工作可做的时也可等待。异步工具在 Messages API 正式可用，在 Claude Managed Agents 公开测试，支持 Claude Opus 4.8 及更新模型，但不支持批处理请求，也不向部分组织和平台开放。

**阅读价值：**开发者可将耗时工具调用与后续结果解耦，减少每次调用都中断代理工作的限制，并设计等待与继续执行的流程。

**证据与限制：**应用需自行实现 running 状态和稍后提交最终结果；正式可用与公开测试范围不同，并受模型、批处理、组织及平台限制。

[原文](https://claude.com/changelog/async-tools-keep-claude-working)
