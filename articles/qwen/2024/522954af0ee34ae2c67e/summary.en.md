---
article_id: 522954af0ee34ae2c67e
source_content_hash: 72db5bf1814644b4a01715c39a9d1763783d5317a573af56829c10dc8fcbe77e
source_summary_hash: 104b43175e2d292add1d573f2ba33ba452207c4da5bad02aeb3a1cdcfdf0fdec
generated_at: '2026-11-16T13:01:51+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: After months of efforts, we are pleased to announce the evolution from
  Qwen1.5 to Qwen2
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:01:51+00:00'
  input_hash: 643dc5a20decc7bf7ba46860d3364f9471a9bff6f8ea85f0cf9af4d8fda5e34e
---

# Hello Qwen2

Qwen2 is the evolution of Qwen1.5, released in 0.5B, 1.5B, 7B, 57B-A14B, and 72B sizes with base and instruction-tuned variants. The blog says that training added data in 27 languages beyond English and Chinese, that all sizes use GQA, and that selected models support contexts up to 128K tokens using methods such as YARN or Dual Chunk Attention. Qwen2-72B-Instruct is reported to perform strongly on 16 listed benchmarks and multilingual evaluations. The models were released on Hugging Face and ModelScope; Qwen2-72B and its instruction-tuned models retain the Qianwen License, while the other sizes use Apache 2.0.

## Practical use

The series can support multilingual generation, coding and mathematics, long-document information extraction, and fine-tuning, quantization, deployment, or local execution through Hugging Face, ModelScope, and community frameworks.

## Evidence and limitations

The performance and safety claims come from the blog’s benchmark results, human evaluations, and multilingual unsafe-response tests under specified settings. Needle in a Haystack results for 128K contexts do not guarantee reliable understanding for every long-document task, and context limits and licenses differ across models.

[Source](https://qwenlm.github.io/blog/qwen2)
