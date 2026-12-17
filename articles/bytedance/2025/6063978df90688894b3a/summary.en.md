---
article_id: 6063978df90688894b3a
source_content_hash: 25eeef5b65763245c1934446247e5eaefeb0692f60ed986a3754266e14a582ff
source_summary_hash: ae522912e2ce559a2a5ba94ebcfed330b103654cce9f99460a61b36d389e1582
generated_at: '2026-12-17T05:37:35+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: COMET is a communication optimization system for MoE models that enhances
  large-scale model training
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:37:35+00:00'
  input_hash: d562fd59cc2c5691bff72be15aa983d49d2ec2500468fb812c4162506ea991fd
---

# COMET Open-Sourced: Fine-Grained Computation-Communication Overlap for MoE

COMET uses shared-tensor decomposition and computation rescheduling to align MoE computation and communication at Token granularity, while thread-block isolation and dynamic load balancing reduce pipeline bubbles. The team reports 31.8%–44.4% lower end-to-end forward latency for models including Mixtral-8x7B and Qwen2-MoE on an eight-GPU H800 cluster, and average single-layer speedups of 1.28×–2.37×. Its core C++/CUDA and Python code was open-sourced at the time, with support for TP, EP, and hybrid parallelism and potential combination with DualPipe and UltraMem.

## Practical use

The work provides an implementation reference for operator fusion, NVSHMEM communication, GPU thread-block resource allocation, and communication hiding across parallel strategies in large-scale MoE training.

## Evidence and limitations

The speedups, millions of GPU hours saved, and deployment across tens of thousands of GPUs are team-reported. Results depend on models, inputs, parallel strategies, and environments such as NVLink or PCIe; the MLSys 2025 scores of 5/5/5/4 do not guarantee universal production gains.

[Source](https://seed.bytedance.com/en/blog/comet-has-been-deployed-in-large-scale-clusters-saving-millions-of-gpu-hours-moe-communication-optimization-technology-comet-is-now-open-source)
