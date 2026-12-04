---
article_id: b8642ee40317de8f166a
source_content_hash: 8f6babdfd1c39969b8779bd7a17e34d6383522cc9dc1d30ac5feec405f04a9ff
generated_at: '2026-12-04T12:16:46+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 8f6babdfd1c39969b877
source_anchor: In beta, admins can now manage Claude Desktop on third-party clouds
  from the Enterprise Admin Console
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:46+00:00'
  source_content_hash: 8f6babdfd1c39969b8779bd7a17e34d6383522cc9dc1d30ac5feec405f04a9ff
  reading_scope: full_text
---

# Enterprise Admin Console 支持管理第三方云上的 Claude Desktop

博客介绍，当时 beta 版 Enterprise Admin Console 可管理第三方云上的 Claude Desktop，无需推送 MDM 配置文件或运行 bootstrap 服务器；管理员可设置推理方式、MCP 服务器、插件、用户及基于角色的访问。控制台为可选项，原有 MDM 和 bootstrap 方式仍可使用；用户登录后应用获取设置，模型请求继续发往 Amazon Bedrock、Google Cloud 或 Microsoft Foundry 上组织自己的推理 provider。该功能面向已由 Anthropic 完成部署配置的组织，需先联系其代表，再登录管理设置页面。

**阅读价值：**适合在第三方云部署中集中下发桌面端配置和权限，同时保留原有设备管理与启动方式。

**证据与限制：**仅限第三方云上的 Claude Desktop 部署，且须由 Anthropic 先配置组织；当时处于 beta，并非取代既有 MDM 方案。

[原文](https://claude.com/changelog/desktop-enterprise-admin-console-beta)
