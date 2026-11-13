---
article_id: b8397818825a87be97b9
source_content_hash: ddd30c76e18ae5ab7a52a3e99096a4c2399674f4d1480568d1f2e85b54c61840
generated_at: '2026-11-13T07:23:17+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: eec400ced012e9
source_anchor: We relied on held-out test sets to ensure we did not overfit
validation: schema, Chinese text, exact source anchor, source version
---

# 与智能体协作，为智能体编写有效工具

文章提出以真实任务评估驱动智能体工具开发：先构建原型，再结合执行轨迹、准确率、调用次数、耗时与 token 消耗持续改进，并使用留出测试集检查过拟合。其核心原则包括围绕高价值工作流选择工具、明确命名与功能边界、返回相关且易理解的信息、控制上下文体积，以及细化工具描述、参数和错误反馈。

**阅读价值：**为 MCP 服务和智能体工具设计提供可操作的评估流程，可用于发现冗余调用、含糊参数及低效输出，并检验工具修改是否真正改善任务完成情况。

**证据与限制：**建议主要来自 Anthropic 内部工作流和 Claude 相关评估，命名方式、输出格式等效果随模型和任务变化。智能体反馈未必准确，需要结合原始调用记录和可验证结果判断。

[原文](https://www.anthropic.com/research/writing-tools-for-agents)
