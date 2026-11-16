---
article_id: 00c7711a511fc899767e
source_content_hash: 793f5f0427f37923bd48783ab2e76e1e539ff689227b82f710c2ae9134ba9c1d
generated_at: '2026-11-16T13:05:19+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 793f5f0427f37923bd48
source_anchor: UltraMem effectively addresses high inference costs and memory access
  issues during MoE inference
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:05:19+00:00'
  source_content_hash: 793f5f0427f37923bd48783ab2e76e1e539ff689227b82f710c2ae9134ba9c1d
  reading_scope: full_text
---

# UltraMem超稀疏架构降低MoE推理成本

ByteDance Doubao团队介绍UltraMem，一种结合PKM稀疏记忆设计并改进架构、值检索和隐式参数扩展的超稀疏模型。博客称在相同参数和激活条件下，UltraMem相较MoE推理速度提升2至6倍、推理成本最高降低83%，并在部分规模的模型性能上优于MoE；论文已被ICLR 2025接收。

**阅读价值：**可作为低延迟推理、代码补全和稀疏模型扩展的架构参考，重点关注多层记忆、TDQKR检索和Implicit Value Expansion。

**证据与限制：**结果来自博客所述实验规模和比较设置，性能与速度不能直接外推到所有批大小、硬件或任务；文章也承认超大批量场景及参数优化、激活策略仍需研究。

[原文](https://seed.bytedance.com/en/blog/seed-research-new-ultra-sparse-architecture-reduces-inference-costs-by-up-to-83-compared-to-moe)
