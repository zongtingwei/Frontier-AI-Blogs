---
article_id: 6063978df90688894b3a
source_content_hash: 4612f1314f837a01e713cb29e4d0c5b724a7d9830cfd29f2027a5677055683f6
source_summary_hash: 03fd43a09899c37f057c0e9aa028b6e7d4b6b376b8b259d531b45c3e3bf6a071
generated_at: '2026-11-16T13:05:19+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: By leveraging fine-grained computation-communication overlapping, COMET
  achieves up to 1.96× speedup per layer
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:05:19+00:00'
  input_hash: 63b819d1e0845daa7aa3fc9b90ff32901c7c227dc55480c3473198356e21d9a8
---

# COMET: Open-Sourced MoE Communication Optimization for Large-Scale Deployment

The Doubao (Seed) team presents COMET, which reduces communication waits in distributed MoE training through shared-tensor decomposition and rescheduling, fine-grained computation-communication overlap, thread-block isolation, and dynamic load balancing. The blog reports up to 1.96× single-layer speedup and 1.71× average end-to-end efficiency improvement, plus a 31.8%–44.4% forward-latency reduction for Mixtral-8x7B and Qwen2-MoE in an eight-H800 experiment.

## Practical use

It is useful for studying or implementing MoE training systems with TP, EP, and hybrid parallelism, including token-level overlap, NVSHMEM/CUTLASS integration, and plug-and-play deployment.

## Evidence and limitations

The speed results depend on particular models, hardware, inputs, and parallel configurations. GPU-hour savings in production clusters are team-reported and should not be extrapolated directly to other environments. Actual compatibility and performance of the open-source code require independent testing.

[Source](https://seed.bytedance.com/en/blog/comet-has-been-deployed-in-large-scale-clusters-saving-millions-of-gpu-hours-moe-communication-optimization-technology-comet-is-now-open-source)
