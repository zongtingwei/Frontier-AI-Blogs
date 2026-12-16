---
article_id: 68ddb817fe4001c0fc7b
source_content_hash: f744144473dc9bd44c4f000cce85efaecd5f8bbc8cea910db6929451dbc68e09
source_summary_hash: 6e710b0e3046b49cccb6635f73149617c1883359e6ed9f1b5ddbbd1d3de931f7
generated_at: '2026-12-16T03:46:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the team estimates that model proposed changes reduced standard-cell
  area by about 13%
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:17+00:00'
  input_hash: 22c5164cda7bdd40e8c4987cdbfc33e9838fd2ac4523b0f4c38f9a3df1a4e35c
---

# Advancing chip design with OpenAI models

OpenAI describes using its models to improve chip power, performance, and area (PPA). In its in-house inference chip Jalapeño, model-proposed changes reduced standard-cell area by about 13% for the vector unit and about 10% for the matrix unit, verified through tape-out. In collaboration with AMD, the company reports up to 14% improvement over a deeply optimized baseline on flagship GPU IP, with some changes entering AMD's tape-out and production files. Benchmarks on two open-source RISC-V cores (PicoRV32 and Ibex) reportedly show that designing cores from specifications from scratch scored higher than optimizing existing designs, with GPT-6.2 Astra scoring highest.

## Practical use

Provides concrete evidence of large models' capabilities in RTL rewriting, pipeline partitioning, and processor architecture exploration, plus the official benchmark methodology (hidden workloads, area caps, instructions-per-second scoring) and the direction of training GPT-Synopsys with Synopsys—useful for assessing the real level of AI-assisted EDA.

## Evidence and limitations

All figures are self-reported by OpenAI and AMD; the Jalapeño numbers were verified via tape-out, but the AMD gains are officially reported and not independently verified. The RISC-V benchmarks allowed models to omit features like performance counters, used loose area limits, and skipped post-synthesis timing checks; the authors acknowledge the tests cannot fully represent production-grade chip design.

[Source](https://openai.com/index/advancing-chip-design-with-our-models)
