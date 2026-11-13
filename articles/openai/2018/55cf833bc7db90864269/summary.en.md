---
article_id: 55cf833bc7db90864269
source_content_hash: c928f54f9e09f6ffe6992b99fd7ad74376cfd3a4455a0ed8fb5d8b4161a0c767
source_summary_hash: 2c2f3b2e77d5b9d739fbe5f290b6520e3ba0325078bb220beed49134002e9050
generated_at: '2026-11-13T10:50:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: There is a “bend” in the curve in the middle, and the gradient noise
  scale predicts
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:59+00:00'
  input_hash: 4e3797ede62fcfd156061ca49a16beec4eb6d553cd1bf709754c59ca5d6f9f07
---

# How AI training scales

The article reports that the gradient noise scale approximately predicts the largest useful batch size in neural network training, validated with experiments varying batch sizes on image recognition, language modeling, Atari, and Dota tasks. The metric helps locate the turning point where gains trade off between training time and total compute; experiments also observed that the noise scale generally increases as training progresses and harder tasks can accommodate larger batches, from which the authors infer that future training may be further parallelized.

## Practical use

Provides guidance for choosing batch sizes, planning data-parallel compute, and reducing costly hyperparameter tuning, helping judge whether adding parallel resources will still meaningfully shorten training time.

## Evidence and limitations

The prediction is an approximate relationship, and experiments tuned learning rates separately for different batch sizes. Evidence that stronger models parallelize more easily is still preliminary, and future growth in compute and capability is an inference, not a guarantee.

[Source](https://openai.com/index/how-ai-training-scales)
