# Inference hooks：Claude Enterprise 的内联数据防泄漏机制

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-05

文章介绍当时面向 Claude Enterprise 客户测试开放的 inference hooks，可在提示词及工具返回内容进入模型前，由企业安全服务器决定放行或阻断。请求通过签名 WebSocket 连接送检，组织级配置覆盖聊天、Claude Code、Cowork，以及经 MCP、skills 和插件返回的工具内容。部署选项包括仅观察的影子模式、角色排除、按比例启用，以及超时和失败策略设置。

### 用途

为企业把现有 DLP 检查接入模型调用流程提供架构参考，并说明如何通过分阶段启用与失败策略控制部署过程。

### 证据与限制

文章描述的是当时的测试版功能，未提供拦截准确率、漏检率或延迟数据；实际策略判断由企业安全服务器承担，不能据此认定敏感信息泄漏已被完全消除。

[原文](https://claude.com/resources/articles/claude-enterprise-inference-hooks)
