# OpenAI 更新 Agents SDK：模型原生 harness 与原生沙箱执行

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-15

OpenAI 官方博客介绍更新后的 Agents SDK，为开发者提供模型原生 harness 和原生沙箱执行，使 agent 能在受控环境中检查文件、运行命令、编辑代码并处理长时任务。harness 包含可配置内存、沙箱感知编排、Codex 类文件系统工具，并集成 MCP、skills、AGENTS.md、shell 与 apply_patch 等原语；沙箱支持自带或内置 Blaxel、Cloudflare、Daytona、E2B、Modal、Runloop、Vercel，并用 Manifest 抽象挂载本地文件及 AWS S3、Google Cloud Storage、Azure Blob Storage、Cloudflare R2 数据。harness 与计算分离可防止凭据进入模型代码执行环境、支持快照与状态恢复，并可多沙箱并行扩展。

### 用途

开发者可了解该 SDK 的架构设计（harness 与沙箱分离）、支持的沙箱与存储集成清单，以及从原型到生产部署时如何为 agent 搭建可移植工作区，用于评估是否采用该 SDK 搭建 agent 基础设施。

### 证据与限制

新 harness 与沙箱能力首发仅支持 Python，TypeScript 支持计划在未来发布；代码模式与子代理等能力仍在开发中。文中客户评价为测试客户自述，实际效果需开发者自行验证；定价按 token 与工具使用计费。

[原文](https://openai.com/index/the-next-evolution-of-the-agents-sdk)
