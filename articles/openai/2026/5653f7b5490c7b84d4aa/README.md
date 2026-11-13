# 在 OpenAI 用 Codex 自动化重复工作

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-25

文章以模型评估运行为例，介绍作者如何用 Codex 和开源 Runme 笔记本处理重复运维工作：先记录目标并审核计划，再由 Codex 执行、记录命令与结果，最后整理决策和失败路径。Runme 将说明、代码和结果保存在同一文档中，可存入 Google Drive，并生成便于检索的 Markdown 索引。其浏览器端 WebMCP 接口让代理直接操作笔记本，积累供后续任务复用的上下文。

### 用途

适合参考其可追溯工作流设计：把执行证据、决策依据和复用经验随任务一起记录，并保留人工审核关键选择的环节。

### 证据与限制

这是个人工程实践介绍，未报告量化节时结果或系统性可靠性评估。文中的目标、审批和产品能力描述属于当时工作流，不能据此认定所有环境均可直接复现。

[原文](https://developers.openai.com/blog/automating-repetitive-work-at-openai-with-codex)
