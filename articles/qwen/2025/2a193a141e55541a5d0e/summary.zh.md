---
article_id: 2a193a141e55541a5d0e
source_content_hash: 9b54f0c19119be37328867e09d977dfb1ad5dc1bb71e65e5691b89f1e3d2a904
generated_at: '2026-11-16T13:02:18+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 9b54f0c19119be373288
source_anchor: Qwen-MT enables high-quality translation across 92 major official languages
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:02:18+00:00'
  source_content_hash: 9b54f0c19119be37328867e09d977dfb1ad5dc1bb71e65e5691b89f1e3d2a904
  reading_scope: full_text
---

# Qwen-MT：兼顾速度与智能的翻译模型

博客介绍通过 Qwen API 提供的新版 Qwen-MT（qwen-mt-turbo），称其基于 Qwen3 和多语言、翻译数据，并结合强化学习提升翻译准确性与流畅度。模型支持 92 种语言和方言，提供术语干预、领域提示和翻译记忆；轻量级 MoE 架构面向高并发和低延迟场景，输出价格最低可达每百万 token 0.5 美元。博客还报告了中英、英德、多语言基准及十种语言人工评测中的表现，并给出 API 用法示例。

**阅读价值：**适合多语言 API 翻译、术语一致性要求高的专业场景，以及对延迟和调用成本敏感的高并发应用。

**证据与限制：**准确性和人工评测结果是博客报告的官方模型评测，不能直接推断所有领域或语言组合的质量；价格、API 形式和服务可用性属于当时介绍，原文未说明完整错误率、延迟分布或生产级保证。

[原文](https://qwenlm.github.io/blog/qwen-mt)
