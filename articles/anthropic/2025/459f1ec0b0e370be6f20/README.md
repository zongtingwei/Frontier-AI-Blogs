# 用 Claude 加快修复软件 Bug：调试方法指南

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-10-28

博客介绍用 Claude 辅助调试的两种方式：通过 Claude.ai 网页粘贴堆栈跟踪、日志做快速错误分析与假设生成；通过 Claude Code 命令行工具自主探索代码库、跨文件追踪问题、提出修复、生成并运行测试，再提交更改和开 PR。文中给出常见提问示例、安装命令，并报告 Ramp 使用 Claude Code 后 30 天产生超 100 万行 AI 建议代码、事故分诊时间减少 80%、工程团队周活跃使用率 50% 的结果。

### 用途

开发者可按文中示例问题直接上手：用 Claude.ai 做第一轮错误模式分析和日志解读，用 Claude Code 处理跨多文件的复杂调查、验证测试与发布流程；文中列出的安装与启动命令可直接复制使用。

### 证据与限制

这是 Anthropic 官方产品介绍，效率收益（如事故分诊时间减少 80%）来自 Ramp 团队自报，非独立验证；“调试时间从小时降到分钟”等表述为博客介绍的说法，实际效果因项目和问题复杂度而异；Claude Code 需 npm 安装并配合 Claude API 或订阅。

[原文](https://claude.com/resources/articles/fix-software-bugs-faster-with-claude)
