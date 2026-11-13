---
article_id: 1dbe22633003a2af4fdd
source_content_hash: 7555cb08cce3750003f9dd0da63519a2a7f442986f3fbc57c56b365e70ae5cde
source_summary_hash: a7f960a6d298813da91a8ba7cfcce2f627fb78acbbeb42f5418e4bba1e1a04f4
generated_at: '2026-11-13T10:45:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our COBOL migration evaluation tests whether a model can migrate existing
  programs
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:03+00:00'
  input_hash: e77d5ad7569ad3330bf1497eaec081a127ffc08c2d58882aa087c3009e425bd6
---

# Advancing coding in low-resource programming languages

The article introduces two benchmarks measuring multilingual software construction and behavior-preserving migration: MultiLangBench asks models to build SQLite-compatible database engines in 20 languages, and another evaluates migrating COBOL programs to other languages. Officially reported, GPT-6 Astra achieved an 87.4% average multilingual test pass rate, while GPT-6.1 Sol's COBOL migration accuracy was 86.6% at low reasoning effort and 97.9% at higher effort, with cost reductions reported for some configurations.

## Practical use

Offers an evaluation approach for legacy system maintenance: compare implementations across languages via a shared interface, and use hidden tests to check whether migrated programs' observable outputs are byte-for-byte identical.

## Evidence and limitations

These are results from specific official benchmarks; pass rates and costs do not directly generalize to production systems. Real migrations still require expert review and verification of business rules, dependencies, and uncovered behavior.

[Source](https://openai.com/index/low-resource-programming-languages)
