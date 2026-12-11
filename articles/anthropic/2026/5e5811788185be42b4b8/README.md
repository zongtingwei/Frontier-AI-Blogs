# Claude Managed Agents 自定义工具支持 auto 权限模式

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-09

博客当时介绍，自定义工具可将 permission_policy 设为 {"type": "auto"}，由服务器逐次检查调用：安全则允许，高风险则拒绝，无法判断时要求用户确认。应用仍负责执行工具，须先检查 agent.custom_tool_use 事件的 evaluated_permission，并分别按 allow、ask、deny 执行、请求批准或跳过。最新版 SDK 的工具运行器和环境工作器会代为检查。

### 用途

帮助开发者为自定义工具加入按调用风险分流的权限控制，同时保留应用侧执行与审批逻辑。

### 证据与限制

该模式当时在 Claude API、AWS 上的 Claude Platform 及 Google Cloud 上由 Anthropic 管理的 Claude Models 中处于 beta；旧版 SDK 可能执行被拒绝的调用，需先升级，自定义工具默认仍为 always_allow。

[原文](https://claude.com/changelog/auto-mode-for-custom-tools)
