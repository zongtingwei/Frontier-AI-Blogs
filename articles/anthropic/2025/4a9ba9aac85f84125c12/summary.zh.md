---
article_id: 4a9ba9aac85f84125c12
source_content_hash: e6b0ef0a63d9d28448990bc8491d599cfd4d650d39006164296b3afb66bb4ade
generated_at: '2026-11-13T07:12:41+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 90796dc59c6bd1
source_anchor: 'Structured outputs can be used two ways: with JSON or tools.'
validation: schema, Chinese text, exact source anchor, source version
---

# Claude 开发者平台推出结构化输出

文章介绍 Claude 结构化输出，通过预先定义 JSON Schema 或工具规格约束响应格式，旨在减少数据解析错误、工具调用失败及重试，适用于数据提取、多智能体通信和复杂搜索。最初公测支持 Sonnet 4.5 与 Opus 4.1；文中后续更新称，2026年2月已在 Claude 开发者平台及 Amazon Bedrock 正式支持 Sonnet 4.5、Opus 4.5 和 Haiku 4.5，并扩展复杂模式支持。

**阅读价值：**可用于理解 JSON 输出与工具参数约束两种接入方式，为依赖稳定数据格式的应用减少格式校验和重试负担提供参考。

**证据与限制：**格式符合模式不等于内容事实正确或工具执行成功；性能不受影响与工作流可靠性的说法来自官方及客户陈述，正文未提供量化测试。支持范围应按文内不同时间的更新理解。

[原文](https://claude.com/resources/articles/structured-outputs-on-the-claude-developer-platform)
