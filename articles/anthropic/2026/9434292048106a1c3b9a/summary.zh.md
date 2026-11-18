---
article_id: 9434292048106a1c3b9a
source_content_hash: 1ef05ed617ea9626cf3b6fefee6a0723e236ab711c37c934288dd649041db5b6
generated_at: '2026-11-18T03:10:35+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1ef05ed617ea9626cf3b
source_anchor: Third-party platforms, such as coding agents and workflow automation
  tools, can let their end customers pay for Claude API usage
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-18T03:10:34+00:00'
  source_content_hash: 1ef05ed617ea9626cf3b6fefee6a0723e236ab711c37c934288dd649041db5b6
  reading_scope: full_text
---

# Claude Platform 推出关联计费（Linked Billing）测试版

博客介绍 Claude Platform 推出的关联计费 beta 功能：第三方平台（如编码代理和工作流自动化工具）的客户无需共享 API key，可将 Claude API 用量直接计费到自己关联的 Claude Platform 组织。客户可按平台设置月度消费上限、随时取消关联，平台可在 Console 或通过 Usage and Cost Analytics API（beta）查看各客户的请求量、token 用量和所用模型。当时支持的平台包括 Asana、Linear、Ramp、Railway、Warp、Tines 等。

**阅读价值：**了解第三方平台集成 Claude 时免共享 API key 的计费方案细节，包括开通方式（在 Console 创建应用并按文档接入）、按请求选择付费方、客户审批与消费限制等，可用于评估企业集成安全性与计费架构设计。

**证据与限制：**功能为 beta 版，博客内容反映发布当时情况，后续可能有变化。请求在平台组织内运行，客户组织设置（如 IP 允许列表、加密密钥、数据保留策略）不适用。文中平台方评论为自述，非独立验证。

[原文](https://claude.com/resources/articles/linked-billing-on-claude-platform)
