# Claude Code 可拒绝权限请求并继续无人值守运行

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-06

博客介绍，将 `permissions.denyInsteadOfPrompting` 设为 `true` 后，原本会等待用户确认的权限工具调用会被拒绝，当前轮次继续执行；与 auto mode 配合时，任何仍需提示的调用都会被拒绝，避免无人值守会话停在权限提示处。该功能从 Claude Code 2.1.319 起支持终端、`-p` 运行、VS Code 扩展、本地桌面会话、subagents 和 agent teams，可由用户设置或组织通过 managed settings 设置，仓库不能代为设置。它还会移除 Claude 的提问和计划工具，因此需要 Claude 主动询问时应保持关闭。

### 用途

适合为无人值守自动化配置“拒绝并继续”的权限策略，避免长任务因等待人工确认而中断，同时明确个人与组织的配置边界。

### 证据与限制

该设置会拒绝原本需要提示的调用，并禁用提问和计划工具，不适合依赖交互澄清或计划确认的流程；需要 Claude Code 2.1.319 或更高版本，且不能由仓库配置。

[原文](https://claude.com/changelog/claude-code-deny-instead-of-prompting)
