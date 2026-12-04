---
article_id: 75bc8c8e6aafec8a9e74
source_content_hash: 04db3cb29eea28adf9cbbfcc9058935cc117e28f969aee566c0fdae806db7390
generated_at: '2026-12-04T12:17:06+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 04db3cb29eea28adf9cb
source_anchor: MCP moves from a bidirectional stateful protocol to a request/response
  model
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:06+00:00'
  source_content_hash: 04db3cb29eea28adf9cbbfcc9058935cc117e28f969aee566c0fdae806db7390
  reading_scope: full_text
---

# MCP 第五版规范支持无状态部署与标准化扩展

Model Context Protocol 第五版规范将双向有状态协议改为请求/响应模型，使服务器可部署在 serverless 和 edge 基础设施上。MCP Apps 与 Tasks 纳入版本化扩展框架，可在不改核心协议的情况下增加交互界面和长时间任务；授权则对齐生产环境 OAuth 2.0 与 OIDC，以便连接 Entra、Okta 等企业身份系统。

**阅读价值：**为 MCP 服务器的无状态部署、扩展功能治理和企业身份集成提供明确的协议设计方向。

**证据与限制：**博客仅表示支持正在 Claude 产品中逐步推出，未给出各产品完成时间、迁移兼容性说明或性能验证结果。

[原文](https://claude.com/changelog/mcp-2026-07-28)
