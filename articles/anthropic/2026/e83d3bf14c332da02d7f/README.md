# 通过 Apple Foundation Models 框架调用 Claude

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-09

博客介绍，一个新的 Swift 包将 Claude 接入 Apple Foundation Models 框架，应用可通过与 Apple 端侧模型相同的 LanguageModelSession API 调用服务端 Claude。应用可将快速本地任务留在设备上，将需要多步推理、代码生成、网页搜索或代码执行的请求交给 Claude；该包当时处于 beta 阶段。

### 用途

为 Swift 应用在统一会话 API 下分配端侧与服务端模型任务提供接入参考。

### 证据与限制

原文列出的适用系统为 iOS 27、iPadOS 27、macOS 27、visionOS 27 和 watchOS 27，未提供接入示例、性能测试或稳定性数据，不能据此确认当前可用状态。

[原文](https://claude.com/changelog/claude-in-apple-foundation-models)
