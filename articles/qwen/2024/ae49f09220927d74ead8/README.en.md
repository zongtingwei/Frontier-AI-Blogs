# Qwen2.5-Coder: Scaling Code Training While Retaining General Abilities

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-09-19

The blog introduces Qwen2.5-Coder in 1.5B and 7B sizes, with a 32B version planned, using 5.5 trillion tokens of source code, text-code grounding data, and synthetic data, plus mathematics and general-ability data. The base models support 128K context and 92 programming languages. Qwen2.5-Coder-Instruct shows improvements in multilingual coding, code reasoning, mathematics, and general capabilities, and the 7B version exceeds DeepSeek-Coder-V2-Lite-Instruct on several metrics reported in the blog.

## Practical use

It can support code generation, completion, repair, multilingual programming, and code-agent research, and serve as a baseline for comparing smaller code models with larger ones.

## Evidence and limitations

The claims are limited to the model versions and McEval, CRUXEval, mathematics, and general benchmarks listed in the blog. The 32B version was still being prepared at that time, and benchmark results do not establish performance across every programming language, project, or production environment.

[Source](https://qwenlm.github.io/blog/qwen2.5-coder)
