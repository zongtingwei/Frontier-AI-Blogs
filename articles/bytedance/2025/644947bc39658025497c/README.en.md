# Multi-SWE-bench: First Multilingual Code Fix Benchmark Open Source

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-04-14

ByteDance's Doubao (Seed) team open-sourced Multi-SWE-bench in April 2025, extending SWE-bench to cover Java, TypeScript, JavaScript, Go, Rust, C, and C++ for the first time. It includes 1,632 fix tasks from real GitHub issues across Easy, Medium, and Hard difficulty levels, built via repository filtering, PR collection, Docker environment setup, a three-stage testing pipeline, and cross-review by pairs among 68 annotators. Team experiments show that mainstream models generally achieve average fix success rates below 10% on languages other than Python, with success rates declining as task difficulty increases.

## Practical use

It can be used to evaluate LLMs' automated bug-fixing and cross-language generalization beyond Python; its five-stage data construction pipeline and Multi-SWE-RL's 4,723 reproducible instances serve as references for building code RL training environments; the paper, code, leaderboard, and dataset are all public.

## Evidence and limitations

Results come from the team's own reported experiments and reflect model capabilities at the time; instances cover only open-source repository scenarios in seven languages and do not represent all development tasks; data construction and evaluation were based on the models and toolchains available then.

[Source](https://seed.bytedance.com/en/blog/multi-swe-bench-first-multilingual-code-fix-benchmark-open-source)
