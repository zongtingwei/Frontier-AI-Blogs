---
article_id: 8adc4a3bae08f83543cd
source_content_hash: 1bd12ac09e652be63d643660200ddffa590b38ea2913e2767cde0839897ab4b0
source_summary_hash: 21b3d22e05501edaf09a7eff6bf4858d1714a5a247bde8d632c6d7cc9d018937
generated_at: '2026-11-16T12:47:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'We are proud to unveil the latest additions to our Qwen1.5 language
  model series: Qwen1.5-32B and Qwen1.5-32B-Chat'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:32+00:00'
  input_hash: cd45dafb25f466711fb083f5dcdde613d89cf693a2c9b3ec563bc8de13b4988c
---

# Qwen1.5-32B Release: A Mid-Size Model Between 14B and 72B

The blog introduces Qwen1.5-32B and Qwen1.5-32B-Chat, new additions to the Qwen1.5 series with the same architecture plus GQA, positioned as a middle size balancing performance against memory and inference cost. Official evaluations show the base model at MMLU 73.4, GSM8K 77.4, MATH 36.1, and BBH 66.8, weaker than 72B but surpassing Llama2-34B and Mixtral-8x7B on most tasks; the Chat version scores 8.30 on MT-Bench, close to the 72B's 8.61. The blog also reports multilingual evaluation across 12 languages (average 56.91) and the Needle in a Haystack test at 32K context.

## Practical use

Provides a compromise option for users constrained by 72B memory and inference costs who need more than 14B capability (especially in agent scenarios); the Base/Chat/multilingual/long-context data supports capacity planning and model replacement comparisons.

## Evidence and limitations

Scores are officially self-reported; comparisons with same-scale and larger models rely on the team's chosen evaluation settings; long context is only reported via Needle in a Haystack; deployment and fine-tuning usage is deferred to the main Qwen1.5 blog.

[Source](https://qwenlm.github.io/blog/qwen1.5-32b)
