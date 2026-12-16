# DiTAR: Diffusion Transformer Autoregressive Modeling for Speech Generation

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/05fc0b6f3d79b9f21b5a7af6e9c7d6b3b7e607cf03557f2d03b6f0608e5df117.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-12-08

The report proposes Diffusion Transformer Autoregressive Modeling (DiTAR), a patch-level autoregressive framework for continuous speech representations: a causal-attention language model predicts across patches, while a bidirectional-attention diffusion Transformer (LocDiT) generates within patches, using past patches as context in an outpainting-like setup. For inference, it defines temperature as the point where noise is injected in the reverse-diffusion ODE, proposes a temperature sampling method compatible with fast ODE solvers, and designs LM guidance requiring only two diffusion-head passes and one LM pass. In zero-shot TTS experiments (VAE compressing 24kHz audio to 40Hz, 64-dim latents), a 0.6B model (patch size 4, NFE=10) achieves WER of 1.78%/2.39% and SIM of 0.64/0.67 on two LibriSpeech test-clean subsets at ~2.75 TFLOPs, roughly 3 to 43 times less compute than compared NAR systems; scaled to 1B parameters and 280,000 hours of data, it reaches WER of 1.685%/1.023% on Seed-EN/Seed-ZH. Ablations show patch size, number of context patches, and LM guidance matter substantially, and scaling the LM and LocDiT outperforms scaling the encoder.

## Practical use

Offers concrete architectural design for autoregressive generation of continuous representations without discrete speech tokens (patch decomposition, contextual diffusion head, LM guidance); the temperature sampling definition can transfer to inference tuning of other continuous-valued autoregressive models; the tables serve as WER, SIM, and compute comparisons against systems like VALL-E, F5TTS, and MaskGCT.

## Evidence and limitations

Results are reported by the ByteDance Seed team; subjective metrics such as CMOS rely on evaluations by 10 English raters, and some comparisons come from self-reported results of other papers or closed-source systems (e.g., Seed-TTS). Evaluation covers only English and Chinese TTS, so conclusions may not extend to other modalities or languages, and WER depends on specific ASR models that differed across test sets.

[Source](https://arxiv.org/pdf/2502.03930)
