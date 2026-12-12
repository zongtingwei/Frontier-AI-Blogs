# Code Mode 支持多家云服务平台

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-23

博客介绍，经 Amazon Bedrock、Google Cloud Agent Platform、Microsoft Foundry 或 Claude Platform on AWS 使用 Claude Code 时，可在终端开启 Code Mode，把相关工具调用合并为一段 JavaScript，适合跨文件重复修改等大量调用任务。需升级到2.1.331或更高版本、核对要求，并以指定环境变量启动。

### 用途

为云端部署的 Claude Code 提供批量工具调用方式，减少多文件重复操作中的分散调用。

### 证据与限制

当时属于实验功能，默认关闭且须主动启用；仅覆盖文中列出的云端接入方式，并要求满足版本和其他运行条件。

[原文](https://claude.com/changelog/code-mode-on-cloud-providers)
