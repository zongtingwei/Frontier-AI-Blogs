---
article_id: ae49f09220927d74ead8
source_content_hash: 50e84f17510253e37421fa862204ddad380307ebb89f91126e69009ef35b2aac
source_summary_hash: ab32bf6864941123b9b1e773f0ae0ec434bf448f606835387ceaeb1dd5c62bec
generated_at: '2026-11-16T13:02:09+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: 'This update focuses on two main improvements: scaling up the code
  training data'
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:02:09+00:00'
  input_hash: 5adca97d96fba2219143a83d742f164cb72312b890bdd978557d5ba1bef57717
---

# Qwen2.5-Coder: Scaling Code Training While Retaining General Abilities

The blog introduces Qwen2.5-Coder in 1.5B and 7B sizes, with a 32B version planned, using 5.5 trillion tokens of source code, text-code grounding data, and synthetic data, plus mathematics and general-ability data. The base models support 128K context and 92 programming languages. Qwen2.5-Coder-Instruct shows improvements in multilingual coding, code reasoning, mathematics, and general capabilities, and the 7B version exceeds DeepSeek-Coder-V2-Lite-Instruct on several metrics reported in the blog.

## Practical use

It can support code generation, completion, repair, multilingual programming, and code-agent research, and serve as a baseline for comparing smaller code models with larger ones.

## Evidence and limitations

The claims are limited to the model versions and McEval, CRUXEval, mathematics, and general benchmarks listed in the blog. The 32B version was still being prepared at that time, and benchmark results do not establish performance across every programming language, project, or production environment.

[Source](https://qwenlm.github.io/blog/qwen2.5-coder)
