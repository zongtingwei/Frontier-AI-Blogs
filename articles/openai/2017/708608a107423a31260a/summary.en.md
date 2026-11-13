---
article_id: 708608a107423a31260a
source_content_hash: df95c31fc8afcd1f3ded4c1ce4ff64b2d45823e23c52b3df53520a0b8a2e5793
source_summary_hash: 77bd5ce5611b74a80e15d5d2a1c47dc997805a9cec3a4aa17850b6f38547a0fc
generated_at: '2026-11-13T15:53:28+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Our approach discretizes the state space with a hash function
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:13+00:00'
  input_hash: ce626cac74fd538e31631ddcbb3fdb61ac2517e465eaad8e3f9ed8f9fef9476d
---

# Improving Exploration in Deep Reinforcement Learning with Hash-Based Counts

The report extends classic visit-count exploration to continuous and high-dimensional state spaces by hashing similar states to the same code and adding a reward inversely proportional to the square root of the visit count, using environment plus exploration rewards during training but only environment rewards for evaluation; representations include random-projection SimHash, hand-designed BASS image features, and an autoencoder with noise and binarization constraints whose learned codes are further reduced for counting. All main experiments use TRPO: SimHash achieved nonzero returns on all four sparse-reward continuous-control tasks while the Gaussian action-noise baseline failed on all four, and compared with VIME it performed similarly on MountainCar, better on SwimmerGather, and worse on HalfCheetah; after 50 million time steps on six Atari games, the autoencoder approach scored 5214 on Frostbite versus 2869 for the baseline, but BASS scored only 238 on Montezuma’s Revenge versus 3439 for the comparison pseudo-count method. Supplementary experiments show that hash granularity, reward coefficients, and task-relevant features affect results, with overly fine codes treating irrelevant changes as novel states and excessive exploration rewards overwhelming task rewards, so the report establishes a useful baseline on selected benchmarks of its time rather than general optimality in high-dimensional settings.

## Practical use

The method offers a sparse-reward reinforcement-learning exploration baseline for comparing how raw observations, hand-designed features, and learned representations affect state counting. Its granularity and reward-coefficient experiments also help analyze exploration diverted by irrelevant novelty.

## Evidence and limitations

Main experiments cover only four continuous-control tasks and six Atari games, with most image experiments using five random seeds and the autoencoder approach using three. Cross-algorithm comparisons are also affected by differences in policy optimization and experience reuse, while continued autoencoder updates may change the codes, preventing direct application of theoretical guarantees for classic tabular count methods.

[Source](https://arxiv.org/pdf/1611.04717)
