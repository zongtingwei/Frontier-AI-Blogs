---
article_id: d0b367511c91a878ccaa
source_content_hash: e6fe7800f8f1e24a35023443b774ec94b3e0aba80806112288f5f0088146f44b
source_summary_hash: 946eb1bb2aed94a054e961248f6ee7a70bd6b55779667e8c8fe25893cf827f11
generated_at: '2026-11-16T15:51:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: use selective parameter activation technology to reduce resource
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:36+00:00'
  input_hash: 74be1650f655e0bf78ec8d01bd78b3a8742f6e1374da531eeb43551e6f20dff9
---

# Gemma 3n Model Card: Multimodal Open Model for Low-Resource Devices

Google DeepMind's Gemma 3n model card describes a model family designed to run efficiently on low-resource devices, accepting text, image, video, and audio inputs and producing text output, with pretrained and instruction-tuned open-weight variants. Using selective parameter activation, the effective running sizes are 2B and 4B parameters (E2B/E4B), below the total parameter count; training used roughly 11 trillion tokens across 140+ languages with a June 2024 knowledge cutoff, 32K-token context, images normalized to 256x256–768x768 and encoded as 256 tokens, audio at 6.25 tokens per second, and TPU hardware (TPUv4p/v5p/v5e) with JAX and ML Pathways. Benchmarks run at float32 full precision show pretrained E4B scoring 78.6 on HellaSwag 10-shot and 52.9 on BIG-Bench Hard, while instruction-tuned E4B scores 64.9 on MMLU 0-shot, 75.0 on HumanEval pass@1, 60.7 on MGSM 0-shot, 25.7 on LiveCodeBench v5 pass@1, and 11.6 on AIME 2025; safety evaluations across child safety, content safety, and representational harms show markedly fewer high-severity violations than previous Gemma models.

## Practical use

Helps developers choosing on-device multimodal open models understand Gemma 3n's effective parameter scale, input/output specs, training data composition, and benchmark scores, enabling comparison of E2B vs E4B on reasoning, multilingual, code, and STEM tasks to judge suitability for low-resource deployment or fine-tuning.

## Evidence and limitations

Benchmark scores are officially self-reported at float32 full precision, so deployed performance may differ under quantization or other inference frameworks; safety testing used mainly English prompts with safety filters disabled to measure raw model capability. The model can produce incorrect or outdated facts and is limited on open-ended complex tasks, language nuance, and commonsense reasoning, with very weak cross-lingual knowledge performance (ECLeKTic only 1.9 for E4B IT).

[Source](https://ai.google.dev/gemma/docs/gemma-3n/model_card)
