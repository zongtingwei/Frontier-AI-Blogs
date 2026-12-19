# Qwen3-Omni Technical Report: End-to-End Multimodal Model Without Modality Degradation

[Alibaba Qwen reports](../../../../indexes/en/qwen/reports.md) · [Archived PDF](files/24486e19a59015a1ae450ba35a75e80054916561f66feba75e3932130e9e711b.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-09-22

The report introduces Qwen3-Omni-30B-A3B, an end-to-end multimodal model built on a Thinker–Talker MoE architecture that jointly handles text, images, audio, and video while streaming text and speech output. Key upgrades include an AuT audio encoder (~0.6B parameters, 12.5Hz token rate) trained from scratch on 20 million hours of supervised audio, multi-codebook autoregressive generation in the Talker with an MTP module and a lightweight causal ConvNet replacing the DiT vocoder, and TM-RoPE multimodal positional encoding. Pretraining spans three stages (encoder alignment, a general stage of ~2 trillion tokens, and a 32,768 long-context stage), followed by SFT, strong-to-weak distillation, and GSPO reinforcement learning. Evaluations show open-source SOTA on 32 of 36 audio and audio-visual benchmarks and overall SOTA on 22, supporting 119 text languages, 19 speech input and 10 speech output languages, up to 40 minutes of audio understanding, and 234ms cold-start end-to-end first-packet latency (rising to 1172ms at 6 concurrent requests). Controlled comparison experiments indicate that mixing multimodal data early in text pretraining achieves no degradation across modalities and even mutual gains.

## Practical use

Shows how unified multimodal training avoids modality degradation, useful when designing multimodal architectures (audio encoders, streaming speech generation, positional encodings) and real-time voice interaction systems; the appendix audio captioner case offers qualitative reference for audio captioning tasks.

## Evidence and limitations

Results are self-reported by the Qwen team using scripted comparisons on public benchmarks without third-party replication; the Thinking variant underperforms the Instruct variant on perceptual tasks like ASR and music understanding, long video understanding suffers from positional extrapolation and context-length limits, first-packet latency is theoretical and rises sharply under concurrency, and the no-degradation conclusion is validated only at the single 30B-A3B scale. Model capabilities reflect the state at report publication.

[Source](https://arxiv.org/pdf/2509.17765)
