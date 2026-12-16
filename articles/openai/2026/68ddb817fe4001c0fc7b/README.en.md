# Advancing chip design with OpenAI models

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-18

OpenAI describes using its models to improve chip power, performance, and area (PPA). In its in-house inference chip Jalapeño, model-proposed changes reduced standard-cell area by about 13% for the vector unit and about 10% for the matrix unit, verified through tape-out. In collaboration with AMD, the company reports up to 14% improvement over a deeply optimized baseline on flagship GPU IP, with some changes entering AMD's tape-out and production files. Benchmarks on two open-source RISC-V cores (PicoRV32 and Ibex) reportedly show that designing cores from specifications from scratch scored higher than optimizing existing designs, with GPT-6.2 Astra scoring highest.

## Practical use

Provides concrete evidence of large models' capabilities in RTL rewriting, pipeline partitioning, and processor architecture exploration, plus the official benchmark methodology (hidden workloads, area caps, instructions-per-second scoring) and the direction of training GPT-Synopsys with Synopsys—useful for assessing the real level of AI-assisted EDA.

## Evidence and limitations

All figures are self-reported by OpenAI and AMD; the Jalapeño numbers were verified via tape-out, but the AMD gains are officially reported and not independently verified. The RISC-V benchmarks allowed models to omit features like performance counters, used loose area limits, and skipped post-synthesis timing checks; the authors acknowledge the tests cannot fully represent production-grade chip design.

[Source](https://openai.com/index/advancing-chip-design-with-our-models)
