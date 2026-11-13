---
article_id: e205ffac9d9f156d0028
source_content_hash: 3b5ab00522f039cc9567b0c60a949f148d7ca936958558c85a620e769976d916
generated_at: '2026-11-13T07:06:29+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: b1ac540a7f0c8d
source_anchor: The JSON-RPC protocol between the client and the App Server is fully
  bidirectional.
validation: schema, Chinese text, exact source anchor, source version
---

# 开放 Codex 运行框架：App Server 的架构与构建经验

文章解释 Codex App Server 如何通过双向 JSON-RPC，把共享智能体核心、会话持久化、认证配置和工具执行能力提供给不同客户端。协议以 Item、Turn 和 Thread 描述输出、工作轮次与持久会话，支持流式进度、审批暂停和重连恢复。作者比较本地应用、网页容器及计划中的终端改造，并说明 App Server、MCP、脚本式 CLI 与 SDK 的集成取舍。

**阅读价值：**适合需要嵌入完整 Codex 交互的开发者，帮助设计事件渲染、审批、会话恢复与客户端版本兼容机制。

**证据与限制：**给定文本省略了若干代码载荷和命令示例，不能直接充当完整接入文档；终端客户端改用 App Server 及相关远程工作流在文中仍属计划。

[原文](https://openai.com/index/unlocking-the-codex-harness)
