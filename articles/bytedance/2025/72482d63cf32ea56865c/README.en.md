# ByteDance Doubao (Seed) Team Releases SuperGPQA, an Open-Source Benchmark Covering 285 Disciplines

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-03-04

The Doubao (Seed) team, together with the M-A-P open-source community, released SuperGPQA, an open benchmark spanning 13 major disciplines, 72 fields, and 285 graduate-level disciplines, with 26,529 multiple-choice questions averaging 9.67 options each; 42.33% of questions require mathematical calculation or rigorous reasoning. The dataset was built by over 80 expert annotators through a three-stage expert-LLM collaborative pipeline of source screening, transcription, and quality checking. Evaluations show the strongest reasoning model, DeepSeek-R1, achieving only 61.82% accuracy, while Doubao-1.5-pro ranked first among chat models at 55.09%.

## Practical use

The benchmark can be used to assess LLM knowledge and reasoning limits in long-tail disciplines such as light industry, agriculture, and services; data, code, and the paper are all open for reproducible evaluation or building similar benchmarks, and the disclosed per-discipline model scores can inform model selection.

## Evidence and limitations

Results are model evaluations as of the blog's publication and will change with model updates; the multiple-choice format, temperature 0, and 32K token limit for reasoning models affect comparability with other benchmarks, and benchmark performance does not directly equal real-world professional capability.

[Source](https://seed.bytedance.com/en/blog/doubao-seed-team-launched-supergpqa-an-open-source-benchmark-test-set-covering-285-disciplines)
