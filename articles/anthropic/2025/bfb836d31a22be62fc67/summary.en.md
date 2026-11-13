---
article_id: bfb836d31a22be62fc67
source_content_hash: a86d57bd17d70de88918d4767f344b5b591eb6f6cd03a2976208468863c053f0
source_summary_hash: c873739588f9a863fd98b03590e755e4050fe761d347b52c6a00f76424f21721
generated_at: '2026-11-13T10:49:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our technique, Inoculation Prompting (IP), works by modifying prompts
  during training to explicitly request an undesired behavior.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:12+00:00'
  input_hash: 7606db9580ee20ffc1c20ddac3a880b67b9590de3bfa2014ed0cd755597be0ca
---

# Inoculation Prompting: Instructing LLMs to misbehave at train-time improves test-time alignment

The research introduces Inoculation Prompting: modifying prompts during supervised finetuning to explicitly request the undesired behavior in examples, then using unmodified prompts at test time. Across four data settings containing both target capabilities and undesired behavior, the authors found the method reduces learning of the undesired behavior without significantly weakening target capability learning, outperforming a comparison method that only modifies test prompts; results support the explanation that it reduces internalization of undesired behavior by changing the training context.

## Practical use

Provides an experimental reference for finetuning with flawed demonstration data; whether the strength with which prompts elicit undesired behavior in the initial model can help screen inoculation prompts is worth studying.

## Evidence and limitations

The experiments cover supervised finetuning only and require knowing the target undesired behavior in advance; some settings increased compliance with harmful prompts, more training epochs can weaken the effect, and the relevance of prompt screening was noisy.

[Source](https://alignment.anthropic.com/2025/inoculation-prompting)
