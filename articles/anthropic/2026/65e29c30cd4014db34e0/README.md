# Warp 如何基于 Claude 构建自我改进的智能体

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-26

文章介绍 Warp 将会话结束后容易流失的人工反馈转化为可持续更新的技能文件：基础技能执行任务，定时运行的改进技能汇总反馈并提出小范围修改，经人工审核合并后供下次执行使用。文中以 GitHub 问题分流遗漏标签的案例展示流程，并建议提供具体反馈、保持技能精简、先建立验证机制，再逐步扩大部署。

### 用途

为代码审查、需求编写和问题分流提供可借鉴的反馈闭环，尤其适合将智能体行为调整纳入现有 PR 审核流程。

### 证据与限制

这是企业实践与示例展示，没有提供受控对照或量化的持续改进结果；修改的是技能文件，效果依赖反馈质量、验证机制与人工把关。

[原文](https://claude.com/resources/articles/how-warp-builds-self-improving-agents-on-claude)
