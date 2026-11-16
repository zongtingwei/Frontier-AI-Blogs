---
article_id: 69f88013cb608ab64a96
source_content_hash: a455a4f88cb1e99d1598ea995d01794778c4e8fe89b4a7a7544198f47e59678d
source_summary_hash: 8ba1240b87029b650ea2608b13d31ff0e6b120c0a620378f59a9ac033a0d64f1
generated_at: '2026-11-16T15:51:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'with millions of simulated chips

  with strictly zero global downtime, while maintaining competitive model performance
  across text and'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:46+00:00'
  input_hash: 4fd74f2669b2cc0ce25c61d99165cb358234c4b8a26614ead0f7bb2793da7bc0
---

# Decoupled DiLoCo: A Technical Report on Resilient Distributed Pre-training

Google DeepMind and Google Research propose Decoupled DiLoCo, which breaks tightly coupled SPMD pre-training into independent asynchronous learners, each training locally with an inner optimizer (e.g., AdamW), while a CPU-based central synchronizer aggregates parameter shards asynchronously using a minimum quorum (K), adaptive grace windows, and token-weighted dynamic merging; the outer optimizer is SGD with Nesterov momentum plus a proposed Radial-Directional Averaging (RDA). Chaos engineering was tested via discrete event simulation (synthetic event tapes): at 1-year per-chip MTBI and up to 2.4 million simulated chips, M=16 learners achieved 86% goodput versus 40% for elastic data parallelism. Real ML experiments used custom Gemma 4 models (dense 2B/5B/9B and MoE 2.8B/3.8B) with P=24 shards, H=24-step sync intervals, τ=2-step overlap, and greedy-bin-packed balanced tensor sharding; results show Decoupled DiLoCo roughly matches data-parallel baselines on text and vision benchmarks without harming later post-training, and supports opportunistic compute harvesting and heterogeneous TPUv5e/TPUv5p training.

## Practical use

Useful for distributed training system engineers learning how minimum quorum, token-weighted merging, adaptive grace windows, and balanced tensor sharding limit the blast radius of failures to a single learner; the report also provides reusable system details including bandwidth analysis (two orders of magnitude lower with int4 compression), deterministic replay via event tapes, Chandy-Lamport consistent checkpointing, and learner recovery protocols.

## Evidence and limitations

The large-scale goodput figures (e.g., 2.4M chips) come from discrete event simulation; physical deployment was around thousand-scale chips with proportionally scaled batches. ML results are based on custom Gemma models up to 9B parameters with specific token budgets, with M=16 showing slight degradation at small token budgets; the report is self-reported by Google and post-training used a lightweight Gemma 4 recipe, so results may not generalize to other models or larger scales.

[Source](https://arxiv.org/pdf/2604.21428v1)
