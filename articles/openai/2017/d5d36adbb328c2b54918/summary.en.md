---
article_id: d5d36adbb328c2b54918
source_content_hash: 15b8758c80558a44ba352e0f10b1258edbad22d7a6c2dff6370a08c0809a784e
source_summary_hash: 3cbc4c910d38790062a7e7cf4eaf7c9802d35da8bc33c23694c4faacf38e2dcf
generated_at: '2026-11-13T10:56:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: On Atari, ES trained on 720 cores in 1 hour achieves comparable performance
  to A3C
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:13+00:00'
  input_hash: 7da59da9e4b0d9216986546688505f353b406abf955c12b6330754ce05d17b0a
---

# Evolution strategies as a scalable alternative to reinforcement learning

The article introduces evolution strategies (ES), which perturb policy network parameters directly and optimize via black-box search based on cumulative reward, requiring no backpropagation and enabling large-scale parallel training with low communication overhead. OpenAI reports that ES matches some reinforcement learning baselines on Atari and MuJoCo, with simulated humanoid walking trained on 1,440 CPU cores in just 10 minutes. The article distinguishes training time from data efficiency, noting that ES generally requires more environment samples in the comparisons shown.

## Practical use

It helps readers evaluate the difference between parameter-space and action-space exploration, and the trade-off of spending more samples for shorter wall-clock experiments when simulation is cheap and parallel resources are plentiful.

## Evidence and limitations

The time comparisons used different scales of compute and do not imply better performance at equal compute; parameter perturbations may also lack effective exploration signals, and the conclusions do not apply to supervised learning where gradients can be computed directly via backpropagation.

[Source](https://openai.com/index/evolution-strategies)
