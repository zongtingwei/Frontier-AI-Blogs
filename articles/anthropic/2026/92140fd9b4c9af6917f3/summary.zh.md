---
article_id: 92140fd9b4c9af6917f3
source_content_hash: 0d6d043d17d319d4c795db1e3a75f1f0f09c0826395f6639537c3f70855e002c
generated_at: '2026-12-13T12:35:32+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0d6d043d17d319d4c795
source_anchor: Teams tend to converge on three approaches for connecting them to external
  systems
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:35:32+00:00'
  source_content_hash: 0d6d043d17d319d4c795db1e3a75f1f0f09c0826395f6639537c3f70855e002c
  reading_scope: full_text
---

# 构建通过 MCP 接入生产系统的 Agent：三种连接方式与设计模式

博客介绍连接 Agent 与外部系统的三种方式：直接 API 调用、CLI 和 MCP，并说明为何生产级云端 Agent 倾向采用 MCP 作为公共协议层。官方给出 MCP 服务器设计模式（远程服务器、按意图而非端点分组工具、大规模接口用代码编排、MCP Apps 交互界面、Elicitation、基于 CIMD 的标准化认证与 Vaults 凭据管理），以及客户端上下文优化模式如 tool search 和 programmatic tool calling，还介绍将 MCP 服务器与 skills 打包为 plugin 的组合方式。

**阅读价值：**为需要将自有系统接入 AI Agent 的开发者提供集成方式选型依据和具体服务器、客户端设计模式，可作为构建生产级 MCP 集成的参考清单。

**证据与限制：**内容为 Anthropic 官方基于自身生态（Claude 产品、Claude 目录、SDK 数据）的经验总结，下载量与 token 节省数字为官方自报；MCP Apps、URL mode elicitation、skills 交付扩展等部分为正在推进的新特性，客户端支持范围以文中当时说明为准。

[原文](https://claude.com/resources/articles/building-agents-that-reach-production-systems-with-mcp)
