# Claude Code 云端会话指南：原理、工作流与 GitHub 接入

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-06

博客介绍 Claude Code 云端会话：每个任务在独立 VM 上运行，仓库克隆到新分支，与本地会话在隔离性、并行任务和凭证范围上的差异。作者用一个 Node 示例仓库跑了四个真实会话，三个并行会话在 87 秒内完成（分别修复竞态导致的偶发测试失败、重写过时 API 文档、改写 JSON 日志器），并说明典型适用工作流、GitHub 双重权限配置的常见故障、环境配置与安全实践。

### 用途

可用于判断哪些任务适合交给云端会话（并行小修复、反复重跑测试取证、PR 自动修复、定时任务）、如何用 claude --cloud 写出自包含任务提示并附验证命令，以及排查 GitHub App 安装、SAML/SSO、IP 白名单等接入问题。

### 证据与限制

文中演示数据来自作者自建的小型示例仓库（含模拟的仓库重建步骤），VM 规格约 4 vCPU/16GB RAM/30GB 磁盘；可用性和计时数据基于博客发布时的产品状态，个人 ~/.claude 配置不会同步到云端，且 Zero Data Retention 组织无法使用云端会话。

[原文](https://claude.dev/blog/claude-code-in-the-cloud)
