# Claude Platform 推出关联计费（Linked Billing）测试版

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-17

博客介绍 Claude Platform 推出的关联计费 beta 功能：第三方平台（如编码代理和工作流自动化工具）的客户无需共享 API key，可将 Claude API 用量直接计费到自己关联的 Claude Platform 组织。客户可按平台设置月度消费上限、随时取消关联，平台可在 Console 或通过 Usage and Cost Analytics API（beta）查看各客户的请求量、token 用量和所用模型。当时支持的平台包括 Asana、Linear、Ramp、Railway、Warp、Tines 等。

### 用途

了解第三方平台集成 Claude 时免共享 API key 的计费方案细节，包括开通方式（在 Console 创建应用并按文档接入）、按请求选择付费方、客户审批与消费限制等，可用于评估企业集成安全性与计费架构设计。

### 证据与限制

功能为 beta 版，博客内容反映发布当时情况，后续可能有变化。请求在平台组织内运行，客户组织设置（如 IP 允许列表、加密密钥、数据保留策略）不适用。文中平台方评论为自述，非独立验证。

[原文](https://claude.com/resources/articles/linked-billing-on-claude-platform)
