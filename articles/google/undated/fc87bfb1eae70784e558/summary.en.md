---
article_id: fc87bfb1eae70784e558
source_content_hash: 8c4ff003c9f1136ca5e66eee79638b1f72cc12f3273917eb9c48213b5c16cce1
source_summary_hash: bee1dbb1ed2b5aefd301e571f40c2b8d91cc113e9b322f0c15104938b1d0a383
generated_at: '2026-11-16T15:51:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Gemma 4 models are multimodal, handling text and image input (with
  audio supported on E2B, E4B, and 12B models) and generating text output
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:43+00:00'
  input_hash: b7748362491fcd4b74f06503336da1fa436c6d9e52c881741bda795098b27d92
---

# Gemma 4 Model Card

Google DeepMind's Gemma 4 open model card covers five variants—E2B, E4B, 12B Unified, 26B A4B (MoE), and 31B—spanning Dense and Mixture-of-Experts architectures. Models accept text and image input (E2B, E4B, and 12B natively support audio) and generate text, with context windows of 128K (small) to 256K (medium/large), pretraining data in 140+ languages, and a January 2025 knowledge cutoff. Architecture details include mixed local sliding-window and global attention with unified Keys/Values and p-RoPE on global layers, Per-Layer Embeddings (PLE) in E2B/E4B to reduce effective parameters, and an encoder-free unified 12B design projecting raw image patches and audio waveforms directly into the LLM embedding space. Reported instruction-tuned results include 31B at 85.2% MMLU Pro, 89.2% AIME 2026 without tools, 80.0% LiveCodeBench v6, and Codeforces ELO 2150; the 26B A4B has 25.2B total parameters with only 3.8B active, giving inference speed near a 4B model. The card also gives sampling parameters (temperature=1.0, top_p=0.95, top_k=64), thinking-mode control token (<|think|>), image token budgets (70–1120), 30-second audio and 60-second video limits, and states notable safety improvements over Gemma 3 (tested without safety filters).

## Practical use

Developers can use it to pick a Gemma 4 variant by deployment environment (phone/laptop/server) and to understand what PLE, MoE active parameters, and the encoder-free unified architecture mean in practice; sampling parameters, thinking-mode tokens, modality ordering, image token budgets, and audio/video limits can be applied directly to inference tuning.

## Evidence and limitations

Evaluation figures are Google-reported with no independent third-party replication; some audio benchmarks (CoVoST, FLEURS) exclude Chinese. HLE scores are low (19.5% for 31B without tools), long-context MRCR v2 128k tops out at 66.4%, safety gains are vendor self-assessed, and the January 2025 cutoff means outputs may be wrong or outdated.

[Source](https://ai.google.dev/gemma/docs/core/model_card_4)
