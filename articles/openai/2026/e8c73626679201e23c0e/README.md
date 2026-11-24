# 用 Codex Security 将安全审查融入 SDLC

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-23

博客介绍将代理化安全审查整合进软件开发周期的四项原则：为代理提供威胁模型等系统上下文、把审查嵌入开发流程、明确审查范围与报告阈值、使发现可核查。文中说明如何用威胁模型、SECURITY.md 和知识库为审查提供上下文，并给出在 GitHub Cloud、Codex Desktop 与 CLI 中运行安全审查的配置示例，包括路径阈值覆盖、monorepo 扫描和 Dependabot 告警验证，还提供 GitHub Actions 工作流配置。

### 用途

帮助安全团队和开发者配置 Codex Security 的自动/手动审查阈值、路径覆盖与 CI 集成；示例命令与工作流文件可直接用于本地 diff 扫描、monorepo 组件评估和依赖变更扫描的参考。

### 证据与限制

内容为 OpenAI 官方产品介绍与操作指南，属于最佳实践建议而非实测效果数据；文中 Superset、Backstage 等为示例场景，未提供漏洞检出率或误报率的量化验证；具体功能和默认阈值以产品当前文档为准。

[原文](https://developers.openai.com/blog/building-security-review-into-your-sdlc-with-codex-security)
