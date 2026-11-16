---
article_id: 4bece2c969edcdfc2e8d
source_content_hash: efbbd85ac1c2b77057dd64c4ad3d6ba0e38ce20705745b3f725bd25219b404f7
source_summary_hash: acc43c7b0e4acd1978a8341a539548e9a69ad0ecbe71ca61b5afee2d3ff7db90
generated_at: '2026-11-16T12:47:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Qwen2.5-VL can comprehend videos of over 1 hour
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:13+00:00'
  input_hash: 0d1eb7a984da68898c1e2e5dbf85d6ae0354852acd43e2564ffbd63a7be6b1a7
---

# Qwen2.5-VL: Flagship Vision-Language Model Release

The blog introduces Qwen2.5-VL, the new flagship vision-language model of the Qwen series, with open base and instruct models in 3B, 7B, and 72B sizes. Key capabilities include image object and landmark recognition, precise grounding with bounding boxes and points (JSON output), multilingual multi-orientation OCR, document parsing via a QwenVL HTML format, video understanding over one hour with second-level event localization, and acting as a visual agent for computer and phone use. Official evaluations report notable advantages in document and diagram understanding for the 72B model, with the 7B model outperforming GPT-4o-mini on several tasks.

## Practical use

Useful for understanding the model's six capability categories, architectural updates (dynamic resolution, absolute time encoding, Window Attention visual encoder), and the positioning of each size across benchmarks when choosing models for visual understanding or agent scenarios.

## Evidence and limitations

Benchmark comparisons are self-reported charts without concrete scores; agent and video demonstrations are official examples whose real-world performance varies by task.

[Source](https://qwenlm.github.io/blog/qwen2.5-vl)
