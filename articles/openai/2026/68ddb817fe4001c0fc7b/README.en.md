# Advancing chip design with OpenAI models

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-18

OpenAI describes using frontier models to improve chip design: starting in early 2025, GPT-o3 mini assisted design of its in-house inference chip Jalapeño, with model-suggested changes estimated to cut standard-cell area by about 13% in the vector unit and about 10% in the matrix unit, verified in silicon debug. In collaboration with AMD, models achieved up to 14% PPA improvement on AMD's flagship GPU IP relative to a highly optimized baseline, and AMD separately validated single-digit-percentage PPA gains on a key module of its next-generation flagship CPU. OpenAI also benchmarked multiple model generations on two open-source 32-bit RISC-V cores (PicoRV32 and Ibex) across RTL optimization and spec-to-design tasks; GPT-6.2 Astra scored highest on average under a roughly 112,000-token budget, with 9,881 scored runs in total.

## Practical use

Shows concrete capabilities and benchmark methodology of large models in RTL rewriting, PPA optimization, and processor architecture exploration, including throughput scoring and the direction of training GPT-Synopsys with Synopsys to use EDA tools, useful for assessing real progress and benchmark design in AI-assisted chip design.

## Evidence and limitations

Area and PPA figures are self-reported by OpenAI or jointly with AMD; Jalapeño optimizations were silicon-verified, while AMD GPU/CPU results are vendor-reported. The RISC-V benchmarks did not require implementing all original features, had loose area constraints, and lacked post-synthesis timing checks; OpenAI itself notes limited representativeness for production-grade chip design, so results are for reference.

[Source](https://openai.com/index/advancing-chip-design-with-our-models)
