---
article_id: 5984de9efc491e37d0de
source_content_hash: ef0dd4c9ca4cb3ea847fe47bcceef7cebc480dcb8e6da29d001ae0ab9fba30cf
generated_at: '2026-11-13T08:10:05+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 8841fbcccb6aee
source_anchor: Panther uses Claude predominantly for agentic tasks, focusing on interactive
  analysis, correlation, and resolution of security alerts.
validation: schema, Chinese text, exact source anchor, source version
---

# Panther 通过 Amazon Bedrock 中的 Claude 推出 AI 安全运营功能

文章介绍 Panther 将 Amazon Bedrock 中的 Claude 接入云安全监测，用于告警关联、自动分诊、查询编写、上下文汇总和规则改进建议。平台按任务复杂度选用 Haiku 或 Claude 3.5 Sonnet，并强调客户 AWS 环境内的数据隔离与访问控制。官方案例报告告警疲劳最多减少70%、告警分诊与响应速度最多提升60%，以减少分析人员的重复劳动。

**阅读价值：**为安全运营平台设计提供参考：利用环境上下文辅助告警判断，按任务复杂度选择模型，并将数据隔离与现有安全工具集成纳入架构。

**证据与限制：**收益数字缺少样本、基线和具体测量定义，不能据此推断漏报率或防御有效性；隐私与单租户描述针对文中部署方案，不宜泛化为所有 Bedrock 部署的保证。

[原文](https://claude.com/customers/panther)
