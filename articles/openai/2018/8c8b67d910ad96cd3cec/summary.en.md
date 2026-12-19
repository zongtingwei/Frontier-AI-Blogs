---
article_id: 8c8b67d910ad96cd3cec
source_content_hash: 740096c4d7661922897055a9dd73513e68aa85be196f26b4c0bfd9089f1aadcf
source_summary_hash: ac34b855b91d57796be4b69e5223c307ebe16b617e64a4e0d7fab94eb655f62f
generated_at: '2026-12-19T06:35:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We discovered substantial overﬁtting occurs when there are less than
  4,000 training levels.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:18+00:00'
  input_hash: d6aaeeeb78c842b949455cbc37660ad88c0ab2040e221142e1f54ba6fb8ee702
---

# Quantifying Generalization in Reinforcement Learning

OpenAI released CoinRun, a training environment for measuring how well RL agents transfer experience to unseen levels. Nine agents were trained with PPO on training sets ranging from 100 to 16,000 levels, plus one agent with unlimited levels: overfitting was substantial below 4,000 training levels and still present at 16,000. On a fixed 500-level benchmark, L2 regularization, dropout, data augmentation, and batch normalization all narrowed the generalization gap, with environmental stochasticity giving the largest improvement; two supplementary environments, CoinRun-Platforms and RandomMazes, were also introduced, and RandomMazes still showed a clear generalization gap even with 20,000 training levels.

## Practical use

The 500-level fixed training set can be used to evaluate the test-time performance of your own RL methods and to compare how different regularization techniques and network architectures (Nature-CNN vs IMPALA-CNN) affect generalization.

## Evidence and limitations

Findings come from procedurally generated environments (CoinRun, CoinRun-Platforms, RandomMazes) and PPO training results; the blog notes the regularization methods found effective there are only indicative for more complex environments, with no validation on real tasks.

[Source](https://openai.com/index/quantifying-generalization-in-reinforcement-learning)
