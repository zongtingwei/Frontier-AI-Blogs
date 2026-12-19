---
article_id: e46d28eec38083e80815
source_content_hash: 78e9b4f640d1dc13c8ca0e274520d13853d6b0b4210c2f9f3f8dd88443d0985d
generated_at: '2026-12-19T06:31:33+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 78e9b4f640d1dc13c8ca
source_anchor: reduced errors by 46% compared to GPT-5.4 and became the first model
  to surpass 50% accuracy
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:31:33+00:00'
  source_content_hash: 78e9b4f640d1dc13c8ca0e274520d13853d6b0b4210c2f9f3f8dd88443d0985d
  reading_scope: full_text
---

# Databricks 企业博客介绍 GPT-5.5 在 OfficeQA Pro 基准上的表现与部署

博客介绍 Databricks 将 GPT-5.5 提供给客户 agent 工作流。在企业文档基准 OfficeQA Pro 的 agent-harness 设置下，GPT-5.5 相比 GPT-5.4 减少 46% 错误，成为首个在该基准上准确率超过 50% 的模型。博客称提升主要来自解析扫描版 PDF 和旧式文件的准确性，以及多步骤任务编排中检索更可靠、减少不必要的搜索绕路。客户可通过 AI Unity Gateway 使用该模型，并在 AgentBricks 与 Agent Supervisor API 构建的工作流中用它协调解析、检索和执行。

**阅读价值：**可用于了解 GPT-5.5 相对 GPT-5.4 在企业文档解析与 agent 工作流任务上的官方报告性能差异，以及 Databricks 当时提供的接入方式（AI Unity Gateway、AgentBricks、Agent Supervisor API）。

**证据与限制：**数据为 Databricks 自建基准 OfficeQA Pro 上的企业自报结果，引用其员工 Singhvi 的表述；博客未提供该基准之外的评测、独立验证或生产环境效果数据。

[原文](https://openai.com/index/databricks)
