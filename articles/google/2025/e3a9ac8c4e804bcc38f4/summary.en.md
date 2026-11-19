---
article_id: e3a9ac8c4e804bcc38f4
source_content_hash: 5347f30a0b836660f518f015178256699353f57a518cc67a3d48aa3cd770fb71
source_summary_hash: 294885bd44277195dcdd361c9113c6a1ffc0b180fcb0da0d8e8c48e793fbd6b3
generated_at: '2026-11-19T05:33:01+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: adapting a pretrained decoder-only model into an encoder-decoder model,
  and extends it from text-only regime to multimodal based on the Gemma 3
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:34:20+00:00'
  input_hash: f8c865fda059e55cfae90492c327440e8105ae6b60c9dc7f4f0110348938ea46
---

# T5Gemma 2: Seeing, Reading, and Understanding Longer

T5Gemma 2 is a Google DeepMind family of lightweight open encoder-decoder models adapted from decoder-only Gemma 3 checkpoints via UL2-objective pretraining on ~2T tokens with 16K max sequences and positional interpolation for longer contexts. Vision uses Gemma 3's frozen 400M SigLIP encoder (images mapped to 256 embedding tokens, fed only to the encoder). Two efficiency changes: fully tied encoder-decoder embeddings (~10.5% fewer parameters, near-identical quality) and merging decoder self- and cross-attention into one module (6.5% fewer parameters, ~0.3 point average quality drop). Three sizes (270M-270M, 1B-1B, 4B-4B) were evaluated on reasoning, code, multilingual, multimodal, and long-context benchmarks: pretraining matches or beats Gemma 3, post-trained performance (lightweight distillation fine-tuning, no RL) generally exceeds Gemma 3, and long context reaches 128K with RULER 128K at 57.6 for 4B-4B, clearly outperforming Gemma 3 and the prior T5Gemma.

## Practical use

Shows how to adapt a decoder-only pretrained model into a multimodal, long-context encoder-decoder, with ablations on UL2 denoising setup, embedding sharing, and merged attention (Tables 1 and 3), plus evidence of encoder-decoder advantages in long-context retrieval. EmbeddingGemma was reportedly trained on these checkpoints; the three pretrained checkpoints are open for reproduction, fine-tuning, and embedding research.

## Evidence and limitations

Pretraining sequences are only 16K, with 128K context relying on positional interpolation; post-training used only lightweight supervised fine-tuning and distillation without RL, so the report treats post-trained results as a lower bound. A global-layer-only cross-attention variant (~1.3 point drop) was abandoned; evaluation follows Gemma 3 settings, and some VQA results (asterisked DocVQA, InfoVQA, etc.) are approximate and not directly comparable across papers.

[Source](https://arxiv.org/pdf/2512.14856)
