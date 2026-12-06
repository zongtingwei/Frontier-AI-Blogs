---
article_id: e83d3bf14c332da02d7f
source_content_hash: 44305f73747d30098cd578d7c476449f83f38e710e6f3b21d991c74d2e8771fb
generated_at: '2026-12-06T00:35:00+00:00'
language: zh-CN
method: api_reading
generator: authorized logged-in Codex CLI
batch_id: 44305f73747d30098cd5
source_anchor: so an app can keep quick, local tasks on the device and hand off
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-12-06T00:34:59+00:00'
  source_content_hash: 44305f73747d30098cd578d7c476449f83f38e710e6f3b21d991c74d2e8771fb
  reading_scope: full_text
---

# 通过 Apple Foundation Models 框架调用 Claude

博客介绍，一个新的 Swift 包将 Claude 接入 Apple Foundation Models 框架，应用可通过与 Apple 端侧模型相同的 LanguageModelSession API 调用服务端 Claude。应用可将快速本地任务留在设备上，将需要多步推理、代码生成、网页搜索或代码执行的请求交给 Claude；该包当时处于 beta 阶段。

**阅读价值：**为 Swift 应用在统一会话 API 下分配端侧与服务端模型任务提供接入参考。

**证据与限制：**原文列出的适用系统为 iOS 27、iPadOS 27、macOS 27、visionOS 27 和 watchOS 27，未提供接入示例、性能测试或稳定性数据，不能据此确认当前可用状态。

[原文](https://claude.com/changelog/claude-in-apple-foundation-models)
