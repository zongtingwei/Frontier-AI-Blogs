---
article_id: 9b15778f8aea146b3dfe
source_content_hash: 75e58ce4f7cb83d6a93a8065580430b46964fab48bcdbd9ac1ac1a24d752788b
generated_at: '2026-11-13T07:12:37+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: f34ede57dc4465
source_anchor: agents can load only the tools they need and process data in the execution
  environment
validation: schema, Chinese text, exact source anchor, source version
---

# 结合 MCP 与代码执行，构建更高效的智能体

文章提出将 MCP 工具呈现为代码 API，让智能体按需读取接口，并在执行环境中完成数据过滤、循环和跨工具传递，减少工具定义及中间结果占用上下文。文中示例将 token 使用量从 15 万降至 2 千，并介绍敏感信息令牌化、文件状态持久化和代码复用；同时指出运行生成代码需要沙箱、资源限制与监控。

**阅读价值：**适合设计连接大量工具或处理大数据结果的智能体，可借鉴按需发现工具、执行端聚合和限制返回内容的实现思路。

**证据与限制：**98.7% 的降幅来自文中示例，不能视为所有任务的通用收益；隐私保护依赖具体执行与数据流控制，安全运行环境也会增加运维成本。

[原文](https://www.anthropic.com/research/code-execution-with-mcp)
