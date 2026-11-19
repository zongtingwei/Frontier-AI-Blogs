---
article_id: 68ddb817fe4001c0fc7b
source_content_hash: b538b12c0248249668ace163735301eef1270737c69ff4b4c22bc9e6c25bbf85
source_summary_hash: 5e0cef25f6dbb3273ffdf628b74d3e1b25939b08c59b7c10ff6c036ef519f85d
generated_at: '2026-11-19T03:46:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: reduced standard-cell area by about 13% in the vector unit and 10%
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T03:47:05+00:00'
  input_hash: ce32a025cc78661f4f547ece256b36b2efe4e14cfeda7fcc018f870334a13f46
---

# Advancing chip design with OpenAI models

OpenAI describes using frontier models to improve chip design: starting in early 2025, GPT-o3 mini assisted design of its in-house inference chip Jalapeño, with model-suggested changes estimated to cut standard-cell area by about 13% in the vector unit and about 10% in the matrix unit, verified in silicon debug. In collaboration with AMD, models achieved up to 14% PPA improvement on AMD's flagship GPU IP relative to a highly optimized baseline, and AMD separately validated single-digit-percentage PPA gains on a key module of its next-generation flagship CPU. OpenAI also benchmarked multiple model generations on two open-source 32-bit RISC-V cores (PicoRV32 and Ibex) across RTL optimization and spec-to-design tasks; GPT-6.2 Astra scored highest on average under a roughly 112,000-token budget, with 9,881 scored runs in total.

## Practical use

Shows concrete capabilities and benchmark methodology of large models in RTL rewriting, PPA optimization, and processor architecture exploration, including throughput scoring and the direction of training GPT-Synopsys with Synopsys to use EDA tools, useful for assessing real progress and benchmark design in AI-assisted chip design.

## Evidence and limitations

Area and PPA figures are self-reported by OpenAI or jointly with AMD; Jalapeño optimizations were silicon-verified, while AMD GPU/CPU results are vendor-reported. The RISC-V benchmarks did not require implementing all original features, had loose area constraints, and lacked post-synthesis timing checks; OpenAI itself notes limited representativeness for production-grade chip design, so results are for reference.

[Source](https://openai.com/index/advancing-chip-design-with-our-models)
