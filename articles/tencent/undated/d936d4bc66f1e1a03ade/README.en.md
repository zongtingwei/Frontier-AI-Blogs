# Hy-Nomas: Towards Free-form Interactive World Generation

[Tencent Hunyuan reports](../../../../indexes/en/tencent/reports.md) · [Archived PDF](files/6f23e40e17a5dd56853743789104c634675526ec15a0121014ad3c75cf5d67d4.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

Tencent's Hunyuan team introduces Hy-Nomas, an 8B-parameter video world model built on HunyuanVideo 1.5 that supports multi-turn free-form text instructions interleaved with continuous camera control. It generates variable-length segments autoregressively with a DiT backbone, passing history via KV cache, and aligns structured JSON video annotations (subject IDs, timestamped actions, camera motion labels) through action-aware causal attention, injects ViPE camera trajectories via per-block cross-attention, and uses a VLM Prompt Enhancer fine-tuned from Qwen3.8-27B to turn user input and history into structured prompts for the next segment. Training runs in five stages from latent-space adaptation (DCAE-V, 32x spatial compression) and causal/action-aware CPT with context extended from 180K to 360K tokens, through camera-conditioned CPT, high-quality annealing with Kimi K3 annotations, Segment Forcing, and distillation to 4 NFE per segment; on the team's 280-case Hy-Nomas-Bench, human pairwise evaluation shows it beats Happy Oyster and LingBot-World v2 on text interaction and hybrid control, has a smaller camera-control edge, matches Happy Oyster on spatial memory, and trails Genie 3 (13.3% win / 30.0% loss net win rate).

## Practical use

The report documents a complete engineering pipeline for interactive world models: data annotation, causal attention design, training curriculum, long-sequence infrastructure (360K-token sequence parallelism with FLOPs-balanced packing), and single-GPU 4090 inference optimization (INT8, SWA, CPU offload). Open weights, code, and benchmark are released, along with a LoRA adaptation workflow (train on the non-distilled base model, then merge into the distilled model) reusable for world-model research and customization.

## Evidence and limitations

Evaluation relies on the team's own Hy-Nomas-Bench with human pairwise judgments (3 annotators per pair), and some benchmarks omit capabilities due to other models' API restrictions; spatial memory still trails Genie 3, sparse-attention inference optimizations may introduce gradual drift across multi-segment generation, and the LoRA example shows camera control can regress due to insufficient SFT data diversity. Some cited references are dated 2026, per the report's own framing.

[Source](https://raw.githubusercontent.com/Tencent-Hunyuan/Hy-Nomas/main/Hy_Nomas_Tech_Report.pdf)
