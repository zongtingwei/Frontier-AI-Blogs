# CodeRabbit 使用 OpenAI o3、o4-mini 与 GPT-4.1 提升 AI 代码审查准确性

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-05-22

博客介绍 CodeRabbit 的多步代码审查系统：开发者提交 pull request 后，系统将仓库克隆到沙箱环境，结合代码历史、linters、代码图谱分析、issue 工单等上下文，再用 OpenAI 模型做多轮递归审查。其中 o4-mini 与 o3 负责多行 bug、跨文件重构与架构问题等推理任务，GPT-4.1 凭借 1M token 上下文窗口承担审查摘要、docstring 生成和常规 QA 检查，提示词按客户审查要求、安全策略与最佳实践定制。官方报告采用 o3 后准确建议提升 50%，PR 合并周期加快 25-50%，生产 bug 减少 50%，ROI 为 20-60x。

### 用途

了解 AI 代码审查产品的具体架构做法：如何用不同模型分工处理推理型与长上下文任务、如何注入客户定制审查标准，以及新推出的 VS Code 集成支持在编辑器内实时审查。

### 证据与限制

4x 提速、bug 减半、ROI 等数字均为 CodeRabbit 自报或客户反馈的企业自报数据，博客未给出独立评测方法；与 Sonnet 3.5、Gemini 的对比基准未公开细节，效果不必然适用于其他场景。

[原文](https://openai.com/index/coderabbit)
