# Claude Code 桌面端改版：面向并行代理的工作区

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-14

文章介绍 Claude Code 桌面端面向多任务并行的改版，通过侧栏集中管理不同仓库的会话，支持筛选、分组及关联 PR 合并或关闭后的自动归档。新版整合终端、文件编辑器、差异查看和 HTML、PDF 预览，并支持拖放布局；分支聊天读取主线程上下文但不回写，另提供 CLI 插件一致支持、Mac 与 Linux 的 SSH 支持及多种信息显示模式。

### 用途

适合需要同时推进重构、修复和测试任务的开发者，用于了解如何集中检查会话状态、审阅差异，并减少切换编辑工具的操作。

### 证据与限制

文章描述的是当时的产品功能与设计目标，没有提供并行吞吐量、性能提升幅度或可靠性测试数据；多会话管理本身不等于自动保证各项修改正确。

[原文](https://claude.com/resources/articles/claude-code-desktop-redesign)
