# Google's Newest TPUs: 8tx and 8i Max, Built for the Agentic Era

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-09

The blog introduces two additions to the eighth-generation TPU portfolio: TPU 8tx for secure and confidential inference, which protects in-use data and model weights at the hardware layer, paired with 5th Generation AMD EPYC CPUs and delivering up to 2x lower latency than TPU 8t; and TPU 8i Max, which combines two TPU 8i chips to double compute, SRAM, and HBM bandwidth for million-token context workloads and the highest compute density per rack. Four TPU systems ship in one year, alongside open-sourcing of TorchTPU, TPU Sync, and the XLA Serving Engine.

## Practical use

Explains Google's system-level modular TPU design approach, plus concrete technical options for confidential computing, long-context inference, and GKE dynamic slicing (up to 5x faster job startup), with benchmark results (InferenceX, AgentX).

## Evidence and limitations

Performance figures come from Google's own claims and third-party SemiAnalysis benchmarks, i.e., vendor-reported results rather than user measurements. Agent Compute Engine is introduced as new software; its open-source status is not stated.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/global-network/tpu-8i-max-and-8tx)
