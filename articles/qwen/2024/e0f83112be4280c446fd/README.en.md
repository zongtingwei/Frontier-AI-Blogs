# CodeQwen1.5-7B Code Model Release and Benchmarks

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-04-16

The blog introduces CodeQwen1.5-7B and its Chat variant, open-source code LLMs from the Qwen team pretrained on roughly 3 trillion tokens of code-related data, supporting 92 programming languages and up to 64K-token context. Official evaluations report strong results in basic code generation (HumanEval 0-shot 51.8), MultiPL-E multilingual coding, SWE Bench (0.89, surpassing ChatGPT-3.5), CodeEditorBench (SOTA at 7B scale), and Spider/Bird Text-to-SQL, and a top position among open models on LiveCodeBench.

## Practical use

Useful for reviewing official benchmark figures and baselines for its code generation, long-context, code editing, and SQL capabilities, and for usage via Transformers, vLLM, llama.cpp, and Ollama.

## Evidence and limitations

All performance figures are self-reported official evaluations; the blog notes the pretraining corpus may include LeetCode data, possibly affecting LiveCodeBench; SQL rankings rely on the DIN-SQL prompting method; released April 2024 and not representative of current state of the art.

[Source](https://qwenlm.github.io/blog/codeqwen1.5)
