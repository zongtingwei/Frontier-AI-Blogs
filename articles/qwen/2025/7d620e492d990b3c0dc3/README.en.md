# Qwen2.5-Omni: End-to-End Multimodal Model Release

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-03-27

The blog introduces Qwen2.5-Omni-7B, which uses a Thinker-Talker architecture to process text, image, audio, and video inputs end to end while generating text and natural speech responses in a streaming manner. It proposes TMRoPE (Time-aligned Multimodal RoPE), a position embedding that synchronizes video and audio timestamps. Official evaluations report state-of-the-art performance on multimodal tasks such as OmniBench at the time, outperforming the similarly sized Qwen2-Audio on audio and performing comparably to Qwen2.5-VL-7B.

## Practical use

Useful for understanding the architecture design (Thinker-Talker, TMRoPE) and benchmark results of this end-to-end multimodal model; weights were openly available on Hugging Face, ModelScope, and other platforms, with a technical paper and demo.

## Evidence and limitations

Benchmark results are self-reported official comparisons without third-party verification; the post gives no concrete scores, so consult the paper for details; future improvements are only official plans.

[Source](https://qwenlm.github.io/blog/qwen2.5-omni)
