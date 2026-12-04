---
article_id: 6156d691f052b4f60318
source_content_hash: 4441a4b1d8c8b35f60157dab3ca159ef68414b14631e16460ab76952dbad2a5c
generated_at: '2026-12-04T12:16:40+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 4441a4b1d8c8b35f6015
source_anchor: Python SDK 1.0 is a breaking release, so check before
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:40+00:00'
  source_content_hash: 4441a4b1d8c8b35f60157dab3ca159ef68414b14631e16460ab76952dbad2a5c
  reading_scope: full_text
---

# Python SDK 1.0 发布不兼容变更

博客介绍，Python SDK 1.0 为不兼容版本，要求 Python 3.10 及以上，将 HTTP 层由 httpx 转至维护中的 API 兼容分支 httpx2，并移除旧 Text Completions API、Messages 方法的 temperature、top_p、top_k 参数及工具运行器的客户端 compaction_control。基于 httpx 的 OTel、Sentry、respx 等追踪或模拟工具需在启动时调用 httpx2.alias_httpx()，否则会在无报错提示下看不到 SDK 流量；异步客户端的 with_raw_response 结果需 await response.parse()，AnthropicBedrock 未配置 AWS 区域时会报错，不再默认 us-east-1。

**阅读价值：**可作为升级检查清单，重点处理解释器版本、采样参数、可观测性、异步响应解析和 Bedrock 区域配置。

**证据与限制：**文章仅列出变更并指向迁移指南，未提供完整迁移代码、兼容性测试或性能数据，升级前仍需核对依赖并测试。

[原文](https://claude.com/changelog/python-sdk-1-0)
