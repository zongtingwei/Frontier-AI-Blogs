# Agents SDK 新进展：原生沙箱与长任务执行基础设施

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-15

文章介绍 Agents SDK 的模型原生执行框架与沙箱支持，整合可配置记忆、文件工具、MCP、skills 和 AGENTS.md 等机制，支持代理跨文件与工具完成长任务。Manifest 用于统一描述输入、输出和存储挂载，状态外置配合快照恢复支持容器失效后续跑；新能力当时首先面向 Python 发布，TypeScript、code mode 和子代理能力仍列为后续计划。

### 用途

为构建文件处理、代码执行和长时间运行的代理提供架构参考，尤其适合评估沙箱可移植性、凭据隔离及故障恢复设计。

### 证据与限制

隔离执行环境有助于降低风险，但正文仍要求假设存在提示注入和数据外泄攻击；文章未给出可靠性或性能的量化验证，未来计划也不能视为已发布能力。

[原文](https://openai.com/index/the-next-evolution-of-the-agents-sdk)
