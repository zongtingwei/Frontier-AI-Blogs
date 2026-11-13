# Claude Code 在大型代码库中的工作方式与部署实践

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-14

文章总结 Claude Code 在大型单体仓库、遗留系统和多仓库环境中的部署经验：通过读取文件、文本搜索和追踪引用获取现场上下文，无需预建代码索引。建议以精简分层的 CLAUDE.md 为基础，结合 hooks、skills、插件、LSP、MCP 和子代理，并按目录限定任务及测试范围。组织层面应指定配置负责人、建立治理流程，并随模型演进定期清理过时规则。

### 用途

可作为大型研发组织的部署检查清单，帮助区分项目上下文、自动检查、按需知识、符号导航与组织分发各自的职责。

### 证据与限制

建议主要来自官方观察的客户部署，未提供对照评测；默认常规 Git 与目录结构，超大规模目录、特殊版本控制及大型二进制资产需要额外适配。

[原文](https://claude.com/resources/articles/how-claude-code-works-in-large-codebases-best-practices-and-where-to-start)
