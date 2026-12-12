---
article_id: d936d4bc66f1e1a03ade
source_content_hash: 503ed868ad53b15c20dabbf6e05265c5a2e879d781c56c338334627a89a400df
source_summary_hash: 720dcc6f842acf3d5cd3599f881a87821fbbcf06fbdbae1b0e2f6656d3d96188
generated_at: '2026-12-11T03:20:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a video world model with an 8B diffusion backbone that supports free-form
  text
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:21:18+00:00'
  input_hash: a3310704d3dfe62cfed1611a576145e059d625ddf760fcfa38b8e3291f1830dd
---

# Hy-Nomas: Towards Free-form Interactive World Generation

Tencent's Hunyuan team introduces Hy-Nomas, an 8B-parameter video world model built on HunyuanVideo 1.5 that supports multi-turn free-form text instructions interleaved with continuous camera control. It generates variable-length segments autoregressively with a DiT backbone, passing history via KV cache, and aligns structured JSON video annotations (subject IDs, timestamped actions, camera motion labels) through action-aware causal attention, injects ViPE camera trajectories via per-block cross-attention, and uses a VLM Prompt Enhancer fine-tuned from Qwen3.8-27B to turn user input and history into structured prompts for the next segment. Training runs in five stages from latent-space adaptation (DCAE-V, 32x spatial compression) and causal/action-aware CPT with context extended from 180K to 360K tokens, through camera-conditioned CPT, high-quality annealing with Kimi K3 annotations, Segment Forcing, and distillation to 4 NFE per segment; on the team's 280-case Hy-Nomas-Bench, human pairwise evaluation shows it beats Happy Oyster and LingBot-World v2 on text interaction and hybrid control, has a smaller camera-control edge, matches Happy Oyster on spatial memory, and trails Genie 3 (13.3% win / 30.0% loss net win rate).

## Practical use

The report documents a complete engineering pipeline for interactive world models: data annotation, causal attention design, training curriculum, long-sequence infrastructure (360K-token sequence parallelism with FLOPs-balanced packing), and single-GPU 4090 inference optimization (INT8, SWA, CPU offload). Open weights, code, and benchmark are released, along with a LoRA adaptation workflow (train on the non-distilled base model, then merge into the distilled model) reusable for world-model research and customization.

## Evidence and limitations

Evaluation relies on the team's own Hy-Nomas-Bench with human pairwise judgments (3 annotators per pair), and some benchmarks omit capabilities due to other models' API restrictions; spatial memory still trails Genie 3, sparse-attention inference optimizations may introduce gradual drift across multi-segment generation, and the LoRA example shows camera control can regress due to insufficient SFT data diversity. Some cited references are dated 2026, per the report's own framing.

[Source](https://raw.githubusercontent.com/Tencent-Hunyuan/Hy-Nomas/main/Hy_Nomas_Tech_Report.pdf)
