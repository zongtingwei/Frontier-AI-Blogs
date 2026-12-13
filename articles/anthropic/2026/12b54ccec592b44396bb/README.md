# 解密 AI Agent 评测：Anthropic 的方法与实践路线图

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-01-09

Anthropic 介绍 AI agent 的自动化评测方法：定义任务、试次、评分器、评测套件等核心概念，区分能力评测与回归评测，并针对编码、对话、研究和计算机使用四类 agent 给出具体评分器设计建议。文中还提供从 Step 0 到 Step 8 共九步的评测建设路线图，涵盖收集任务、设计 harness 与 grader、检查 transcript、应对评测饱和等，并讨论 pass@k 与 pass^k 两种非确定性指标。

### 用途

帮助工程和产品团队为多轮 agent 建立可靠的自动化评测体系：从真实故障转化测试用例、选择确定性与 LLM 评分器组合、避免评分漏洞和任务歧义，以及结合生产监控、A/B 测试与人工评审形成完整质量保障。

### 证据与限制

基于 Anthropic 内部实践与客户合作经验，属工程指导而非实证研究结论；引用的模型表现（如 SWE-bench Verified 从 40% 到 >80%、Opus 4.5 在 CORE-Bench 分数变化）为原文所述的第三方或历史数据，评测框架与基准在快速演化中，具体做法需按自身场景调整。

[原文](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
