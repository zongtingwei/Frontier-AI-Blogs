---
article_id: bd6a455634bb9563f62b
source_content_hash: 8a4108464bba1e1c7e990720bdb0673a749cf6fb5e192576001fe72c7f30eef1
source_summary_hash: 1f82f59fa0838bcdc32be86fce0f778d578f29b6627fa903ea2ac12e91487259
generated_at: '2026-11-16T08:45:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: achieved accuracies of 79.4% on AIME25 and 81.2% on AIME24, outperforming
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:56+00:00'
  input_hash: fb4d7ccb2b55aad899eafcc312ae231414ec6b298331e08a0c743b10fbb739fe
---

# POLARIS: ByteDance Seed's Open-Source RL Recipe Lets Qwen3-4B Approach a 235B Model on Math Reasoning

ByteDance Seed, with the University of Hong Kong and Fudan University, released the POLARIS reinforcement learning method, whose core idea is customizing data and hyperparameters to a specific model. Key elements: building and dynamically updating a hard-problem data distribution (53K items filtered from DeepScaleR-40K and AReaL-boba-106k), initializing from a 'controlled exploration zone' with staged dynamic sampling temperature adjustment (1.4 for Qwen3-4B), YaRN (factor 1.5) for length extrapolation, and training directly at maximum length (40K) rather than short-to-long. After just 700 RL steps, Qwen3-4B reached 79.4% on AIME25 and 81.2% on AIME24, surpassing some larger closed-source models; YaRN raised accuracy on answers over 32K tokens from 26% to over 50%.

## Practical use

Readers can reuse the open-sourced configurations for data construction, dynamic temperature adjustment, YaRN length extrapolation, and staged training-length choices for small-model RL math training; training scripts, data, and models are on GitHub and Hugging Face.

## Evidence and limitations

Results come from officially reported evaluations on five reasoning benchmarks such as AIME24/25, mainly covering Qwen3-4B, Qwen3-1.7B, and DeepSeek-R1-Distill-Qwen-7B. Conclusions on temperature zoning and training-length strategies derive from experiments and may need recalibration for other models, so they are not universally optimal.

[Source](https://seed.bytedance.com/en/blog/seed-s-open-source-rl-recipe-makes-4b-model-rival-235b-on-math-reasoning)
