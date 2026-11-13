---
article_id: 55da04f42e321f995dad
source_content_hash: f34a02755a21fcd83e59a38595a6be46839f8d73484305325056b7a3e0463134
generated_at: '2026-11-13T07:11:42+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6ec0e6daef2db5
source_anchor: with the same reasoning effort, while using 30% fewer thinking tokens.
validation: schema, Chinese text, exact source anchor, source version
---

# GPT‑5.1‑Codex‑Max：支持更长程的编程任务

文章介绍 GPT‑5.1‑Codex‑Max，通过原生训练的上下文压缩跨多个窗口持续工作，支持大型重构、调试和长时间代理任务，当时已进入 Codex，API 接入仍待推出。官方报告，在 SWE-bench Verified 上采用中等推理强度时，它比同强度的前代模型表现更好，思考 token 减少30%，内部评估还观察到超过24小时的持续任务。文章同时强调沙箱限制、安全监控和人工审查。

**阅读价值：**为长程编程任务的模型选择、推理成本比较及审查流程设计提供参考，并解释上下文压缩如何缓解窗口长度限制。

**证据与限制：**基准和长时间运行结果属于官方评测，不能保证任意项目成功；员工 PR 增长是内部采用后的统计，不能归因于单一模型。文中也明确其不能替代人工代码审查。

[原文](https://openai.com/index/gpt-5-1-codex-max)
