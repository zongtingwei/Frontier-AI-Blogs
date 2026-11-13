---
article_id: 2d9b2aa26e18bdeea030
source_content_hash: 4dce2d103dfc0d3b4708c573f6f259e45d3240b6c6f2904f1febb795f8e2bc11
generated_at: '2026-11-13T07:08:25+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 560bf0f90a7f89
source_anchor: Netomi instead designed for concurrency, taking advantage of low-latency
  streaming and tool-calling stability of GPT‑4.1.
validation: schema, Chinese text, exact source anchor, source version
---

# Netomi 将智能体系统扩展至企业场景的经验

文章介绍 Netomi 以 GPT‑4.1 承担低延迟工具调用、以 GPT‑5.2 支持复杂规划，并通过受治理的执行层协调航空、支付和客户服务等跨系统流程。其架构结合并发执行、工具参数校验、政策检查、敏感信息遮蔽和确定性回退。企业案例报告，在高流量活动期间，面对每秒超过40,000个并发客户请求的峰值，系统保持三秒以内响应及98%的意图分类准确率。

**阅读价值：**为企业智能体架构提供具体参考：按任务分配模型，把并发、可观测性和不确定情况下的回退机制纳入运行时设计。

**证据与限制：**性能数据为企业案例自报，文中未披露完整测试方法、延迟分布或独立验证；意图分类准确率不等于整个工作流的完成率，也不能证明所有业务操作均安全合规。

[原文](https://openai.com/index/netomi)
