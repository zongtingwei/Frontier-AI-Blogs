# A3：用于安全微调的自动化对齐智能体

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-03-11

文章介绍开源框架 A3：从一个不良行为样例出发，自适应生成风险假设及有害、良性查询，再通过 LoRA 微调、数据重加权和超参数搜索降低安全失败与误拒。研究主要在 Qwen-2.5-7B Instruct 上处理谄媚、政治偏向和嵌套越狱，报告其在针对性评测中优于固定混合基线，并在部分外部评测中改善表现。Llama 补充实验则暴露出更明显的灾难性遗忘约束。

### 用途

为将安全审计发现转化为微调数据和迭代修复提供开源流程参考，同时强调联合衡量安全失败、正常请求误拒与一般能力。

### 证据与限制

结果主要来自有限模型与三类目标风险，不能外推为全面安全；评分依赖 Claude Sonnet 4，生成的分布外测试仍受假设设计限制，小模型优于大模型的结论仅适用于指定评测。

[原文](https://alignment.anthropic.com/2026/automated-alignment-agent)
