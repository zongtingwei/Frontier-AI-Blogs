# Supercomputer networking to accelerate large scale AI training

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-05

OpenAI developed the MRC network protocol with several hardware and cloud partners and released its specification through the Open Compute Project. MRC combines multi-plane topologies, adaptive group multipath packet spraying, loss handling, and SRv6 source routing to reduce congestion and route around failures at microsecond scale, enabling two-layer switching fabrics for networks of hundreds of thousands of GPUs. OpenAI reports it was deployed on its largest GB200 training cluster and maintained training continuity through some link flaps and switch maintenance events.

## Practical use

Useful for studying network design for large-scale synchronous training, particularly how endpoint-managed failure bypass, a static control plane, and multipath transport jointly reduce tail latency and maintenance disruptions.

## Evidence and limitations

Results come from official deployment experience and depend on protocol-capable NICs, switches, and topologies. The article gives no unified end-to-end training speedup or energy-saving figures, and some failures still cause temporary slowdowns.

[Source](https://openai.com/index/mrc-supercomputer-networking)
