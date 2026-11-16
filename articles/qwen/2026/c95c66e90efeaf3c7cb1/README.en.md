# Qwen-AgentWorld: Language World Models for General Agents

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-23

Qwen-AgentWorld is a language world model trained with environment modeling as its objective (CPT→SFT→RL), with a single model covering seven agent interaction domains: MCP, Search, Terminal, SWE, Web, OS, and Android, using renderable code rather than pixels as observations in the GUI domain. The company reports that Qwen-AgentWorld-397B-A17B achieves the highest average score of 58.71 on the companion benchmark AgentWorldBench, exceeding GPT-5.4 (58.25). Two application paradigms are described: as a decoupled simulator enabling controllable Sim RL (MCPMark +12.3, WideSearch +16.3, with F1 of 50.3% on WideSearch vs 45.6% for Real RL), and as a unified agent foundation model where single-turn, tool-free LWM RL warmup transfers across seven benchmarks, three of which are fully out-of-domain (Claw-Eval +11.3, QwenClawBench +9.7, BFCL v4 +9.0).

## Practical use

Useful for the training recipe (turn-level information-theoretic loss masking, rejection-sampled reasoning trajectories, GSPO hybrid rewards), the AgentWorldBench evaluation pipeline, and the open-source Qwen-AgentWorld-35B-A3B (256K context, deployable with SGLang/vLLM) for agent RL environment simulation and agent foundation model pretraining.

## Evidence and limitations

Performance numbers are officially self-reported LLM-judged scores and depend on judge model quality; Sim RL and LWM transfer gains are validated mainly on the benchmarks listed and specific model scales, so they are preliminary rather than universal findings. The 397B-A17B model is not stated as open-source, and Sim RL effectiveness depends on sufficiently detailed initial states.

[Source](https://qwen.ai/blog?id=qwen-agentworld)
