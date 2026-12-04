---
article_id: 0e1c66075aa340a57a79
source_content_hash: c66e8a0d5ccb6607b3e8caa4741e7da760e512cbcefda2cfe232dfff269fd0fd
generated_at: '2026-12-04T12:17:27+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: c66e8a0d5ccb6607b3e8
source_anchor: Each time it fires, the agent starts a new session
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:26+00:00'
  source_content_hash: c66e8a0d5ccb6607b3e8caa4741e7da760e512cbcefda2cfe232dfff269fd0fd
  reading_scope: full_text
---

# Claude Managed Agents 支持定时部署

博客介绍，定时部署可按 cron 计划运行 Claude Managed Agents 代理，每次触发都会启动新会话并完成任务，无需用户自行构建或托管调度器，可用于夜间数据同步、每周合规扫描或每日摘要。部署可随时暂停、恢复或归档，也能按需触发额外运行，当时处于公开 beta。同次发布还允许 vaults 保存环境变量凭据，供代理使用通过环境变量认证的 CLI、SDK 和其他服务。

**阅读价值：**适合规划周期性代理任务、临时补跑及环境变量凭据的统一配置。

**证据与限制：**定时部署当时为公开 beta；博客未说明 cron 精度、并发、失败重试或凭据权限等限制。

[原文](https://claude.com/changelog/managed-agents-scheduled-deployments)
