# 通过 Foundation Models 框架为 Apple 应用接入 Claude

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-08

文章介绍一个支持 Apple Foundation Models 框架的 Swift 包，让应用先用设备端模型完成摘要或提取，再把类型化结果交给 Claude 处理多步推理、代码生成等任务。官方称该包处理流式输出、工具调用和结构化响应，并返回 SwiftUI 界面；文末预告支持将在次日提供，适用于文中列出的 Apple 27 系列操作系统，需 Anthropic API 密钥。

### 用途

提供设备端模型与 Claude 分工的应用架构思路，尤其适合已有 Swift 类型化生成流程、需要扩展复杂任务能力的开发者。

### 证据与限制

这是发布介绍与使用示例，未提供性能、成本或隐私实测；开头称当日发布，文末称次日可用，不能据此认定当日已全面开放或今天仍适用。

[原文](https://claude.com/resources/articles/claude-for-foundation-models)
