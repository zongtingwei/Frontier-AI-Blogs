---
article_id: b3a8c5ec9d12b721fff0
source_content_hash: 208beecf4fd1b0af190f64882117da0af0629c3f1040683aa499984ea1add6eb
generated_at: '2026-12-04T12:16:37+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 208beecf4fd1b0af190f
source_anchor: Because it is code, any word, number, or timing stays editable
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:37+00:00'
  source_content_hash: 208beecf4fd1b0af190f64882117da0af0629c3f1040683aa499984ea1add6eb
  reading_scope: full_text
---

# Claude Dashboards 与 Motion 测试版

博客介绍，Claude Dashboards 当时以 beta 面向付费计划，可连接 Amazon Redshift、BigQuery、ClickHouse、Databricks 或 Snowflake 等数据平台，并配合 Salesforce 等其他连接器。用户用自然语言提问后，Claude 创建仪表板并随数据变化更新，每张图都展示底层查询。Claude Motion 当时面向 Team 和 Enterprise 计划，以编写代码而非调用视频生成模型来让文字、图表、形状和图片动起来，文字、数字和时间设置仍可编辑。Enterprise 上两者默认关闭，由管理员在 Organization settings > Artifacts 开启。

**阅读价值：**Dashboards 可用于查询可追溯的数据展示，Motion 可用于制作并继续修改由代码驱动的动画内容。

**证据与限制：**两者当时均为 beta，适用计划不同；Enterprise 还需管理员启用。博客未给出连接器的完整清单，也未评估查询准确性或动画质量。

[原文](https://claude.com/changelog/claude-dashboards-and-motion-beta)
