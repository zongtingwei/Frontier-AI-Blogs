# Anthropic API 控制台推出工作区管理

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-09-10

文章介绍 Anthropic API Console 当时推出的 Workspaces，在组织与单个 API 密钥之间增加管理层，方便区分开发、预发布、生产环境及不同项目。工作区可归组密钥、用量和设置，分配用户权限，设置月度支出及速率限制，并按工作区查看成本；各工作区的速率配置仍须服从组织整体额度。

### 用途

为多项目 Claude 部署的预算划分、权限管理和用量归集提供具体设计参考。

### 证据与限制

这是历史功能介绍；未提供权限矩阵、限额执行细节或部署隔离强度，不能据此推断完整安全边界。

[原文](https://claude.com/resources/articles/workspaces)
