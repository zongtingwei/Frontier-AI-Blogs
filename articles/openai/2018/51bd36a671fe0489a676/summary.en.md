---
article_id: 51bd36a671fe0489a676
source_content_hash: 08f1393ee2d29f1ee37759d12f80bec7cca9c1ed1b45f6e311a6785e12d45874
source_summary_hash: cead78b6949ef380950159d77686accf75de6fc85e986daf3d9271b6718bec3f
generated_at: '2026-11-13T10:50:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Curiosity is a type of intrinsic reward function which uses prediction
  error as reward signal.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: 80e6556b7db5d71e7c075bdfff88ed5ea913480f823148c46b17f735fb873e92
---

# Large-scale study of curiosity-driven learning

The summary describes a large-scale study of pure curiosity-driven RL across 54 standard benchmark environments, using prediction error as an intrinsic reward signal without external rewards. The study reported that this objective aligned with hand-engineered score objectives on many games; random features already supported performance on many benchmarks, but learned features appeared to generalize better to new levels. It also noted limits of prediction-based rewards in stochastic environments.

## Practical use

A reference for reducing hand-designed reward engineering, and a reminder that when comparing feature spaces one should check task scores, generalization to new environments, and interference from stochasticity together.

## Evidence and limitations

Only a summary was provided, without per-environment scores or statistical uncertainty. Alignment with task objectives was observed on many games only and cannot be generalized to curiosity rewards universally equaling task objectives.

[Source](https://openai.com/index/large-scale-study-of-curiosity-driven-learning)
