---
article_id: 78ee2f7e35fb180240f7
source_content_hash: c0e870a20113205c1c14b6d7e2fe1ee2b17f58634f4d13f45d7db94aac9146d7
source_summary_hash: 2e6835cdcb92cbad8d9a72b7b802f5352e27fdae942983c38d58efd693bf0fc5
generated_at: '2026-11-13T10:56:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: To efficiently pre-train a large span of skills, we use Stochastic
  Neural Networks
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:13+00:00'
  input_hash: 25afd359424b190a313e837cfde9fdf3f979044fd1e97949b20df85b0e8e401d
---

# Stochastic Neural Networks for hierarchical reinforcement learning

Targeting sparse rewards and long-horizon tasks, this work proposes a framework that first learns skills in pre-training environments and then has a high-level policy invoke those skills for downstream tasks. Skill learning uses proxy rewards requiring only limited downstream domain knowledge, combined with stochastic neural networks and information-theoretic regularization. The abstract reports that this combination learns diverse, interpretable skills with relatively high sample efficiency, improving exploration and learning performance across multiple downstream tasks.

## Practical use

Offers a research reference for combining skill pre-training with hierarchical control, suited to readers interested in sparse-reward exploration and reusable behavior representations.

## Evidence and limitations

The page contains only an abstract, with no listed tasks, proxy reward forms, sample sizes, or improvement magnitudes, so the scope and cost of cross-domain skill transfer cannot be assessed.

[Source](https://openai.com/index/stochastic-neural-networks-for-hierarchical-reinforcement-learning)
