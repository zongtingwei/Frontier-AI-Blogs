# Pathways: Asynchronous Distributed Dataflow for ML

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/3b490caa41d395159f050e9f057bb8a2024f7b6a874d429d9242a200826eb4e2.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

Pathways is a single-controller distributed dataflow system for orchestrating large-scale accelerators. It uses sharded dataflow graphs with asynchronous operators, coordinates cross-host communication via Plaque, and performs centralized gang scheduling and resource management per island, supporting virtual device slicing and execution across TPU pods; JAX programs can use it as a backend without modification. Key results: SPMD computation on 2048 TPUs reached about 100% accelerator utilization, matching multi-controller JAX; a 16-stage pipelined Transformer had throughput close to SPMD; a 3B model trained across 4 islands connected by datacenter networks matched single-island throughput (131.4k tokens/s); 64B/136B models across two islands reached about 97% of single-island throughput; in multi-tenant tests, concurrent client programs interleaved at millisecond granularity with no context-switch overhead.

## Practical use

Useful for understanding the design essentials of single-controller architectures in large-scale ML training systems: asynchronous parallel dispatch, centralized gang scheduling, sharded buffer abstractions, and virtual device resource management. It offers concrete reference data for designing distributed training frameworks, studying pipeline and sparse-computation execution overheads, or evaluating training across accelerator islands linked by datacenter networks.

## Evidence and limitations

Evaluations used Google TPUs (e.g., v3) and specific JAX/TF versions; GPU experiments were only microbenchmark comparisons with Ray v1.3 and PyTorch 1.8.1 on p3.2xlarge VMs, so differing hardware makes results not directly comparable. Performance conclusions come mainly from microbenchmarks and a limited set of real models (T5 family, 3B/64B/136B Transformers); data-dependent control flow and advanced multi-tenant policies (priorities, performance isolation) are unimplemented, and Plaque is Google-proprietary—the report notes that substituting open-source frameworks like Ray requires extra engineering to reach comparable performance.

[Source](https://arxiv.org/pdf/2203.12533)
