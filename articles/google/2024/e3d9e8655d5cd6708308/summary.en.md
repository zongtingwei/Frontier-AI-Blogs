---
article_id: e3d9e8655d5cd6708308
source_content_hash: 7247ef854a7c73c9bbc75c044db03fc318fce00b3421e5e59fb423fa1754db84
source_summary_hash: 6502613a31f79dd0e23df0ac4d69c2cf4150fb519836c0bf5e667d545061efec
generated_at: '2026-11-19T05:33:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'Gemma models demonstrate strong performance across

  academic benchmarks for language understanding, reasoning, and safety'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:34:22+00:00'
  input_hash: 4191bcc7983a0c58cbc2663e2eb196ff43ed4d71dcebed780bc27c42a34cecb9
---

# Gemma Technical Report: 2B/7B Open Models Based on Gemini Research

The report introduces Gemma, a family of lightweight open text models built on Gemini research and technology, in 2B and 7B sizes targeting CPU/on-device and GPU/TPU deployment respectively, with pre-trained and instruction-tuned (SFT+RLHF) checkpoints and open inference code. The models are transformer decoders with 8192-token context using RoPE, GeGLU, and RMSNorm; the 2B uses multi-query attention and the 7B multi-head attention, trained on roughly 3T and 6T mostly-English tokens (web, math, code) filtered for quality, safety, and personal information, with a SentencePiece 256k vocabulary. Training used TPUv5e (4096 chips for 7B) with estimated pre-training emissions of ~131 tCO2eq. Gemma 7B beats same-size open models on 11 of 18 text benchmarks (MMLU 64.3, MBPP 44.4, GSM8K 46.4, HumanEval 32.3); on ~1000 instruction-following prompts, Gemma 7B IT has a 61.2% win rate against Mistral v0.2 7B Instruct, and 2B IT 45%. The report also evaluates memorization and sensitive/personal data leakage, and tests bias and toxicity with multiple safety benchmarks.

## Practical use

Useful for understanding Gemma's architecture, training data and recipe, evaluation methodology, and safety assessment pipeline, and for comparing same-size open models, reproducing instruction tuning and RLHF, or studying safety and memorization evaluation of open models.

## Evidence and limitations

Results are self-reported by Google DeepMind; training data and some details are not fully public, and LLaMA-2 numbers are cited from published results rather than re-run. Human preference comparisons rest on win rates over ~1000/400 held-out prompts; safety and memorization metrics depend on specific benchmarks and tools (with possible false positives) and do not guarantee real-world safety. The report was released 2024-02-21 and does not cover later versions.

[Source](https://storage.googleapis.com/deepmind-media/gemma/gemma-report.pdf)
