# Claude Agent SDK 构建智能体指南

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-09-29

官方介绍将 Claude Code SDK 更名为 Claude Agent SDK，核心设计原则是给智能体一台计算机（终端、文件读写、bash），使其能像程序员一样工作。文章以邮件智能体为例讲解代理循环：收集上下文（agentic search、subagents、compaction）、采取行动（工具、代码生成、MCP 集成）、验证工作（规则、视觉反馈、LLM as judge），并给出测试和改进智能体的建议。

### 用途

开发者可按文中代理循环框架设计自己的智能体：先从 agentic search 入手而非语义搜索、用 subagent 并行且隔离上下文、通过规则和截图反馈实现自我验证，并依据失败案例补充工具和构建评测集。

### 证据与限制

内容为官方最佳实践与示例场景描述，邮件智能体等均为设计示意而非实测结果；效率与可靠性论断属官方经验分享，未附独立评测数据。

[原文](https://claude.com/resources/articles/building-agents-with-the-claude-agent-sdk)
