---
article_id: 0b6bcf230e75c7172c55
source_content_hash: e08855c89e4ec6c696f6f11a47bf868151a959504fb0599bd005ef9dbfe432da
source_summary_hash: 8d468964a8b80e7b7b6e2ee8930b760981b8f5273169265bbf8c9a213dad374a
generated_at: '2026-11-16T15:49:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'achieves the highest overall average (58.71),

  surpassing GPT-5.4 (58.25)'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: fb5dd07707d1b7fa335d62a483c5fa96bda8c16aaadaf40f419597ac329a4a5e
---

# Qwen-AgentWorld: Language World Models for General Agents

The Qwen-AgentWorld technical report introduces two language world models (35B-A3B and 397B-A17B), described as the first able to simulate 7 agent environment types (MCP, Search, Terminal, SWE, Android, Web, OS), using accessibility trees and UI view hierarchies instead of pixels for GUI domains. Training uses over 10 million environment interaction trajectories with a three-stage pipeline (CPT for environment knowledge injection, SFT for next-state prediction, RL with mixed rubric and rule rewards) plus data processing such as information-theoretic loss masking and rejection sampling (7,094 kept from 10,025 candidate queries). The authors build AgentWorldBench from real interactions of 5 frontier models on 9 benchmarks (e.g., Terminal-Bench 1.0 & 2.0, OSWorld-Verified), totaling 2,170 samples scored on Format, Factuality, Consistency, Realism, and Quality; Qwen-AgentWorld-397B-A17B scores 58.71 overall, above GPT-5.4's 58.25, leading clearly in text domains (Terminal 57.73 vs 53.69) but ranking fifth in GUI (59.69) behind Claude Opus models, with Search hardest for all models (max 37.82). Two application paradigms are validated: as a decoupled environment simulator, Sim RL on 4k simulated OpenClaw environments improves Claw-Eval by +4.3, controllable perturbation lifts MCPMark by +12.3 and WideSearch F1 Item by +16.29, and fully simulated search worlds reach F1 Item 50.3% versus 45.6% with real search engine training; as a unified agent base model, single-turn no-tool LWM RL warmup yields gains on 7 benchmarks including +11.3 on Claw-Eval, +9.7 on QwenClawBench, and +9.0 on BFCL v4, all absent from training. RL raises environment prediction accuracy from 69.9% to 78.3%, but Factuality remains the lowest dimension.

## Practical use

Useful for learning a complete language world model training recipe (CPT→SFT→RL, loss masking, reward design, anti-reward-hacking measures), the construction and judging protocol of an LWM benchmark, and concrete experimental setups and results for Sim RL environment scaling and agent warmup pretraining.

## Evidence and limitations

Evaluation relies on LLM-judge rubric scoring, so absolute scores depend on judge strictness (the report finds systematic score shifts across judges, with only rankings consistent, Spearman ρ=0.92–0.99); the report itself states the model loses to multimodally pretrained frontier models in GUI domains. Sim RL gains require sufficiently detailed initial states and are nearly ineffective without control instructions (Tool Decathlon even dropped from 32.4 to 31.5); downstream benchmark results are self-reported, and some benchmarks (e.g., SWE-Bench Pro) were evaluated with internal modifications.

[Source](https://arxiv.org/pdf/2606.24597)
