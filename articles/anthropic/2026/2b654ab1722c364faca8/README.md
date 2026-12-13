# Claude Code 工具设计方法：从模型视角出发

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-10

Anthropic 的 Claude Code 团队以模型自身能力为出发点设计代理工具，通过 AskUserQuestion、TodoWrite 到 Task、Grep 与 Agent Skills 等案例说明工具的添加、替换与移除逻辑。博客指出随着模型（如 Opus 4.5）能力增强，早期帮助模型的工具可能转为限制，需持续重新评估；并介绍了渐进式披露和用 Claude Code Guide 子代理在独立上下文中检索文档、保持主代理上下文整洁的做法。

### 用途

为构建代理的开发者提供具体的工具设计决策经验：何时应提供单个通用工具而非多个专用工具、如何通过阅读模型输出迭代工具、如何用渐进式披露在不增加工具的情况下扩展能力，并警示需随模型升级重新审视旧工具假设。

### 证据与限制

内容为 Anthropic 团队基于 Claude Code 开发过程的经验总结，工具效果（如 Claude 倾向于调用该工具、输出质量良好）为团队自报观察，无独立评测数据；作者也承认 Claude Code Guide 方案仍有不足，如询问配置问题时 Claude 仍可能混淆。

[原文](https://claude.dev/blog/seeing-like-an-agent)
