---
article_id: a77fbeed543590db549a
source_content_hash: 2ffdef7c1379669c94de2860863df957bc78abb11603945ce0145d1727e54fab
generated_at: '2026-11-13T06:54:09+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 09c12158c9fb65
source_anchor: the package handles streaming, tool calls, and structured responses
  back into your SwiftUI view.
validation: schema, Chinese text, exact source anchor, source version
---

# 通过 Foundation Models 框架为 Apple 应用接入 Claude

文章介绍一个支持 Apple Foundation Models 框架的 Swift 包，让应用先用设备端模型完成摘要或提取，再把类型化结果交给 Claude 处理多步推理、代码生成等任务。官方称该包处理流式输出、工具调用和结构化响应，并返回 SwiftUI 界面；文末预告支持将在次日提供，适用于文中列出的 Apple 27 系列操作系统，需 Anthropic API 密钥。

**阅读价值：**提供设备端模型与 Claude 分工的应用架构思路，尤其适合已有 Swift 类型化生成流程、需要扩展复杂任务能力的开发者。

**证据与限制：**这是发布介绍与使用示例，未提供性能、成本或隐私实测；开头称当日发布，文末称次日可用，不能据此认定当日已全面开放或今天仍适用。

[原文](https://claude.com/resources/articles/claude-for-foundation-models)
