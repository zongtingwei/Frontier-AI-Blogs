# Claude Fable 5 使用指南：发现与澄清你的未知事项

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-07-06

博客介绍作者在 Claude Code 中使用 Claude Fable 模型的工作方法，核心观点是模型产出质量的瓶颈在于用户澄清未知事项的能力。作者将未知分为四类（known knowns、known unknowns、unknown knowns、unknown unknowns），并给出实施前（盲点扫描、头脑风暴与原型、访谈、参考代码、实施计划）、实施中（implementation notes 记录偏离决策）和实施后（pitch 文档、测验）三阶段的模式与示例提示词。文中以用 Claude Code 端到端剪辑 Fable 发布视频为例说明流程。

### 用途

提供一套可在智能体编程中直接套用的提示词模式与示例，用于在写代码前发现盲点、通过原型明确偏好、用参考代码代替难以言述的需求，并通过实施笔记和测验掌握模型改动细节。

### 证据与限制

内容为作者个人工作流程与经验总结，出自 Anthropic 官方博客，效果因项目、代码库和用户经验而异；文中不包含对照实验或量化评测数据。

[原文](https://claude.com/resources/articles/a-field-guide-to-claude-fable-finding-your-unknowns)
