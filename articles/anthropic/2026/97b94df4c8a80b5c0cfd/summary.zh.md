---
article_id: 97b94df4c8a80b5c0cfd
source_content_hash: 3f826aba919fbac08711bc8e2da0ca2b0b04b3804da5980ab65e6c4b13af44ff
generated_at: '2026-12-04T12:18:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3f826aba919fbac08711
source_anchor: stop working when you leave the organization or the service account
  is archived
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T12:18:14+00:00'
  source_content_hash: 3f826aba919fbac08711bc8e2da0ca2b0b04b3804da5980ab65e6c4b13af44ff
  reading_scope: full_text
---

# Claude Console 新增个人密钥与服务账户密钥

博客介绍 Claude Console 当时新增个人密钥和服务账户密钥。两种密钥以对应账户身份和权限运行，在用户离开组织或服务账户被归档时自动失效，便于管理员按账户追踪用量。密钥可限定单个工作区，也可用于管理端点并跨账户可及的所有工作区。

**阅读价值：**帮助开发者和管理员了解新密钥类型的权限机制与失效规则，便于在个人使用和服务账户场景中选择合适的密钥，并按账户审计用量。

**证据与限制：**仅为更新公告，内容简短；工作区 API 密钥仍作为遗留选项支持，未说明具体配额、计费或安全策略细节。

[原文](https://claude.com/changelog/console-personal-and-service-account-keys)
