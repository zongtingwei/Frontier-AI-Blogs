# Multimodal Training and Adaptive Reasoning Techniques in Seed1.6

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-25

The blog introduces the Seed1.6 series. Its sparse MoE pre-training uses 23B active and 230B total parameters, followed by text, multimodal mixed, and long-context training to support a 256K window. Post-training produces Seed1.6-Thinking and Adaptive CoT; the latter uses reinforcement-learning rewards to control thinking across FullCoT, NoCoT, and AdaCoT, while parallel decoding raises the BeyondAIME score by eight points. The team also reports generalization tests on Gaokao and JEE Advanced, with higher-resolution image-text inputs raising the science total from 648 to 676.

## Practical use

It is useful for studying multimodal continual pre-training, RFT/RL post-training, difficulty-dependent CoT triggering, and parallel decoding, as well as evaluation designs involving human-reviewed Gaokao grading and repeated JEE sampling.

## Evidence and limitations

Most results were tested or supplied by the Seed team, and some external-model data came from other reports rather than a uniform independent evaluation. Gaokao used unofficial online materials, and blurry images affected Chemistry and Biology. All models were assumed to receive full English listening scores, while DeepSeek R1 received text only.

[Source](https://seed.bytedance.com/en/blog/introduction-to-techniques-used-in-seed1-6)
