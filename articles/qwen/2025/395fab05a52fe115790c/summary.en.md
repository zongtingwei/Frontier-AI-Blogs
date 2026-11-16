---
article_id: 395fab05a52fe115790c
source_content_hash: ef908cdc49a4b2f0c7a09f613425cba3564491338f9fe6a753c4521fa9dc66d0
source_summary_hash: 00cbd9210b489037ced6d0ded06d866bc85dc2da76d7c3355cdd06c8d33c5992
generated_at: '2026-11-16T13:02:07+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This drawback motivates us to extend the current method to the global-batch
  level balance
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:02:07+00:00'
  input_hash: 880214b57fde73a7c5e89734a32fa36313ff704d248f315135b11a1061ed1f26
---

# Improving MoE Training with Global-Batch Load Balancing

The blog extends MoE load-balancing loss from the micro-batch level to the global-batch level by synchronizing expert-selection frequencies across parallel groups and aggregating losses across micro-batches. Experiments with three model configurations and two data scales report better performance across models, data settings, and tasks, together with clearer domain specialization among experts. Adding a small micro-batch balancing term reduced the update-step time from 1.64 to 1.59 seconds while leaving effectiveness almost unchanged.

## Practical use

This approach can inform MoE training designs that seek better performance and domain-specialized experts while examining the trade-off between global balancing and computational efficiency.

## Evidence and limitations

The reported evidence comes from the language tasks, three MoE configurations, and two data scales described in the blog. Global balancing may reduce micro-batch balance and affect computational efficiency, and its effects in other domains remain a research consideration.

[Source](https://qwenlm.github.io/blog/global-load-balance)
