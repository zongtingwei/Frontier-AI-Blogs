---
article_id: 9173cc726336dababfa0
source_content_hash: 48656c19aa8dfac50f451f76272ff031aa595a0c4bba07da0bc8649306c33c1e
generated_at: '2026-11-16T13:02:18+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 48656c19aa8dfac50f45
source_anchor: Qwen3Guard achieves state-of-the-art performance on major safety benchmarks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:02:17+00:00'
  source_content_hash: 48656c19aa8dfac50f451f76272ff031aa595a0c4bba07da0bc8649306c33c1e
  reading_scope: full_text
---

# Qwen3Guard：实时令牌流安全检测

Qwen3Guard 是基于 Qwen3 并针对安全分类微调的安全护栏模型，可对用户提示和模型响应进行分类，输出风险等级与类别。Qwen3Guard-Gen 面向离线标注、数据集过滤和安全奖励，Qwen3Guard-Stream 则逐令牌进行低延迟实时检测；两者均提供 0.6B、4B 和 8B 参数规模，并支持 119 种语言和方言。模型采用 Safe、Unsafe、Controversial 三级标签，博客还展示了安全强化学习和无需重新训练的实时干预示例。

**阅读价值：**可用于提示词和响应审核、数据集安全标注、强化学习安全奖励，以及生成过程中的实时风险拦截；三级标签便于按应用场景调整严格程度。

**证据与限制：**性能结论来自博客所述的主要安全基准和示例，属于官方报告；原文未给出完整分数、误报漏报、延迟、硬件成本或各语言分别的验证结果，安全分类也不能替代人工或系统级审核。

[原文](https://qwenlm.github.io/blog/qwen3guard)
