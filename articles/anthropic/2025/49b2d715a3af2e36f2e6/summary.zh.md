---
article_id: 49b2d715a3af2e36f2e6
source_content_hash: 1575209c65953d30114549c5756aa96a5f95621f261b97a241ed2d463f1d3832
generated_at: '2026-11-13T07:25:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 0d7fae93dfdeea
source_anchor: Long context support for Sonnet 4 is now in public beta
validation: schema, Chinese text, exact source anchor, source version
---

# Claude Sonnet 4 将上下文窗口扩展至百万 token

文章介绍 Claude Sonnet 4 当时将上下文上限提高至100万 token，达到此前的五倍，面向整库代码分析、大规模文档综合和多轮工具调用智能体。该能力以公开测试形式推出，原生平台初期面向 Tier 4 及自定义速率限制客户，并覆盖所列云平台。输入超过20万 token 时适用更高的输入与输出单价，文章同时介绍结合提示缓存和批处理降低成本的方式。

**阅读价值：**有助于规划长上下文任务的数据装载方式与预算，特别是辨别超过20万 token 后的计费变化，以及缓存、批处理的适用场景。

**证据与限制：**上下文容量不等于对全部内容始终准确理解；生产编码和多日智能体效果主要来自客户引述，未提供系统性评测。开放范围、云平台状态和价格均为当时信息。

[原文](https://claude.com/resources/articles/1m-context)
