---
article_id: 588f05fe7372e30a7964
source_content_hash: c73ace7e6eb33924debe0560b4ccffa62268943a5fabb133e603237442e12736
generated_at: '2026-11-13T06:48:54+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6d09fb15e0dc43
source_anchor: it posted about a 20% relative gain in accuracy over financial documents
validation: schema, Chinese text, exact source anchor, source version
---

# 前沿实践：Hebbia 如何构建注重细节的金融尽调 AI

文章介绍 Hebbia 如何把金融尽调拆成跨文档分析步骤，并通过 Matrix 网格展示答案与来源，支持追溯和人工控制。Hebbia 内部测试报告，Claude Fable 5 在金融文档问答与引用测试中的准确率相对提升约20%，引用匹配表现大致持平，多部分请求的完成度也有所改善。团队进一步探索契约监控、风险提示和备忘录起草，并采用 Claude Agent SDK 将流程组织为可重复、可检查的步骤。

**阅读价值：**为金融文档智能体提供具体设计参考：用业务专用评测比较模型，将证据定位与答案准确性分开衡量，并保留逐步检查和来源追溯能力。

**证据与限制：**准确率提升来自 Hebbia 内部评测，文中未给出样本规模、绝对准确率或完整测试协议；分钟级交付属于企业自报流程效率，不能据此推断投资收益或尽调无遗漏。

[原文](https://claude.com/resources/articles/working-at-the-frontier-how-hebbia-builds-ai-for-financial-diligence-that-cant-miss-a-detail)
