# Paving the way for agents in biology

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-08

Using NCBI Virus sequence retrieval, the article shows how biological data infrastructure affects agent reliability: VirBench contains 120 queries covering 40 pathogens, tested systems averaged 16.9% to 91.3% accuracy, and repeated runs produced different results. Adding gget virus, a deterministic tool that coordinates multiple interfaces and handles pagination and filtering, lifted all systems above 90% accuracy, up to 99.7%, and greatly reduced run-to-run variation. Case studies further show that missed sequences can change estimates of outbreak origin timing and analyses of antibody target region variation.

## Practical use

Offers a research reference for building biological data agents: wrap query semantics, complete pagination, metadata handling, and auditable logs into deterministic tools, and separately validate how retrieval results affect downstream analyses.

## Evidence and limitations

The results come from a specific virus database, query set, and model configurations, and cannot be generalized to all biological tasks. The antibody target analysis was not a therapeutic experiment, and near-100% retrieval accuracy does not make the full research workflow reliable.

[Source](https://www.anthropic.com/research/agents-in-biology)
