# Advancing coding in low-resource programming languages

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-19

The article introduces two benchmarks measuring multilingual software construction and behavior-preserving migration: MultiLangBench asks models to build SQLite-compatible database engines in 20 languages, and another evaluates migrating COBOL programs to other languages. Officially reported, GPT-6 Astra achieved an 87.4% average multilingual test pass rate, while GPT-6.1 Sol's COBOL migration accuracy was 86.6% at low reasoning effort and 97.9% at higher effort, with cost reductions reported for some configurations.

## Practical use

Offers an evaluation approach for legacy system maintenance: compare implementations across languages via a shared interface, and use hidden tests to check whether migrated programs' observable outputs are byte-for-byte identical.

## Evidence and limitations

These are results from specific official benchmarks; pass rates and costs do not directly generalize to production systems. Real migrations still require expert review and verification of business rules, dependencies, and uncovered behavior.

[Source](https://openai.com/index/low-resource-programming-languages)
