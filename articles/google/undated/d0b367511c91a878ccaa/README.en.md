# Gemma 3n Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived HTML](files/e7713ddc15fc2bf4db05d8db8fba17ed5cd08834f8861535e6a562d8a07461aa.html?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 17 June 2025

The report describes the Gemma 3n series, lightweight open models built by Google on Gemini-related technology, released as pretrained and instruction-tuned open-weight variants. They accept text, image, video, and audio input and produce text output, trained on roughly 11 trillion tokens covering over 140 languages with a June 2024 knowledge cutoff. Using selective parameter activation, the models run at effective sizes of 2B and 4B (E2B and E4B) on low-resource devices, with a 32K token context, images normalized to 256x256–768x768 and encoded at 256 tokens per image, and audio encoded at 6.25 tokens per second (mono); training used TPUv4p, TPUv5p, and TPUv5e hardware with JAX and ML Pathways. Benchmark scores were self-reported at float32 full precision: pretrained models scored 72.2 (E2B) and 78.6 (E4B) on HellaSwag 10-shot and 44.3 and 52.9 on BIG-Bench Hard; instruction-tuned models scored 60.1 and 64.9 on MMLU 0-shot, 66.5 and 75.0 on HumanEval pass@1, and only 6.7 and 11.6 on AIME 2025. Safety evaluations covering child safety, content safety, and representational harms showed clear improvement over earlier Gemma models on high-severity violations, though evaluation prompts were mostly English.

## Practical use

Useful for understanding Gemma 3n's input/output specifications, effective-parameter mechanism, training data composition and cleaning pipeline, and the specific E2B/E4B benchmark scores, supporting model selection for low-resource devices and reproducing evaluations.

## Evidence and limitations

Benchmark scores were self-reported by Google at float32 full precision with varying n-shot settings across benchmarks, and safety evaluation prompts were mostly English. The model card explicitly lists training data bias, potential factual errors or outdated information, and commonsense reasoning limitations; low scores on some multilingual benchmarks such as ECLeKTic (2.5 and 1.9) indicate limited capability in some languages.

[Source](https://ai.google.dev/gemma/docs/gemma-3n/model_card)
