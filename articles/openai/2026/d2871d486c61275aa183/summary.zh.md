---
article_id: d2871d486c61275aa183
source_content_hash: 0bb146ebe15354eb543d17bb2bea7bdfac1c7672b40faf7ee489838892d1b61b
generated_at: '2026-11-13T06:29:36+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: bf55e9b51d2259
source_anchor: The Context Graph gives agents a structured, up-to-date record they
  can query directly.
validation: schema, Chinese text, exact source anchor, source version
---

# V7 报告使用 GPT‑5.6 Luna 降本 78% 并提高准确率

文章介绍 V7 Go 如何从企业文件提取实体、关系和带引用的事实，构建 Context Graph，再按任务复杂度分配不同模型完成工作流。V7 报告，GPT‑5.6 Luna 相比 GPT‑5.4 mini 的单文档成本降低 78%，页面另列准确率提升 11.6 个百分点；在最难图查询测试中，GPT‑6 Astra 得分为 89%，高于 GPT‑5.6 Sol 的 78%。

**阅读价值：**为文档密集型企业智能体提供架构参考：用可追溯图结构保存长期上下文，结合 RAG 补充检索，并针对抽取、推理和工具调用分别选择模型。

**证据与限制：**指标主要来自 V7 自有测试和客户案例，测试集及完整方法未披露；不同准确率分别对应图查询、抽取或工作流，不能混用。11.6 个百分点提升的具体对照口径未在正文展开，也无法单独归因于某项架构变化。

[原文](https://openai.com/index/v7)
