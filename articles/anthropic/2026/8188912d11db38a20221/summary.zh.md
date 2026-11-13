---
article_id: 8188912d11db38a20221
source_content_hash: 9a04002be522b333d822e7c2e921b26306d30f837e1b10dc78f6fd014d866a34
generated_at: '2026-11-13T06:52:42+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ece56581aedb48
source_anchor: Admins authorize a connector once, users inherit access through the
  IdP groups
validation: schema, Chinese text, exact source anchor, source version
---

# 集中管理 MCP 连接器授权

文章介绍企业通过身份提供商集中配置 MCP 连接器：管理员授权后，员工按既有群组和角色继承访问权限，首次登录即可使用，并在 Claude chat、Claude Code 与 Cowork 间保持一致。该机制基于 MCP 开放扩展，支持集中撤权、缩短令牌有效期及强制使用企业身份。文首八月更新称功能已正式发布，并新增 Datadog、Notion 和 Slack 支持。

**阅读价值：**为企业规划连接器接入、员工入离职权限管理及自建 MCP 服务的授权集成提供参考。

**证据与限制：**正文仍保留 Team 和 Enterprise 测试版说明，需与文首后续更新区分；身份提供商及连接器须支持该扩展，文中安全和效率表述未附独立验证。

[原文](https://claude.com/resources/articles/enterprise-managed-auth)
