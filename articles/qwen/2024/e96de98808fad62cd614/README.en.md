# Qwen2.5-Math: Mathematical Models with Bilingual and Tool-Integrated Reasoning

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-09-19

The blog releases Qwen2.5-Math base models in 1.5B, 7B, and 72B sizes, matching Instruct models, and a 72B mathematical reward model. The series supports Chinese and English mathematics problems with Chain-of-Thought and Tool-Integrated Reasoning. Training uses expanded mathematical corpora, synthetic data, rejection sampling, and GRPO; the blog reports Instruct results on MATH, GSM8K, AIME, AMC, and other benchmarks and describes decontamination procedures.

## Practical use

It can be used for bilingual mathematical problem solving, code-assisted calculation, and research on how CoT, tool use, and reward models affect mathematical reasoning; the Qwen-Agent demo provides a local TIR experience.

## Evidence and limitations

The official notice advises against using this series for other tasks. Results depend on prompting, decoding, RM@k or TIR settings, and the listed benchmarks. The blog’s leadership claims are official evaluations and do not directly establish accuracy on every mathematical problem or educational setting.

[Source](https://qwenlm.github.io/blog/qwen2.5-math)
