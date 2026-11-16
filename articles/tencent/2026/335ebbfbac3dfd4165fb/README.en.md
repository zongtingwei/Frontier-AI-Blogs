# Hy3 Preview: Tencent Releases Open 295B-Parameter MoE Model

[Tencent Hunyuan blogs](../../../../indexes/en/tencent/README.md) · [Browse by year](../../../../indexes/en/tencent/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-23

Tencent released and open-sourced Hy3 preview, a 295B-parameter MoE model with 21B active parameters, supporting three inference modes and a 256K context window. It is the first model trained after Tencent rebuilt its pretraining and reinforcement learning infrastructure in February 2026. Officially reported gains cover STEM reasoning, in-context learning, instruction following, coding, and Agent benchmarks (e.g., SWE-bench Verified, BrowseComp), with conversation quality improved via URM (user feedback modeling) and RLHF; it is already integrated into Tencent products including Yuanbao, CodeBuddy, and Tencent Docs.

## Practical use

Readers can learn the model's architecture, benchmark coverage, deployment toolchain (open weights supporting vLLM and SGLang), and pricing (Tencent Cloud API plus personal token plans from 28 yuan/month), and developers can download the weights to independently verify its performance on coding agents and long-context tasks.

## Evidence and limitations

Benchmark scores, A/B tests, and company-reported efficiency figures (e.g., 54% lower first-token latency in CodeBuddy) are self-reported and not independently reproduced; the blog acknowledges known weaknesses such as poor recovery from tool-call errors and sensitivity to inference hyperparameters.

[Source](https://hunyuan.tencent.com/hy3-preview)
