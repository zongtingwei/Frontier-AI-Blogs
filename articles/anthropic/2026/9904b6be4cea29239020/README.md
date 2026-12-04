# Claude Security 以插件形式进入 Claude Code（Beta）

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-07-22

博客介绍 Claude Security 现已作为插件在 Claude Code 中运行，处于 Beta 阶段，覆盖终端、VS Code 扩展和桌面应用。插件会映射仓库、派出代理查找漏洞并由独立代理验证每个发现，还可起草补丁文件供用户自行审阅和应用。用户可扫描整个代码库或提交前的改动，每次扫描计入用量。

### 用途

说明如何在 Claude Code 中通过 /plugin 安装 claude-security 并用 /claude-security 运行扫描，适合想在提交前检查仓库或改动的开发者参考安装与使用步骤。

### 证据与限制

功能处于 Beta 阶段；博客未给出检出率、误报率或具体漏洞类型的评测数据；补丁需用户自行审阅，扫描结果不能替代安全审计。

[原文](https://claude.com/changelog/claude-security-plugin-beta)
