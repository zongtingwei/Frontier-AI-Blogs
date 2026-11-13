# Garçon: Infrastructure for Distributed Model Interpretability Research

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The article describes Garçon, Anthropic's tooling for interpretability research, which lets researchers connect to models running across multiple machines from notebooks or scripts to read activations, modify internal tensors, and run ablation and gradient analyses. Its probe interface supports server-side computation and persistent statistics, reducing data transfer in large-scale experiments. The system also shortens experiment startup waits via shared persistent model services, combining interactive exploration with multi-GPU compute.

## Practical use

Offers design references for large-model research tooling: on-demand activation collection, server-side aggregation, a unified remote interface, and tradeoffs between flexibility and communication overhead.

## Evidence and limitations

The implementation is tightly coupled to Anthropic's own model code and distributed infrastructure, so it cannot be treated as directly deployable general-purpose software; the paper provides no systematic performance benchmarks.

[Source](https://transformer-circuits.pub/2021/garcon/index.html)
