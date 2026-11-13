# 构建智能体的新工具：Responses API与Agents SDK

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-03-11

文章介绍当时发布的Responses API，将模型调用与网页搜索、文件搜索和计算机操作等工具整合，并配套开源Agents SDK支持任务交接、安全检查和执行追踪。官方报告搜索模型的SimpleQA成绩及计算机操作模型的多项基准结果，同时强调后者在操作系统任务上仍不够可靠。文中还说明API迁移方向、研究预览范围及企业集成案例。

### 用途

提供智能体工程的整体架构参考，便于理解模型、工具、工作流编排、追踪与评估如何衔接，以及如何连接公共网页和内部文档。

### 证据与限制

基准成绩不等同于生产可靠性，文中CUA的OSWorld成功率仅38.1%，建议人工监督；价格、访问层级和Assistants API退役目标均属历史安排。

[原文](https://openai.com/index/new-tools-for-building-agents)
