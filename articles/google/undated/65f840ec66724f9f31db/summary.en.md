---
article_id: 65f840ec66724f9f31db
source_content_hash: 99c73a89742c8ad8768ee2089cc3bc88d4bae705f299563695bdb40c4b788a5f
source_summary_hash: 70d900686ab36d76bcdf74a470edf167496dd71d5ea63093051e6370fd9e93f3
generated_at: '2026-11-16T15:51:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: PATHWAYS can achieve performance parity (∼ 100% accelerator utilization)
  with state-of-the-art systems
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:45+00:00'
  input_hash: cf9112db694ed1ec3c402fe63134d1edb03989baf59dc3877ec481f454e54aa8
---

# Pathways: Asynchronous Distributed Dataflow for ML

Pathways is a single-controller distributed dataflow system for orchestrating large-scale accelerators. It uses sharded dataflow graphs with asynchronous operators, coordinates cross-host communication via Plaque, and performs centralized gang scheduling and resource management per island, supporting virtual device slicing and execution across TPU pods; JAX programs can use it as a backend without modification. Key results: SPMD computation on 2048 TPUs reached about 100% accelerator utilization, matching multi-controller JAX; a 16-stage pipelined Transformer had throughput close to SPMD; a 3B model trained across 4 islands connected by datacenter networks matched single-island throughput (131.4k tokens/s); 64B/136B models across two islands reached about 97% of single-island throughput; in multi-tenant tests, concurrent client programs interleaved at millisecond granularity with no context-switch overhead.

## Practical use

Useful for understanding the design essentials of single-controller architectures in large-scale ML training systems: asynchronous parallel dispatch, centralized gang scheduling, sharded buffer abstractions, and virtual device resource management. It offers concrete reference data for designing distributed training frameworks, studying pipeline and sparse-computation execution overheads, or evaluating training across accelerator islands linked by datacenter networks.

## Evidence and limitations

Evaluations used Google TPUs (e.g., v3) and specific JAX/TF versions; GPU experiments were only microbenchmark comparisons with Ray v1.3 and PyTorch 1.8.1 on p3.2xlarge VMs, so differing hardware makes results not directly comparable. Performance conclusions come mainly from microbenchmarks and a limited set of real models (T5 family, 3B/64B/136B Transformers); data-dependent control flow and advanced multi-tenant policies (priorities, performance isolation) are unimplemented, and Plaque is Google-proprietary—the report notes that substituting open-source frameworks like Ray requires extra engineering to reach comparable performance.

[Source](https://arxiv.org/pdf/2203.12533)
