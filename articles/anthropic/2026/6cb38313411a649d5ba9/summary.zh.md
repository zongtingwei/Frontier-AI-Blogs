---
article_id: 6cb38313411a649d5ba9
source_content_hash: 40fa6e2a1e03e638b7901e76b1a0d4ecb4d788813592643410b7cf47fa3df762
generated_at: '2026-11-13T06:22:47+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 9a836ad3af45dc
source_anchor: WIF replaces static API keys with short-lived, scoped credentials issued
  at request time.
validation: schema, Chinese text, exact source anchor, source version
---

# 通过工作负载身份联合安全访问 Claude Platform

文章宣布工作负载身份联合（WIF）当时在 Claude Platform 正式推出，支持符合 OIDC 标准的身份提供方及全部 Claude API 端点。平台通过联合规则将外部身份绑定至服务账户，核验令牌声明后签发受账户角色约束的短期访问令牌，并记录交换与请求的审计轨迹。配置可通过控制台或 Admin API 完成，静态 API 密钥可与 WIF 并存，便于逐个工作负载迁移。

**阅读价值：**适合规划 CI、云服务和 Kubernetes 工作负载的无静态密钥认证，理解外部身份、服务账户、最小权限及审计之间的关系。

**证据与限制：**属于当时的功能发布说明，未提供令牌有效期、具体配置细节或安全测试结果；兼容 OIDC 并不替代对联合规则和权限范围的正确配置。

[原文](https://claude.com/resources/articles/workload-identity-federation)
