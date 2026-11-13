---
article_id: ecdbe8dbd39277f4022c
source_content_hash: b4a9882d665cc84a50dae5a344ed208409d1560786fdb782032c8f20cba134b4
generated_at: '2026-11-13T06:54:08+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 09c12158c9fb65
source_anchor: The agent never sees your key because the sandbox only holds a placeholder.
validation: schema, Chinese text, exact source anchor, source version
---

# Claude Managed Agents 新增定时运行与凭据保险库

文章介绍当时进入公开测试的两项功能：scheduled deployments 按 cron 创建新会话执行任务，支持暂停、恢复、归档和手动追加运行；vaults 管理环境变量与凭据，供代理调用需要认证的工具。官方说明沙箱仅持有密钥占位符，真实密钥在网络边界注入获准域名的请求，更新后运行中的会话可在下次调用使用新值。

**阅读价值：**适合了解周期报告、日志监控与定期检索的托管实现方式，以及通过域名限制和集中更新机制接入 CLI 凭据。

**证据与限制：**内容反映发布时的公开测试状态；凭据机制主要适用于通过 HTTP 请求发送密钥的 CLI，客户案例未提供独立安全审计或统一性能评测。

[原文](https://claude.com/resources/articles/whats-new-in-claude-managed-agents)
