---
article_id: 395fab05a52fe115790c
source_content_hash: ef908cdc49a4b2f0c7a09f613425cba3564491338f9fe6a753c4521fa9dc66d0
generated_at: '2026-11-16T13:02:07+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: ef908cdc49a4b2f0c7a0
source_anchor: This drawback motivates us to extend the current method to the global-batch
  level balance
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:02:07+00:00'
  source_content_hash: ef908cdc49a4b2f0c7a09f613425cba3564491338f9fe6a753c4521fa9dc66d0
  reading_scope: full_text
---

# 全局批次负载均衡改进 MoE 训练

博客介绍将 MoE 的负载均衡损失从微批次级扩展到全局批次级：跨并行组同步专家选择频率，再聚合各微批次的损失。其在三种模型配置和两种数据规模上的实验显示，全局批次方案在模型、数据和任务设置下均取得更好表现，并形成更明显的领域专家专门化；加入少量微批次均衡后，单步时间由1.64秒降至1.59秒且效果基本不变。

**阅读价值：**可用于设计 MoE 训练中的负载均衡机制，在保持专家专业化的同时改善性能，并评估全局批次大小与计算效率之间的关系。

**证据与限制：**结果来自博客所述语言任务、三种 MoE 配置和两种数据规模；全局均衡可能降低微批次均衡并影响计算效率，方法在其他领域的效果仍属参考。

[原文](https://qwenlm.github.io/blog/global-load-balance)
