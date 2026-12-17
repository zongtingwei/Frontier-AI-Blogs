---
article_id: f066aa8a1b240b40e6bc
source_content_hash: f8a38b79ce932cae5e903f7fd20b4501609e3f68a70fbbfb76c27fd04b5eb555
generated_at: '2026-12-16T12:54:32+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: f8a38b79ce932cae5e90
source_anchor: Through large-scale Agentic Reinforcement Learning (RL) training, its
  reasoning capability and efficiency have advanced significantly
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:54:32+00:00'
  source_content_hash: f8a38b79ce932cae5e903f7fd20b4501609e3f68a70fbbfb76c27fd04b5eb555
  reading_scope: full_text
---

# Seed Prover 1.5 以 Agentic 架构推进形式化数学证明

博客介绍 Seed Prover 1.5 通过大规模 Agentic 强化学习调用 Lean、Mathlib 搜索、Python 执行和增量引理验证；它在16.5小时内为2025年 IMO 前五题生成完整、可编译且可验证的 Lean 证明，得35/42，达到往届金牌线。其 Sketch Model 将自然语言证明转为引理式 Lean 草图，再由 Agentic Prover 并行证明，训练集证明成功率随强化学习由50%升至近90%。

**阅读价值：**研究者可结合技术报告和公开 Lean 代码研究工具辅助证明、草图分解及编译器奖励设计；文中还给出 pass@8*8 下每题约0.4 GPU 天的计算成本，便于比较效率。

**证据与限制：**结果覆盖 IMO 前五题而非全部试题，金牌线依据往届标准；50%至近90%是训练集结果，不代表开放问题能力。三信号草图筛选及并行证明仍属模型系统评测，未来文献发现、基于文献推理和规模化形式化只是研究展望。

[原文](https://seed.bytedance.com/en/blog/seed-prover-1-5-advanced-mathematical-reasoning-through-a-novel-agentic-architecture)
