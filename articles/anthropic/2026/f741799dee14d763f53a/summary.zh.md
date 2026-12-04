---
article_id: f741799dee14d763f53a
source_content_hash: 37c272e1a7fad3426b600be0267ba8996c29ab2b756d9b78c5bff386603364b6
generated_at: '2026-12-04T12:17:29+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 37c272e1a7fad3426b60
source_anchor: The Claude apps gateway is now available as a self-hosted control plane
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:28+00:00'
  source_content_hash: 37c272e1a7fad3426b600be0267ba8996c29ab2b756d9b78c5bff386603364b6
  reading_scope: full_text
---

# Claude apps gateway 提供自托管 Claude Code 云部署控制面

博客介绍，Claude apps gateway 当时作为自托管控制面，用于在 Amazon Bedrock、Google Cloud 或 Microsoft Foundry 上运行 Claude Code，提供企业 SSO 登录、集中执行策略、基于角色的访问和按用户成本归因。它替代逐开发者云凭证、向每台笔记本推送设置及独立费用工具；网关以 Linux 上单个无状态容器运行并依赖 PostgreSQL，开发者入职和离职分别通过在身份提供商中添加或移除用户完成。

**阅读价值：**可用于集中管理多云 Claude Code 部署的身份、权限、策略和成本归属，并简化开发者加入与退出流程。

**证据与限制：**需要自行托管 Linux 容器和 PostgreSQL，博客仅列出三种云平台；未提供安全、可靠性或成本节省的独立验证。

[原文](https://claude.com/changelog/claude-apps-gateway)
