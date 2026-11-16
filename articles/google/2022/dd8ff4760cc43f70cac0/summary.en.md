---
article_id: dd8ff4760cc43f70cac0
source_content_hash: 0cbbabddb9e0dd6df8d257d52da5f9c3276bf9629c39ebdd95ed717675d99bca
source_summary_hash: a0aa2f01e144df43774a17e04581b062ae1532d13207600382beda06bbf0f745
generated_at: '2026-11-16T11:06:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: identify a very good policy faster than other baselines
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:31+00:00'
  input_hash: 9a9d87541f439ae3b5432f578d6c70df9a8412a8c82562198c2b207a185b724a
---

# Active Offline Policy Selection (A-OPS)

This DeepMind blog post introduces Active Offline Policy Selection (A-OPS), which picks the best policy among candidates trained by offline RL while minimizing real-environment interactions. The method first scores each policy offline with fitted Q-evaluation (FQE), then jointly models policy returns with a Gaussian process (kernel based on action similarity between policies), and uses Bayesian optimization to prioritize evaluating policies with high predicted performance and high variance. It was validated in dm-control, Atari, simulated, and real robotics; in the real-robot experiment, finding a near-zero-regret policy out of 20 took about the same interaction budget as evaluating two policies under current procedures.

## Practical use

Offers a concrete way to reduce interaction costs of policy evaluation in robotics and other settings where real interaction is expensive; FQE is applied to real-world robotics for the first time and correlates well with ground truth; code and an example dataset are open-sourced on GitHub.

## Evidence and limitations

Validation is limited to the environment families listed; the Gaussian process kernel assumes policies taking similar actions have similar returns, which may fail when policies differ greatly; the exact savings depend on the environment and number of policies.

[Source](https://deepmind.google/blog/active-offline-policy-selection)
