# Gemma 4 Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived HTML](files/f4b5fc41a67aca50d64475d554dd3df2143ecc3e37188e31ed113329a4e556f5.html?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 2 April 2026

Google DeepMind's Gemma 4 open model card covers five variants—E2B, E4B, 12B Unified, 26B A4B (MoE), and 31B—spanning Dense and Mixture-of-Experts architectures. Models accept text and image input (E2B, E4B, and 12B natively support audio) and generate text, with context windows of 128K (small) to 256K (medium/large), pretraining data in 140+ languages, and a January 2025 knowledge cutoff. Architecture details include mixed local sliding-window and global attention with unified Keys/Values and p-RoPE on global layers, Per-Layer Embeddings (PLE) in E2B/E4B to reduce effective parameters, and an encoder-free unified 12B design projecting raw image patches and audio waveforms directly into the LLM embedding space. Reported instruction-tuned results include 31B at 85.2% MMLU Pro, 89.2% AIME 2026 without tools, 80.0% LiveCodeBench v6, and Codeforces ELO 2150; the 26B A4B has 25.2B total parameters with only 3.8B active, giving inference speed near a 4B model. The card also gives sampling parameters (temperature=1.0, top_p=0.95, top_k=64), thinking-mode control token (<|think|>), image token budgets (70–1120), 30-second audio and 60-second video limits, and states notable safety improvements over Gemma 3 (tested without safety filters).

## Practical use

Developers can use it to pick a Gemma 4 variant by deployment environment (phone/laptop/server) and to understand what PLE, MoE active parameters, and the encoder-free unified architecture mean in practice; sampling parameters, thinking-mode tokens, modality ordering, image token budgets, and audio/video limits can be applied directly to inference tuning.

## Evidence and limitations

Evaluation figures are Google-reported with no independent third-party replication; some audio benchmarks (CoVoST, FLEURS) exclude Chinese. HLE scores are low (19.5% for 31B without tools), long-context MRCR v2 128k tops out at 66.4%, safety gains are vendor self-assessed, and the January 2025 cutoff means outputs may be wrong or outdated.

[Source](https://ai.google.dev/gemma/docs/core/model_card_4)
