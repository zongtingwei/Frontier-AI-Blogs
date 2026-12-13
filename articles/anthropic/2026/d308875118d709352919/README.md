# Claude Code 指令引导指南：CLAUDE.md、规则、技能、子代理与 hooks 的选择

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-18

博客介绍 Claude Code 定制行为的七种方法：CLAUDE.md 文件、规则、技能、子代理、hooks、输出样式和追加系统提示。文中以表格比较各方法在加载时机、压缩行为、上下文成本和适用场景上的差异，并给出常见误用示例，如把必须可靠执行的规则写进 CLAUDE.md 应改用 hooks，长流程应放入 skills，仅作用于特定路径的规则应加 paths 作用域。

### 用途

帮助开发者根据加载时机、上下文成本和执行权威性为各类指令选择合适载体，例如根目录 CLAUDE.md 建议控制在 200 行内，确定性自动化用 hooks，流程性内容用 skills，需要隔离的旁路任务用子代理。

### 证据与限制

内容为 Anthropic 官方使用指南，属于产品使用建议而非实验评测；具体行为可能随 Claude Code 版本更新变化。

[原文](https://claude.com/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more)
