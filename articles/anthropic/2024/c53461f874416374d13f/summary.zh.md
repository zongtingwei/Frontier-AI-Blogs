---
article_id: c53461f874416374d13f
source_content_hash: 87436ae93e1714708b8350be9fdbf4be1e1972c57b6d93604ef6bf8d167e4bd6
generated_at: '2026-11-13T07:36:05+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: fa6577cae62386
source_anchor: Developers can send batches of up to 10,000 queries per batch.
validation: schema, Chinese text, exact source anchor, source version
---

# Message Batches API：异步批量处理接口

文章介绍 Message Batches API，当时支持每批最多10,000个请求，在24小时内异步完成，输入和输出 token 费用均较标准调用降低50%，面向摘要、分类和大规模评估等非实时任务。发布时接口处于公开测试，页面后续补注称其于2024年12月正式可用，并更新了 Amazon Bedrock 和 Vertex AI 的批处理支持状态。

**阅读价值：**为历史批量摘要、离线数据分析和模型评估提供成本与等待时间的取舍参考，也展示了减少并行实时请求管理负担的方式。

**证据与限制：**批量大小、价格、模型支持和处理时限均是文章当时的描述，不代表当前接口条件；Quora 的工程便利性反馈属于客户自述。

[原文](https://claude.com/resources/articles/message-batches-api)
