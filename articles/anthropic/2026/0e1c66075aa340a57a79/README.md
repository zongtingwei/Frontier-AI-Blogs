# Claude Managed Agents 支持定时部署

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-09

博客介绍，定时部署可按 cron 计划运行 Claude Managed Agents 代理，每次触发都会启动新会话并完成任务，无需用户自行构建或托管调度器，可用于夜间数据同步、每周合规扫描或每日摘要。部署可随时暂停、恢复或归档，也能按需触发额外运行，当时处于公开 beta。同次发布还允许 vaults 保存环境变量凭据，供代理使用通过环境变量认证的 CLI、SDK 和其他服务。

### 用途

适合规划周期性代理任务、临时补跑及环境变量凭据的统一配置。

### 证据与限制

定时部署当时为公开 beta；博客未说明 cron 精度、并发、失败重试或凭据权限等限制。

[原文](https://claude.com/changelog/managed-agents-scheduled-deployments)
