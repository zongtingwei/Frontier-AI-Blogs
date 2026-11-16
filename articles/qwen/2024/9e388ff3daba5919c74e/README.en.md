# Qwen2.5: A Family of Foundation and Specialized Models

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-09-19

The blog releases Qwen2.5, Qwen2.5-Coder, and Qwen2.5-Math in multiple parameter sizes, along with Qwen2-VL-72B. Qwen2.5 was pretrained on up to 18 trillion tokens, supports up to 128K context and more than 29 languages, and improves instruction following, long-text generation, structured-data understanding, and JSON output. Qwen2.5-Coder uses 5.5 trillion code-related tokens, while Qwen2.5-Math supports Chinese and English with CoT, PoT, and TIR; the blog also provides benchmark comparisons and deployment examples for Transformers, vLLM, and related tools.

## Practical use

Users can select general, coding, or mathematics models by task and use the documented Hugging Face, vLLM, Ollama, and tool-calling configurations for local or service deployment.

## Evidence and limitations

The reported scores come from the benchmarks, model versions, and official comparisons listed in the blog. The 3B and 72B variants are exceptions to the Apache 2.0 licensing statement, and API models differ from open-weight models in access and usage; reported evaluations do not establish performance on every real-world task.

[Source](https://qwenlm.github.io/blog/qwen2.5)
