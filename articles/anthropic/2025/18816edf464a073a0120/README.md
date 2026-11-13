# 推出 Claude Sonnet 4.5

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-09-29

文章介绍 Claude Sonnet 4.5 在编程、计算机操作和长任务上的能力，官方报告其 SWE-bench Verified 主结果为 77.2%，OSWorld 得分为 61.4%，并观察到复杂任务持续运行超过 30 小时。同期发布 Claude Code 检查点、API 上下文编辑与记忆工具及 Claude Agent SDK，支持构建长程智能体；模型采用 ASL-3 防护，文章称其对齐表现和提示注入防御有所改善。

### 用途

为编程与计算机操作智能体的模型选型提供评测参考，也展示了检查点、记忆、权限和子智能体协调等配套能力的重要性。

### 证据与限制

成绩受提示、推理预算、工具框架和运行次数影响；82.0% 的高计算量成绩另用了并行尝试与候选筛选。长任务观察不等于普遍可靠性保证，安全分类器仍可能误报。

[原文](https://www.anthropic.com/news/claude-sonnet-4-5)
