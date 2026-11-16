# Firecrawl 用 Claude Tag 将 Slack 线程中的 AI 协作案例介绍

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

案例研究介绍网页抓取服务 Firecrawl（约40至45人团队）如何在 Slack 中使用 Anthropic 的 Claude Tag，将原本仅个人可见的 AI 会话变成团队可查看和介入的线程协作。博客报告，自6月底至11月5日，团队通过 Claude Tag 审查合并了 620 个由 Claude 开启的 773 个 pull request（约80%），单次从截图到测试通过的 PR 仅需约9分半。典型流程包括布局 bug 修复、支持工具改进以及前端误判后转向后端沙盒路径的九行代码修复。

### 用途

展示多人在同一 Slack 线程中共同引导 AI 修复 bug、提交和迭代 pull request 的具体工作流，可作为团队将 AI 会话纳入交接流程、按频道配置共享指令和工具权限的参考。

### 证据与限制

数据来自 Firecrawl 自报的单一客户案例，合并率与耗时由公司官方报告，未经独立验证；博客未披露任务难度分布和人工审查工作量，也未说明这些结论是否适用于其他团队。

[原文](https://claude.com/customers/firecrawl)
