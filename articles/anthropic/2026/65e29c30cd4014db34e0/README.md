# Warp 基于 Claude 构建自我改进 agent 的技能循环模式

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-26

博客介绍 Warp 如何解决 agent 会话结束后用户反馈丢失的问题：用基于 Agent Skills 的自我改进循环。该模式由一个承载领域知识的内层基础技能、外层按计划运行的 improver 观察技能以及其间的人类反馈组成；improver 技能将累积反馈整理成对基础技能的最小文件编辑，通过正常 PR 评审流程合并后供下次运行继承。Warp 已将该模式应用于开源仓库的规格撰写、代码评审和 issue 分诊等多个 agent，并给出写原则不写规则、解释理由、降低反馈门槛、保持技能小巧等实践经验。

### 用途

为想让 agent 持续吸收团队反馈的开发者提供可直接套用的架构模式：双层技能加人工评审闭环。文中还列出技能与记忆的区分、improver 循环复用、错误反馈过滤、可验证域先用验证 harness 等具体决策指南，并附有开源的 issue 分诊示例仓库可供参考实现。

### 证据与限制

内容来自 Warp 团队在 Claude Platform 上经验的自述与官方博客，效果数据（如反馈量、评审规模）为企业自报，未经独立评测；博客未提供改进效果的量化对照结果，实践效果会因任务域、反馈质量和评审流程而异；文中链接的文档和示例仓库的可用性以官方为准。

[原文](https://claude.com/resources/articles/how-warp-builds-self-improving-agents-on-claude)
