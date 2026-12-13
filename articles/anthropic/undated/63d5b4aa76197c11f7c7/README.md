# Bolt 基于 Claude Agent SDK 构建自主设计系统代理

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

StackBlitz 介绍其 vibe coding 工具 Bolt 基于 Claude Agent SDK 构建的设计系统代理：代理汇总企业的 Storybook、GitHub 仓库、npm 包、Figma tokens 和文档，生成统一的设计系统表示，使用 Claude Opus 4.7 做持续推理。设计系统生成平均约53分钟，之后每次生成符合品牌规范的原型约5分钟，经工程师少量返工即可上线。官方报告超10,000名用户上传了设计系统，Agent SDK 缓存效率约90%。

### 用途

了解企业如何借助 Agent SDK 的 hooks 和自定义子代理构建长时间运行的自主工作流，以及如何让非工程师产出的原型接近生产代码；对基于 Agent SDK 搭建复杂代理的团队有参考价值。

### 证据与限制

数据来自 StackBlitz 与 Anthropic 的客户案例，属企业自报，未经验证；缓存效率与生成时长为官方报告的近似值，实际效果取决于企业设计系统来源的数量与质量。

[原文](https://claude.com/customers/bolt)
