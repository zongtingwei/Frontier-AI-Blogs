---
article_id: f67cb7a1fa4d9a80f65c
source_content_hash: ddcef71f3c281df3e7764520c6885508f5de3f92ed508aa3b2b8b11f12ae4780
generated_at: '2026-12-13T12:34:25+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ddcef71f3c281df3e776
source_anchor: every inference request routes through a signed WebSocket connection
  to a security server
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:34:25+00:00'
  source_content_hash: ddcef71f3c281df3e7764520c6885508f5de3f92ed508aa3b2b8b11f12ae4780
  reading_scope: full_text
---

# Inference hooks：Claude Enterprise 的内联数据防泄漏功能

博客介绍 Claude Enterprise 推出的 beta 功能 inference hooks：组织合规团队可在提示词和工具调用响应到达 Claude 前进行检查，由自建 DLP 服务器返回允许或阻止的决定，Claude 实时执行。每次推理请求经签名的 WebSocket 连接路由到安全服务器，覆盖聊天、Claude Code、Claude Cowork 等界面，包括 MCP 连接器、skills 和插件的工具调用响应。协议基于 webhook 并有公开 schema，支持 Netskope、Palo Alto Networks、Proofpoint、Zscaler 等现有 DLP 平台，并提供 shadow mode、基于角色的排除、百分比灰度发布等配置。

**阅读价值：**企业安全与合规团队可据此了解如何在组织层面配置单一执行层，将现有 DLP 程序扩展到 Claude 各产品界面，在敏感数据到达模型前拦截；安全厂商可按公开 schema 构建集成。

**证据与限制：**该功能为 Claude Enterprise 客户的 beta 版本，文中引用 Bandwidth 安全副总裁的评价属于厂商与客户自述；实际拦截效果、性能开销和配置细节需查阅官方文档确认。

[原文](https://claude.com/resources/articles/claude-enterprise-inference-hooks)
