# Claude Managed Agents 接入 NVIDIA OpenShell 运行时

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-28

博客介绍，Claude Managed Agents 构建的代理本已在隔离沙箱中运行，NVIDIA OpenShell 现可作为自托管沙箱的运行时，处于公开测试阶段。OpenShell 以 Apache 2.0 许可证开源，在代理之外限制其可使用的工具、文件、网络连接和数据，阻止规则未允许的操作并记录每项决定，便于限制代理行为及事后审查。

### 用途

需要自托管运行时的团队可用外部规则控制代理的资源访问范围，并通过完整决策日志开展安全审查和审计。

### 证据与限制

该集成处于公开测试阶段，博客未提供性能、兼容性安全效果或独立验证结果；文中另披露 NVIDIA 是 Anthropic 的投资者。

[原文](https://claude.com/changelog/managed-agents-nvidia-openshell)
