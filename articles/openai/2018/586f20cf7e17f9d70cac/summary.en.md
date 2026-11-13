---
article_id: 586f20cf7e17f9d70cac
source_content_hash: 030f54911cf09ce28d33d555bdb0ec82507d82a81bff51bf8a957a640132d121
source_summary_hash: 715eed2918a6577b5858afca2b069fa38ece13016cc5ea08e4ad89399d76ee32
generated_at: '2026-11-13T10:50:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: In unfamiliar states it’s hard to guess the output, and hence the reward
  is high.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:59+00:00'
  input_hash: 411b8082b09385ed1a1853f66a5cc783cdbf9056cf45edfc9f95a8a41b69272f
---

# Reinforcement learning with prediction-based rewards

The article introduces Random Network Distillation (RND), which rewards novel states via the prediction error of predicting the output of a fixed random network on the current observation, combined with game score to train agents. OpenAI reported a mean return of 10,000 across nine large-scale runs on Montezuma's Revenge, and in a separate set of longer runs one reached 17,500 and passed the first level. The article also distinguishes pure curiosity-driven learning from RND and discusses interference from randomness and implementation details affecting results.

## Practical use

A reference for designing exploration bonuses for sparse-reward tasks, showing how to measure novelty with a deterministic prediction target and how to separately estimate intrinsic and extrinsic reward values.

## Evidence and limitations

RND's main game scores used extrinsic reward and cannot be treated as purely reward-free learning. Level completion occurred in only some runs, and performance depended on scale, training duration, and engineering details.

[Source](https://openai.com/index/reinforcement-learning-with-prediction-based-rewards)
