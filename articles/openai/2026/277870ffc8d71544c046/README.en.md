# Scaling Git at OpenAI

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-02

The article describes Pando, the Git backend OpenAI built for agentic parallel development: it coordinates writes independently per branch, stores immutable packfiles in object storage, and scales read throughput through file reuse, regional caching, and background merges. The system preserves Git protocol and client compatibility but gives up unified point-in-time snapshots of repository-wide references. OpenAI reports it cut median push latency by nearly 80% in its internal monorepo, which moves nearly a petabyte of Git data per day.

## Practical use

Offers a concrete reference for large-repository infrastructure design, showing how consistency trade-offs, cache reuse, and layered merging can ease multi-agent concurrent read/write bottlenecks.

## Evidence and limitations

The performance figures come from OpenAI's internal deployment, with some comparisons to other architectures done via simulation. Cross-branch reads are not guaranteed a single point-in-time view, reused files can add redundant transfer, and the gains depend on workload.

[Source](https://openai.com/index/scaling-git-at-openai)
