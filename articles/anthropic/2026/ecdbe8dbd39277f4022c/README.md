# Claude Managed Agents 新增定时运行与凭据保险库

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-09

文章介绍当时进入公开测试的两项功能：scheduled deployments 按 cron 创建新会话执行任务，支持暂停、恢复、归档和手动追加运行；vaults 管理环境变量与凭据，供代理调用需要认证的工具。官方说明沙箱仅持有密钥占位符，真实密钥在网络边界注入获准域名的请求，更新后运行中的会话可在下次调用使用新值。

### 用途

适合了解周期报告、日志监控与定期检索的托管实现方式，以及通过域名限制和集中更新机制接入 CLI 凭据。

### 证据与限制

内容反映发布时的公开测试状态；凭据机制主要适用于通过 HTTP 请求发送密钥的 CLI，客户案例未提供独立安全审计或统一性能评测。

[原文](https://claude.com/resources/articles/whats-new-in-claude-managed-agents)
