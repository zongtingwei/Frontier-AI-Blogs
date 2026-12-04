# Python SDK 1.0 发布不兼容变更

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-20

博客介绍，Python SDK 1.0 为不兼容版本，要求 Python 3.10 及以上，将 HTTP 层由 httpx 转至维护中的 API 兼容分支 httpx2，并移除旧 Text Completions API、Messages 方法的 temperature、top_p、top_k 参数及工具运行器的客户端 compaction_control。基于 httpx 的 OTel、Sentry、respx 等追踪或模拟工具需在启动时调用 httpx2.alias_httpx()，否则会在无报错提示下看不到 SDK 流量；异步客户端的 with_raw_response 结果需 await response.parse()，AnthropicBedrock 未配置 AWS 区域时会报错，不再默认 us-east-1。

### 用途

可作为升级检查清单，重点处理解释器版本、采样参数、可观测性、异步响应解析和 Bedrock 区域配置。

### 证据与限制

文章仅列出变更并指向迁移指南，未提供完整迁移代码、兼容性测试或性能数据，升级前仍需核对依赖并测试。

[原文](https://claude.com/changelog/python-sdk-1-0)
