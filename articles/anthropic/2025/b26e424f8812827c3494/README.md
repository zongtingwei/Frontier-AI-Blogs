# Claude Code 进阶定制：配置 Hooks

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-12-11

文章介绍当时 Claude Code 的八类 Hook 事件，说明如何在工具执行前后、会话启动、上下文压缩及响应结束等节点接入自定义逻辑。教程涵盖 JSON 配置、匹配器、标准输入输出、退出码与日志调试，并用自动格式化、操作拦截和动态上下文注入展示用途；同时强调 Hook 以用户权限执行命令，需要检查输入和配置。

### 用途

可用于梳理编码工作流中的重复步骤，设计自动格式化、项目规则检查及会话上下文加载机制。

### 证据与限制

配置字段、事件数量和行为属于文章发布时的说明；示例未在本文之外验证，不能据此保证适用于其他版本。Hook 的执行权限与脚本安全性需要单独评估。

[原文](https://claude.com/resources/articles/how-to-configure-hooks)
