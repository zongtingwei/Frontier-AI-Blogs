---
article_id: ca45d01f37480c29d346
source_content_hash: 535271e54979ff1a50d6344c0fcf3d20cd22a77d608d2ca68032702963c145b7
source_summary_hash: a1f2867750263ae297a2d2e5da75ed5c6d03b74be5ab83b0115bbdb8151dd352
generated_at: '2026-11-16T11:05:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: an efficient additive attention model that works for any combination
  of sequence features
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:12+00:00'
  input_hash: b6496cc47655cb48f7f061a9e6e348a04aeec068eaad323cf00173c3ff1f2cd2
---

# DeepMind and Google Play Collaboration: Improving Personalised App Recommendations

The blog describes DeepMind's collaboration with Google Play to improve its recommendation system: the architecture includes a candidate generator (a deep retrieval model), a reranker (user preference model), and a multi-objective optimisation model. Technical details include replacing LSTM and then a Transformer with an efficient additive attention model to cut computational cost, using importance weighting to correct impression bias in the candidate generator, moving the reranker from pointwise to pairwise learning, and solving the multi-objective optimisation online per request with relative constraints.

## Practical use

Demonstrates concrete engineering practice for recommendation systems under real product constraints: how to trade off accuracy, serving latency, and training cost, and how to handle impression bias and relative ranking—directly useful for engineering teams building large-scale recommenders.

## Evidence and limitations

The blog provides no quantitative improvement figures or evaluation metrics; effects are described qualitatively by the team. It describes the Google Play system as it was then, a corporate self-reported account that cannot be independently verified for the present.

[Source](https://deepmind.google/blog/advanced-machine-learning-helps-play-store-users-discover-personalised-apps)
