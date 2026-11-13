# 超越权限弹窗：提升Claude Code的安全性与自主性

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-10-08

文章介绍以预先设定的沙箱边界减少Claude Code逐次授权，核心是同时限制文件系统访问和网络连接。其描述的本地bash沙箱利用操作系统机制约束命令及子进程，并通过代理限制域名；云端会话则使用隔离环境和git代理，让敏感凭据留在沙箱外，由代理核验作用域及分支后完成认证。

### 用途

为设计编程智能体权限边界提供参考，尤其解释了文件隔离、网络限制与凭据代理各自承担的防护职责。

### 证据与限制

原文存在占位链接和编辑残留，不能据此确认实现完整性；未提供独立安全测试，关于完全隔离提示注入的表述不应视为无条件安全保证。

[原文](https://claude.com/resources/articles/beyond-permission-prompts-making-claude-code-more-secure-and-autonomous)
