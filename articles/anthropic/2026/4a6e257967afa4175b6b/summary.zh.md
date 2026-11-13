---
article_id: 4a6e257967afa4175b6b
source_content_hash: a6684072d116437d75f8763e12f778e802534aeddd81efce722b1209528ee357
generated_at: '2026-11-13T06:45:01+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: edab1a9abe9eb6
source_anchor: MCP moves from a bidirectional stateful protocol to a request/response
  model.
validation: schema, Chinese text, exact source anchor, source version
---

# Claude 推进对 MCP 2026-07-28 规范的支持

文章介绍 MCP 第五版规范的三项主要变化：核心协议转为无状态请求／响应模式，Apps 与 Tasks 纳入版本化扩展框架，授权机制加强对 OAuth 2.0 和 OIDC 企业部署的适配。文章同时回顾 Claude 的交互式工具界面、企业统一授权、连接器可观测性和私网隧道等能力。新版支持当时正分阶段推进，目标是降低服务器部署、扩容及企业集成的复杂度。

**阅读价值：**便于 MCP 开发者梳理服务器架构、扩展版本与身份认证的迁移方向，并了解连接器监控和私网接入的配套方案。

**证据与限制：**文章属于规范与产品进展概述，没有提供完整迁移步骤、兼容性矩阵或性能测试；各 Claude 产品的支持并非已同步完成，MCP tunnels 当时仍为研究预览。

[原文](https://claude.com/resources/articles/bringing-mcp-2026-07-28-to-claude)
