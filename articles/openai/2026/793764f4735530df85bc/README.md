# 让私有 MCP 服务器可连接而无需公开暴露

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-26

文章介绍 Secure MCP Tunnel：客户在私有环境运行开源客户端，通过出站 HTTPS 长轮询接收 OpenAI 产品的 MCP 请求，再转发到获准的本地服务器，无需开放公网入站。设计支持流式事件、认证及企业代理和证书配置，并用显式目标与访问控制限制连接范围。文中还介绍 Harpoon，将同类机制扩展到注册的 REST 目标，同时约束方法、响应大小和超时等行为。

### 用途

为私有工具接入托管智能体提供架构参考，可重点借鉴出站连接、客户端背压、目标白名单及可检查的本地运行状态。

### 证据与限制

私有服务器无需公开并不意味着数据不出网，请求、响应与事件仍经 OpenAI 托管端点中继；私有授权服务器需另行满足 OAuth 可达性要求，该方案并非通用网络桥。

[原文](https://developers.openai.com/blog/connect-private-mcp-servers-to-openai-products)
