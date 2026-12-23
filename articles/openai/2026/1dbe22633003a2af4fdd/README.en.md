# Advancing coding in low-resource programming languages (COBOL, OCaml, Fortran, Visual Basic)

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-19

The blog describes OpenAI's improvements on low-resource languages like COBOL, Fortran, and Visual Basic. A new benchmark, MultiLangBench, requires models to build a SQLite-compatible database engine from scratch across 20 languages: GPT-6 Astra averages 87.4% test pass rate, and GPT-6 Luna 40.3% (estimated at roughly 78% lower API cost). A separate COBOL migration evaluation asks for behavior-preserving migration to C++, Java, Kotlin, Python, or Rust, where GPT-6.1 Sol scores 86.6% at low reasoning effort and 97.9% at high.

## Practical use

MultiLangBench's setup and test suites are on GitHub, letting developers check per-language scores and gaps for their languages; teams maintaining legacy systems can reference the COBOL migration evaluation's specific behavior-preservation designs (e.g., fixed-point arithmetic without rounding).

## Evidence and limitations

All results come from OpenAI's own evaluations; migration success means only byte-for-byte parity of observable outputs on hidden tests, and the blog itself notes production software still requires expert review against business rules and dependencies. The figures are officially reported, not third-party verified.

[Source](https://openai.com/index/low-resource-programming-languages)
