# Gemma Technical Report: 2B/7B Open Models Based on Gemini Research

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/f8910d5657c8b26d8e3ce98ddbfe798d6f96be236b1e9598cad65736f5578a18.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2024-02-21

The report introduces Gemma, a family of lightweight open text models built on Gemini research and technology, in 2B and 7B sizes targeting CPU/on-device and GPU/TPU deployment respectively, with pre-trained and instruction-tuned (SFT+RLHF) checkpoints and open inference code. The models are transformer decoders with 8192-token context using RoPE, GeGLU, and RMSNorm; the 2B uses multi-query attention and the 7B multi-head attention, trained on roughly 3T and 6T mostly-English tokens (web, math, code) filtered for quality, safety, and personal information, with a SentencePiece 256k vocabulary. Training used TPUv5e (4096 chips for 7B) with estimated pre-training emissions of ~131 tCO2eq. Gemma 7B beats same-size open models on 11 of 18 text benchmarks (MMLU 64.3, MBPP 44.4, GSM8K 46.4, HumanEval 32.3); on ~1000 instruction-following prompts, Gemma 7B IT has a 61.2% win rate against Mistral v0.2 7B Instruct, and 2B IT 45%. The report also evaluates memorization and sensitive/personal data leakage, and tests bias and toxicity with multiple safety benchmarks.

## Practical use

Useful for understanding Gemma's architecture, training data and recipe, evaluation methodology, and safety assessment pipeline, and for comparing same-size open models, reproducing instruction tuning and RLHF, or studying safety and memorization evaluation of open models.

## Evidence and limitations

Results are self-reported by Google DeepMind; training data and some details are not fully public, and LLaMA-2 numbers are cited from published results rather than re-run. Human preference comparisons rest on win rates over ~1000/400 held-out prompts; safety and memorization metrics depend on specific benchmarks and tools (with possible false positives) and do not guarantee real-world safety. The report was released 2024-02-21 and does not cover later versions.

[Source](https://storage.googleapis.com/deepmind-media/gemma/gemma-report.pdf)
