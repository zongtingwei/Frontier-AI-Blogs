# 使用 Claude Agent SDK 构建智能体

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-09-29

文章介绍将 Claude Code SDK 更名为 Claude Agent SDK，核心思路是让智能体使用终端、文件系统和工具，在计算机环境中完成编码及其他数字工作。作者以邮件助手为例，组织出“收集上下文、执行动作、验证结果、重复迭代”的流程，涵盖按需检索、子智能体、上下文压缩、脚本与 MCP 集成。验证部分建议结合明确规则、视觉反馈和代表性评测，并指出语言模型评审的可靠性及延迟存在局限。

### 用途

为邮件、研究或业务助手提供具体的架构检查框架，帮助开发者围绕失败案例补齐检索信息、执行工具和结果验证机制。

### 证据与限制

内容主要是团队部署经验与设计示例，没有提供跨任务的量化可靠性证据；文中搜索策略和验证方式的取舍仍需结合实际任务评估。

[原文](https://claude.com/resources/articles/building-agents-with-the-claude-agent-sdk)
