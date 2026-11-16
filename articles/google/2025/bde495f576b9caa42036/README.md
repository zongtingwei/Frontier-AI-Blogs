# Interactions API 统一模型与智能体调用接口

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-12-11

博客介绍当时进入公开测试的 Interactions API，以单一 /interactions 端点调用 Gemini 模型和预览版 Deep Research 智能体。它提供可选服务端历史状态管理、消息与思考及工具结果交错的数据结构、长任务后台执行，以及远程 MCP 工具支持。官方称 ADK 和 A2A 已支持该接口，自定义智能体接入及 Vertex AI 支持仍在计划中；标准生产负载当时仍推荐使用持续维护的 generateContent。

### 用途

适合评估研究智能体和复杂工具调用应用的接口设计，尤其是服务端保存会话历史、调试交错事件及避免长任务持续占用客户端连接。

### 证据与限制

公开测试接口可能出现破坏性变更，且仅支持 generateContent 的大部分功能；增加缓存命中从而降低成本只是可能收益，原文未提供成本对比，计划中的能力不能视为已发布。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/interactions-api)
