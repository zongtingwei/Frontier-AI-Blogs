---
article_id: 72482d63cf32ea56865c
source_content_hash: 81eae3b0bc27746e56b03b9c7defae23811d603d13e271afeaa5d9d924105c7b
source_summary_hash: f9572a381347b5e110751e3b353d80f6f9a9e30abfa1bad9c47abda8a6bede1c
generated_at: '2026-11-16T08:45:45+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the current most advanced model DeepSeek-R1 is only 61.82% accurate
  on SuperGPQA
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:57+00:00'
  input_hash: 5ef39f5599bc68228e1bd7864a5173e8007c707132bf24bb51833514dfb67a7c
---

# ByteDance Doubao (Seed) Team Releases SuperGPQA, an Open-Source Benchmark Covering 285 Disciplines

The Doubao (Seed) team, together with the M-A-P open-source community, released SuperGPQA, an open benchmark spanning 13 major disciplines, 72 fields, and 285 graduate-level disciplines, with 26,529 multiple-choice questions averaging 9.67 options each; 42.33% of questions require mathematical calculation or rigorous reasoning. The dataset was built by over 80 expert annotators through a three-stage expert-LLM collaborative pipeline of source screening, transcription, and quality checking. Evaluations show the strongest reasoning model, DeepSeek-R1, achieving only 61.82% accuracy, while Doubao-1.5-pro ranked first among chat models at 55.09%.

## Practical use

The benchmark can be used to assess LLM knowledge and reasoning limits in long-tail disciplines such as light industry, agriculture, and services; data, code, and the paper are all open for reproducible evaluation or building similar benchmarks, and the disclosed per-discipline model scores can inform model selection.

## Evidence and limitations

Results are model evaluations as of the blog's publication and will change with model updates; the multiple-choice format, temperature 0, and 32K token limit for reasoning models affect comparability with other benchmarks, and benchmark performance does not directly equal real-world professional capability.

[Source](https://seed.bytedance.com/en/blog/doubao-seed-team-launched-supergpqa-an-open-source-benchmark-test-set-covering-285-disciplines)
