# Decoupled DiLoCo enables low-bandwidth, fault-tolerant distributed training

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-23

Google DeepMind's Decoupled DiLoCo builds on Pathways and DiLoCo, dividing training into asynchronously communicating compute islands whose failed units can drop out and later rejoin. The official report says Gemma 4 tests maintained greater cluster availability under failures without changing benchmark performance; a 12-billion-parameter model trained across four US regions at 2–5 Gbps more than 20 times faster than conventional synchronization, and TPU v6e and v5p could be mixed.

## Practical use

It provides an architecture and experimental reference for using idle or heterogeneous compute across regions, reducing wide-area bandwidth requirements, and isolating hardware failures.

## Evidence and limitations

The bandwidth and failure-scaling charts use simulated training, while other results come from official tests on particular models and infrastructure. They do not establish equivalent gains for arbitrary models, networks, or hardware combinations.

[Source](https://deepmind.google/blog/decoupled-diloco)
