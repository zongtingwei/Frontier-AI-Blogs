# 构建通过 MCP 接入生产系统的 Agent：三种连接方式与设计模式

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-22

博客介绍连接 Agent 与外部系统的三种方式：直接 API 调用、CLI 和 MCP，并说明为何生产级云端 Agent 倾向采用 MCP 作为公共协议层。官方给出 MCP 服务器设计模式（远程服务器、按意图而非端点分组工具、大规模接口用代码编排、MCP Apps 交互界面、Elicitation、基于 CIMD 的标准化认证与 Vaults 凭据管理），以及客户端上下文优化模式如 tool search 和 programmatic tool calling，还介绍将 MCP 服务器与 skills 打包为 plugin 的组合方式。

### 用途

为需要将自有系统接入 AI Agent 的开发者提供集成方式选型依据和具体服务器、客户端设计模式，可作为构建生产级 MCP 集成的参考清单。

### 证据与限制

内容为 Anthropic 官方基于自身生态（Claude 产品、Claude 目录、SDK 数据）的经验总结，下载量与 token 节省数字为官方自报；MCP Apps、URL mode elicitation、skills 交付扩展等部分为正在推进的新特性，客户端支持范围以文中当时说明为准。

[原文](https://claude.com/resources/articles/building-agents-that-reach-production-systems-with-mcp)
