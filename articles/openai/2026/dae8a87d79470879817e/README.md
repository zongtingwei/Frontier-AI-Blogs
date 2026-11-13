# 重新审视 GPT-6 Astra 的技能与提示词设计

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-11

文章建议针对 GPT-6 Astra 重新审查技能、AGENTS.md 与任务提示，减少旧模型时代积累的过度约束。具体做法包括缩短技能描述、明确触发条件、按需加载支持文档，并按任务需要读取仓库资料。作者还建议明确安全工作流的授权范围和完成标准，避免重复测试或过早停下来请求审阅，同时考虑共享技能可能服务于不同模型。

### 用途

提供一套审查智能体指令的实用思路，可用于定位技能误触发、上下文浪费和任务提前结束等问题。

### 证据与限制

属于面向特定模型的实践建议，未提供受控对比实验或量化收益；关于模型判断力与自主性的表述是官方评价，不能替代具体任务的权限设计。

[原文](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra)
