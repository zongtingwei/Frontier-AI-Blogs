# Anthropic 各团队使用 Claude Code 的实践案例

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-07-24

博客介绍 Anthropic 内部多团队的 Claude Code 使用方式：工程团队用于代码库导航、单元测试、代码审查和生产问题调试，如 Security Engineering 团队报告事故排查速度提升 3 倍；Data Infrastructure 团队曾用它诊断 Kubernetes pod 调度失败问题。非技术团队也有应用：法务团队搭建电话分机原型，市场团队用 Figma 插件批量生成广告文案变体，数据科学家在不熟悉 TypeScript 的情况下构建 React 可视化应用。

### 用途

可参考这些具体案例设计自己的 agentic coding 工作流，如通过 CLAUDE.md 与 MCP 整合文档、用 GitHub Actions 自动化 PR 评论、测试驱动开发流程，以及让非工程师用自然语言描述问题来构建工具。

### 证据与限制

内容为 Anthropic 员工自述的内部使用体验与效率数字（如排查提速 3 倍、研究时间减少 80%），无独立验证；基于博客发布时点的产品能力，部分用法和效果可能已变化。

[原文](https://claude.com/resources/articles/how-anthropic-teams-use-claude-code)
