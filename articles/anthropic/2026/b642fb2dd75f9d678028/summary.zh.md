---
article_id: b642fb2dd75f9d678028
source_content_hash: 428f4e9c3f4446d4391875332728be93a1271463286c2c39bf32d70ce68a292c
generated_at: '2026-12-04T12:16:36+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 428f4e9c3f4446d43918
source_anchor: OpenTelemetry export is in beta and sends traces to any platform
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:36+00:00'
  source_content_hash: 428f4e9c3f4446d4391875332728be93a1271463286c2c39bf32d70ce68a292c
  reading_scope: full_text
---

# OpenTelemetry 测试版追踪 API 与代理会话

博客介绍，OpenTelemetry 导出当时处于测试版，可将 Messages API 请求和 Claude Managed Agents 会话的追踪发送到任何接受 OTLP 的平台，与现有系统一起观察。Span 有两个来源：Claude SDK 支持 Python、TypeScript、C#、Go、Java、PHP 和 Ruby 发出 Span；API 自身的 Span 则需在 Claude Console 中添加 OpenTelemetry destination。

**阅读价值：**开发和运维人员可把模型请求及代理执行轨迹接入既有可观测性平台，用于跨系统查看调用链和排查问题。

**证据与限制：**功能当时仅为 beta，接收端必须支持 OTLP；SDK 与 API 自身的 Span 需要分别配置，博客未承诺日志、指标或其他遥测类型的覆盖。

[原文](https://claude.com/changelog/opentelemetry-export-beta)
