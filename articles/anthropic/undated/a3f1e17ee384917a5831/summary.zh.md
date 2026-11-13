---
article_id: a3f1e17ee384917a5831
source_content_hash: d6bc405466666db3bb966713ea2e6cfbe6efe20e72dddba23410011c81c79bf8
generated_at: '2026-11-13T08:02:32+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 836b697025bc4b
source_anchor: The assistant combines Claude’s capabilities with Grafana-specific
  best practices and deep observability workflow understanding.
validation: schema, Chinese text, exact source anchor, source version
---

# Grafana 借助 Claude 多智能体助手改进可观测性工作流

文章介绍 Grafana 将 Claude 驱动的多智能体助手嵌入界面侧栏，让用户通过自然语言生成 PromQL、LogQL 查询和多面板仪表盘，并结合日志与指标调查服务问题。当时系统由 Sonnet 3.7 处理复杂技术任务、Haiku 3 负责较简单的摘要，并通过专用工具执行分步操作。团队自报不到一周完成原型、不到八周推出完整私有预览，以降低查询与可视化的技术门槛。

**阅读价值：**为运维助手设计提供参考：按任务复杂度选择模型，将自然语言交互连接到指标查询、面板编辑与调查工具，并展示多步操作过程。

**证据与限制：**文章属于客户案例，未提供查询正确率、根因分析准确率或故障恢复时间的对照测量。开发周期不等于生产可靠性证明，进一步的 MCP 集成属于当时计划。

[原文](https://claude.com/customers/grafana)
