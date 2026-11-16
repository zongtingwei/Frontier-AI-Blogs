# Introduction to Techniques Used in Seed1.6

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-25

ByteDance's Seed team describes the Seed1.6 series (2025): MoE models with 23B activated/230B total parameters, trained via text pretraining, mixed multimodal continued training, and long-context continued training extending sequences to 256K. Post-training includes Seed1.6-Thinking (multi-stage RFT and RL) and AdaCoT adaptive thinking, which decides whether to generate chain-of-thought based on question difficulty, with CoT trigger rates of 37% on easy tasks (MMLU) and 90–100% on hard tasks (AIME/BeyondAIME). In generalization evaluations, Seed1.6-Thinking scored 683 (first place) on the 2025 Shandong Gaokao humanities track and 648 on science (676 after higher-resolution images), and achieved full marks on all five sampled runs of the JEE Advanced math section.

## Practical use

Offers insight into staged pretraining design, AdaCoT's three reasoning modes (FullCoT/NoCoT/AdaCoT), and the rigorous Gaokao and JEE evaluation pipelines, including reward-function design for mitigating overthinking and analysis of how mixed image-text input affects scores.

## Evidence and limitations

All evaluations are self-reported by the ByteDance Seed team, with some external model results taken from third-party reports or their own tests; Gaokao materials came from unofficial sources, and blurry images in early chemistry and biology questions caused low scores, so conclusions depend on input quality. Exam scores do not reflect real-world application performance, and no wet-lab or clinical validation is involved.

[Source](https://seed.bytedance.com/en/blog/introduction-to-techniques-used-in-seed1-6)
