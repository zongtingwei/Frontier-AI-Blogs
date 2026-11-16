---
article_id: e0f83112be4280c446fd
source_content_hash: 6f35318a28c8459c909184a1dfb9df4482f42a85ef3e0cbc91a94da3ad180873
source_summary_hash: 8789e1eede15b3f365c82155e9ee4f19af232d65c46b893420727ebc1bb3e990
generated_at: '2026-11-16T12:54:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: CodeQwen1.5-7B has been pretrained with around 3 trillion tokens of
  code-related data
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:54:05+00:00'
  input_hash: 6d0223c29c90efb7ae6c0b5d392b59d984d443a8504f2603bf42c2cbfb616dd5
---

# CodeQwen1.5-7B Code Model Release and Benchmarks

The blog introduces CodeQwen1.5-7B and its Chat variant, open-source code LLMs from the Qwen team pretrained on roughly 3 trillion tokens of code-related data, supporting 92 programming languages and up to 64K-token context. Official evaluations report strong results in basic code generation (HumanEval 0-shot 51.8), MultiPL-E multilingual coding, SWE Bench (0.89, surpassing ChatGPT-3.5), CodeEditorBench (SOTA at 7B scale), and Spider/Bird Text-to-SQL, and a top position among open models on LiveCodeBench.

## Practical use

Useful for reviewing official benchmark figures and baselines for its code generation, long-context, code editing, and SQL capabilities, and for usage via Transformers, vLLM, llama.cpp, and Ollama.

## Evidence and limitations

All performance figures are self-reported official evaluations; the blog notes the pretraining corpus may include LeetCode data, possibly affecting LiveCodeBench; SQL rankings rely on the DIN-SQL prompting method; released April 2024 and not representative of current state of the art.

[Source](https://qwenlm.github.io/blog/codeqwen1.5)
