# Claude Enterprise 支持客户管理加密密钥

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-15

博客介绍，符合条件的 Claude Enterprise 组织当时可用自己云账户中的密钥，加密聊天、项目和文件等特定新增 Claude 静态数据，而不再使用 Anthropic 管理的密钥；密钥可撤销，具体覆盖范围见 CMEK 文档。CMEK 已在 claude.ai 和终端中的 Claude Code 正式可用，需向 Anthropic 客户团队申请访问，启用后由 Owner 或 Primary Owner 连接密钥。

### 用途

适合评估企业自持密钥、撤销能力及静态数据加密的部署流程。

### 证据与限制

仅适用于符合条件的组织和特定新数据，只有 Anthropic 启用 CMEK 并连接密钥后存储的内容才用该密钥加密；撤销影响须查阅 CMEK 文档。

[原文](https://claude.com/changelog/customer-managed-keys-claude-enterprise)
