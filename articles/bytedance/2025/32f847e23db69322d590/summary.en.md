---
article_id: 32f847e23db69322d590
source_content_hash: 5c1b5c9af53964596d312d5720758ff804dafd228526adb19fd86d9dd50e2947
source_summary_hash: e43ac923f1c895cb2f14bbcc0dc900e03d031233f1c4adaa348bb16bdb637fa9
generated_at: '2026-12-16T04:24:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a patch-based autoregressive framework combining a language model with
  a diffusion transformer
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:26:00+00:00'
  input_hash: 53bec436c93a18ed35c3d7182ab4fb19a37a671aa747f7c4d6d9defa7747ead4
---

# DiTAR: Diffusion Transformer Autoregressive Modeling for Speech Generation

The report proposes Diffusion Transformer Autoregressive Modeling (DiTAR), a patch-level autoregressive framework for continuous speech representations: a causal-attention language model predicts across patches, while a bidirectional-attention diffusion Transformer (LocDiT) generates within patches, using past patches as context in an outpainting-like setup. For inference, it defines temperature as the point where noise is injected in the reverse-diffusion ODE, proposes a temperature sampling method compatible with fast ODE solvers, and designs LM guidance requiring only two diffusion-head passes and one LM pass. In zero-shot TTS experiments (VAE compressing 24kHz audio to 40Hz, 64-dim latents), a 0.6B model (patch size 4, NFE=10) achieves WER of 1.78%/2.39% and SIM of 0.64/0.67 on two LibriSpeech test-clean subsets at ~2.75 TFLOPs, roughly 3 to 43 times less compute than compared NAR systems; scaled to 1B parameters and 280,000 hours of data, it reaches WER of 1.685%/1.023% on Seed-EN/Seed-ZH. Ablations show patch size, number of context patches, and LM guidance matter substantially, and scaling the LM and LocDiT outperforms scaling the encoder.

## Practical use

Offers concrete architectural design for autoregressive generation of continuous representations without discrete speech tokens (patch decomposition, contextual diffusion head, LM guidance); the temperature sampling definition can transfer to inference tuning of other continuous-valued autoregressive models; the tables serve as WER, SIM, and compute comparisons against systems like VALL-E, F5TTS, and MaskGCT.

## Evidence and limitations

Results are reported by the ByteDance Seed team; subjective metrics such as CMOS rely on evaluations by 10 English raters, and some comparisons come from self-reported results of other papers or closed-source systems (e.g., Seed-TTS). Evaluation covers only English and Chinese TTS, so conclusions may not extend to other modalities or languages, and WER depends on specific ASR models that differed across test sets.

[Source](https://arxiv.org/pdf/2502.03930)
