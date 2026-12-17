# Multi-SWE-bench: A Multilingual Code-Repair Benchmark

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-04-14

Multi-SWE-bench extends real GitHub issue repair to Java, TypeScript, JavaScript, Go, Rust, C, and C++, with 1,632 difficulty-graded samples containing repair patches and reproducible Docker test environments. Construction used five stages of screening and testing, followed by dual annotation and cross-checking involving 68 annotators. In the team's experiments, average repair success rates in languages other than Python were generally below 10%; the accompanying Multi-SWE-RL release provided 4,723 reproducible instances.

## Practical use

It supports comparisons of models' ability to locate and repair real defects across languages and provides environments, automatic evaluation, and tooling for reinforcement learning with coding agents.

## Evidence and limitations

The success rates come from the team's experiments and cannot be generalized to every model. Seven languages and filtered GitHub PRs do not cover all software-engineering settings, while additional languages and community expansion were future plans at publication.

[Source](https://seed.bytedance.com/en/blog/multi-swe-bench-first-multilingual-code-fix-benchmark-open-source)
