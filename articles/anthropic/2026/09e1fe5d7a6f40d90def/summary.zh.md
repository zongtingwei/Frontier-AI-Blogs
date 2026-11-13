---
article_id: 09e1fe5d7a6f40d90def
source_content_hash: 05ee6ec38238541be38a60f605625e9974a6a20c3d14620ff02d6988cb136fd0
generated_at: '2026-11-13T06:26:58+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: e03f6cbadfb298
source_anchor: Sonnet 5.5 fits best when the task has a clear spec
validation: schema, Chinese text, exact source anchor, source version
---

# 使用 Claude Sonnet 5.5 构建应用

文章将 Claude Sonnet 5.5 定位于需求明确、结果可验证的日常开发与文档任务，建议复杂长程工作选用 Opus 5.5。官方称其较 Sonnet 5 快30%，每 token 价格不变，多数任务成本最多降低30%，并介绍当时的百万 token 上下文及默认自适应思考。指南重点解释 effort 调优、按类型读取响应块、工具调用与计算机使用接口的迁移变化，以及缓存和拒绝响应处理。

**阅读价值：**为模型选型与 API 迁移提供具体检查清单，尤其有助于避免默认思考、参数兼容性和响应结构变化导致应用报错。

**证据与限制：**速度与成本改善属于官方陈述，具体收益依赖任务和参数；平台支持、价格及测试功能反映当时状态，迁移不能仅替换模型 ID，还需进行工作负载评估。

[原文](https://claude.dev/blog/building-with-claude-sonnet-5-5)
