# Qwen3-Omni Technical Report

[Alibaba Qwen reports](../../../../indexes/en/qwen/reports.md) · [Archived PDF](files/4608d7f5d0694dd09a66144dac921797e161331d92b5eef133615bec392ec928.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-09-23

The report introduces the Qwen3-Omni family of omni-modal models (Qwen3-Omni-30B-A3B, Thinking, Flash, and an audio Captioner) using a Thinker–Talker MoE architecture that unifies text, image, audio, and video. The audio side uses an AuT encoder trained from scratch on 20 million hours of supervised audio (~0.6B parameters, 12.5Hz token rate), and speech generation uses multi-codebook autoregressive prediction with a lightweight causal ConvNet (Code2Wav) instead of chunked diffusion, with a theoretical end-to-end first-packet latency of 234 ms for audio under cold start. Pretraining has three stages (encoder alignment, a general stage of about 2 trillion tokens, and a 32,768 long-context stage), followed by post-training with SFT, strong-to-weak distillation, GSPO reinforcement learning, and four-stage Talker training. Evaluations show open-source SOTA on 32 of 36 audio and audio-visual benchmarks and overall SOTA on 22; the models support 119 text languages, 19 speech-understanding languages, and 10 speech-generation languages, and a single instance can process up to about 40 minutes of audio. Controlled experiments indicate that early mixed multimodal pretraining can match single-modality models of the same size on text and vision capabilities without modality degradation.

## Practical use

Useful for understanding how unified omni-modal training can achieve low-latency streaming voice interaction while avoiding modality degradation. The staged pretraining strategy, multi-codebook streaming speech generation, first-packet latency breakdowns under different concurrency (234/728/1172 ms at 1/4/6 concurrent requests), and the no-degradation controlled experiment design offer direct reference for building low-latency speech systems and multimodal training pipelines; the three 30B-A3B variants are open-sourced under Apache 2.0, enabling reproducible evaluation.

## Evidence and limitations

The latency figures are theoretical values computed under vLLM on specific hardware configurations and rise sharply with concurrency (1172 ms for audio at 6 concurrent requests). The authors self-report weak performance on long-video benchmarks (Video-MME, LVBench), attributing it to position extrapolation and context-length limits; the Thinking variant underperforms the Instruct version on perception tasks like ASR and music understanding. The no-degradation conclusion rests on a single-sample controlled experiment at the 30B-A3B scale and was not fully verified at other scales, and comparisons with closed-source models rely on each model's published evaluation settings.

[Source](https://arxiv.org/pdf/2509.17765)
