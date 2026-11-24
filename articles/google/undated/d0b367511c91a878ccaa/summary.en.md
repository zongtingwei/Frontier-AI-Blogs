---
article_id: d0b367511c91a878ccaa
source_content_hash: dea05d43ae7b945cb1668c5f1430c40178bd08e05d3d7e4d125915655c7e6d41
source_summary_hash: 9ac20fc3718672bde54c3d7ab4c4c67e5ef457f8522c838fb6c77d057c3bfa3f
generated_at: '2026-11-24T06:28:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: This technique allows the models to operate at an effective size of
  2B and 4B parameters
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:28:28+00:00'
  input_hash: 6783257da426b5627a1048671dcfc6842935b311f1fcdabb1ab68b471dc59069
---

# Gemma 3n Model Card

The report describes the Gemma 3n series, lightweight open models built by Google on Gemini-related technology, released as pretrained and instruction-tuned open-weight variants. They accept text, image, video, and audio input and produce text output, trained on roughly 11 trillion tokens covering over 140 languages with a June 2024 knowledge cutoff. Using selective parameter activation, the models run at effective sizes of 2B and 4B (E2B and E4B) on low-resource devices, with a 32K token context, images normalized to 256x256–768x768 and encoded at 256 tokens per image, and audio encoded at 6.25 tokens per second (mono); training used TPUv4p, TPUv5p, and TPUv5e hardware with JAX and ML Pathways. Benchmark scores were self-reported at float32 full precision: pretrained models scored 72.2 (E2B) and 78.6 (E4B) on HellaSwag 10-shot and 44.3 and 52.9 on BIG-Bench Hard; instruction-tuned models scored 60.1 and 64.9 on MMLU 0-shot, 66.5 and 75.0 on HumanEval pass@1, and only 6.7 and 11.6 on AIME 2025. Safety evaluations covering child safety, content safety, and representational harms showed clear improvement over earlier Gemma models on high-severity violations, though evaluation prompts were mostly English.

## Practical use

Useful for understanding Gemma 3n's input/output specifications, effective-parameter mechanism, training data composition and cleaning pipeline, and the specific E2B/E4B benchmark scores, supporting model selection for low-resource devices and reproducing evaluations.

## Evidence and limitations

Benchmark scores were self-reported by Google at float32 full precision with varying n-shot settings across benchmarks, and safety evaluation prompts were mostly English. The model card explicitly lists training data bias, potential factual errors or outdated information, and commonsense reasoning limitations; low scores on some multilingual benchmarks such as ECLeKTic (2.5 and 1.9) indicate limited capability in some languages.

[Source](https://ai.google.dev/gemma/docs/gemma-3n/model_card)
