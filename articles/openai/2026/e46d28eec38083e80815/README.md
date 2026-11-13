# Databricks 将 GPT‑5.5 引入企业智能体工作流

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-15

文章报告 GPT‑5.5 在 Databricks 的 OfficeQA Pro 企业文档基准中刷新当时最佳成绩：在智能体框架设置下，相比 GPT‑5.4 错误减少46%，准确率首次超过50%。提升主要体现在扫描件与旧文档解析、相关信息检索和多步任务编排；Databricks 当时通过 AI Unity Gateway 提供该模型，供 AgentBricks 和 Agent Supervisor API 工作流调用。

### 用途

为处理扫描 PDF、旧格式文件和长文档的团队提供选型参考，突出前端数字提取错误如何影响后续检索、推理与任务执行。

### 证据与限制

结果限于文中所述基准与智能体框架，未提供完整测试配置或统计不确定性；减少46%的是错误，并非准确率增加46个百分点，也不代表所有企业场景都有同等收益。

[原文](https://openai.com/index/databricks)
