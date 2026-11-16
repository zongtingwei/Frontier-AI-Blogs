# Hello Qwen2

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-06-07

Qwen2 is the evolution of Qwen1.5, released in 0.5B, 1.5B, 7B, 57B-A14B, and 72B sizes with base and instruction-tuned variants. The blog says that training added data in 27 languages beyond English and Chinese, that all sizes use GQA, and that selected models support contexts up to 128K tokens using methods such as YARN or Dual Chunk Attention. Qwen2-72B-Instruct is reported to perform strongly on 16 listed benchmarks and multilingual evaluations. The models were released on Hugging Face and ModelScope; Qwen2-72B and its instruction-tuned models retain the Qianwen License, while the other sizes use Apache 2.0.

## Practical use

The series can support multilingual generation, coding and mathematics, long-document information extraction, and fine-tuning, quantization, deployment, or local execution through Hugging Face, ModelScope, and community frameworks.

## Evidence and limitations

The performance and safety claims come from the blog’s benchmark results, human evaluations, and multilingual unsafe-response tests under specified settings. Needle in a Haystack results for 128K contexts do not guarantee reliable understanding for every long-document task, and context limits and licenses differ across models.

[Source](https://qwenlm.github.io/blog/qwen2)
