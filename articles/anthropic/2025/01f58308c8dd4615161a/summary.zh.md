---
article_id: 01f58308c8dd4615161a
source_content_hash: 23bb13e2d82e0e435dd5ef4eacf65c35dbe8383350c4543fb38f3ddf53b1e265
generated_at: '2026-12-13T12:36:49+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 23bb13e2d82e0e435dd5
source_anchor: is an open standard that defines how LLMs communicate with external
  systems
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:36:49+00:00'
  source_content_hash: 23bb13e2d82e0e435dd5ef4eacf65c35dbe8383350c4543fb38f3ddf53b1e265
  reading_scope: full_text
---

# Model Context Protocol（MCP）介绍：连接 AI 与外部工具的开放标准

博客介绍 Model Context Protocol（MCP），一个定义 LLM 与外部系统通信方式的开放标准，类比 USB-C 的通用接口。MCP 由 Anthropic 的 David Soria Parra 和 Justin Spahr-Summers 设计，基于 Language Server Protocol，于 2024 年 11 月开源。它采用客户端—服务器双向架构：AI 应用实现 MCP Client，应用和数据库提供 MCP Server，从而免去每个应用所需的定制集成。文中还列出 Claude 中的 Connectors 实例，如 Canva、Notion、Linear、Figma、Stripe、Sentry 等。

**阅读价值：**可用于快速理解 MCP 的定位、工作方式与适用人群；开发者可据此了解用 TypeScript 或 Python 构建自定义 MCP Server 的路径，普通用户可了解如何在 Claude 中配置 Connectors 连接常用工具。

**证据与限制：**本文为 Anthropic 官方介绍页，属于概念与生态说明，不含技术规范细节或性能评测；所列 Connectors 和生态描述反映博客发布时情况，具体可用集成以官方文档为准。

[原文](https://claude.com/resources/articles/what-is-model-context-protocol)
