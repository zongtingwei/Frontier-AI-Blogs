---
article_id: 03abeb511b2560a4370a
source_content_hash: 2e867fa5ee0c8e49c32577c7443685ec63f62028c37a5e2d47f13a91fa34c670
source_summary_hash: 132f40fde96ba4bb65fbcb99099138e581dff13c0ee64adc459eca70b302b1de
generated_at: '2026-11-16T08:45:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we introduced Adaptive Chain-of-Thought (AdaCoT), a novel technique
  for initiating thinking processes
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:52+00:00'
  input_hash: 685e4fc8205250c4367504dda4b7ec0a339693a1ffcba05f806989582aba6162
---

# Introduction to Techniques Used in Seed1.6

ByteDance's Seed team describes the Seed1.6 series (2025): MoE models with 23B activated/230B total parameters, trained via text pretraining, mixed multimodal continued training, and long-context continued training extending sequences to 256K. Post-training includes Seed1.6-Thinking (multi-stage RFT and RL) and AdaCoT adaptive thinking, which decides whether to generate chain-of-thought based on question difficulty, with CoT trigger rates of 37% on easy tasks (MMLU) and 90–100% on hard tasks (AIME/BeyondAIME). In generalization evaluations, Seed1.6-Thinking scored 683 (first place) on the 2025 Shandong Gaokao humanities track and 648 on science (676 after higher-resolution images), and achieved full marks on all five sampled runs of the JEE Advanced math section.

## Practical use

Offers insight into staged pretraining design, AdaCoT's three reasoning modes (FullCoT/NoCoT/AdaCoT), and the rigorous Gaokao and JEE evaluation pipelines, including reward-function design for mitigating overthinking and analysis of how mixed image-text input affects scores.

## Evidence and limitations

All evaluations are self-reported by the ByteDance Seed team, with some external model results taken from third-party reports or their own tests; Gaokao materials came from unofficial sources, and blurry images in early chemistry and biology questions caused low scores, so conclusions depend on input quality. Exam scores do not reflect real-world application performance, and no wet-lab or clinical validation is involved.

[Source](https://seed.bytedance.com/en/blog/introduction-to-techniques-used-in-seed1-6)
