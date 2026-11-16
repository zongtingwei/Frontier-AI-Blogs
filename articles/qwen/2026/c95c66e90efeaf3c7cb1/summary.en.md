---
article_id: c95c66e90efeaf3c7cb1
source_content_hash: 260188fd0bd8cb4674add40d0d256c31cfd1616499bf0647fca2065c5ff609f1
source_summary_hash: b36aba2fdcbf72602fce1855c51332392c456665c5d22bd3cf8ce4cf45584de7
generated_at: '2026-11-16T08:45:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a native language world model that simulates agent environments across
  seven domains
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:50+00:00'
  input_hash: db03764e66faa0eddce9f55f3f9861e1afa733ab0c5382182680c14dc1a70961
---

# Qwen-AgentWorld: Language World Models for General Agents

Qwen-AgentWorld is a language world model trained with environment modeling as its objective (CPT→SFT→RL), with a single model covering seven agent interaction domains: MCP, Search, Terminal, SWE, Web, OS, and Android, using renderable code rather than pixels as observations in the GUI domain. The company reports that Qwen-AgentWorld-397B-A17B achieves the highest average score of 58.71 on the companion benchmark AgentWorldBench, exceeding GPT-5.4 (58.25). Two application paradigms are described: as a decoupled simulator enabling controllable Sim RL (MCPMark +12.3, WideSearch +16.3, with F1 of 50.3% on WideSearch vs 45.6% for Real RL), and as a unified agent foundation model where single-turn, tool-free LWM RL warmup transfers across seven benchmarks, three of which are fully out-of-domain (Claw-Eval +11.3, QwenClawBench +9.7, BFCL v4 +9.0).

## Practical use

Useful for the training recipe (turn-level information-theoretic loss masking, rejection-sampled reasoning trajectories, GSPO hybrid rewards), the AgentWorldBench evaluation pipeline, and the open-source Qwen-AgentWorld-35B-A3B (256K context, deployable with SGLang/vLLM) for agent RL environment simulation and agent foundation model pretraining.

## Evidence and limitations

Performance numbers are officially self-reported LLM-judged scores and depend on judge model quality; Sim RL and LWM transfer gains are validated mainly on the benchmarks listed and specific model scales, so they are preliminary rather than universal findings. The 397B-A17B model is not stated as open-source, and Sim RL effectiveness depends on sufficiently detailed initial states.

[Source](https://qwen.ai/blog?id=qwen-agentworld)
