# DeepMind Uses Unity and dm_env_rpc for Reproducible Research Environments

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-11-18

The blog describes DeepMind’s use of Unity at the time to build varied research environments, citing its physics simulation, modern rendering, C# scripting, multiplatform support, and continued development. Rather than using ML-Agents, which targets turning existing games into learning environments, the team used dm_env_rpc for heterogeneous environments at scale. Unlike conventional games, the research setup optimized throughput rather than latency, ran multiple instances, and tolerated garbage-collection stalls; dm_env_rpc defined the environment-agent data boundary, while Docker packaging of precompiled binaries reduced reproduction problems caused by compiler or operating-system differences.

## Practical use

It offers engineering considerations for selecting simulation engines, designing multi-instance reinforcement-learning interfaces, and releasing containerized environments for independent experimental verification.

## Evidence and limitations

The article explains DeepMind’s own engineering choices without quantitative comparisons showing Unity’s superiority. Containerization was described as more reliable than source release alone, not as eliminating all reproducibility differences or validating research conclusions.

[Source](https://deepmind.google/blog/using-unity-to-help-solve-intelligence)
