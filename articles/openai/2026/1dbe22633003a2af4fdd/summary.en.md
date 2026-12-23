---
article_id: 1dbe22633003a2af4fdd
source_content_hash: 85c73390ae27975b25a1ee84b46573ffe40ee61d6e0325829381b526a5fbed57
source_summary_hash: f1554562909cf390ac55888f68da8024817fed565058c7827d5e21e09f70fd25
generated_at: '2026-12-23T01:40:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: tests that require byte-for-byte parity on observable outputs
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:47+00:00'
  input_hash: 2d0774ccacdfdb5a5fcff40114d0f617c7d691fa79f9c9b227caeb5551e242bd
---

# Advancing coding in low-resource programming languages (COBOL, OCaml, Fortran, Visual Basic)

The blog describes OpenAI's improvements on low-resource languages like COBOL, Fortran, and Visual Basic. A new benchmark, MultiLangBench, requires models to build a SQLite-compatible database engine from scratch across 20 languages: GPT-6 Astra averages 87.4% test pass rate, and GPT-6 Luna 40.3% (estimated at roughly 78% lower API cost). A separate COBOL migration evaluation asks for behavior-preserving migration to C++, Java, Kotlin, Python, or Rust, where GPT-6.1 Sol scores 86.6% at low reasoning effort and 97.9% at high.

## Practical use

MultiLangBench's setup and test suites are on GitHub, letting developers check per-language scores and gaps for their languages; teams maintaining legacy systems can reference the COBOL migration evaluation's specific behavior-preservation designs (e.g., fixed-point arithmetic without rounding).

## Evidence and limitations

All results come from OpenAI's own evaluations; migration success means only byte-for-byte parity of observable outputs on hidden tests, and the blog itself notes production software still requires expert review against business rules and dependencies. The figures are officially reported, not third-party verified.

[Source](https://openai.com/index/low-resource-programming-languages)
