# Formalizing Fermat's Last Theorem

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-04

Anthropic reports that Claude, with limited high-level human guidance, completed an end-to-end Lean formalization of Fermat's Last Theorem in 11 days, producing roughly 13 million lines of code with the final proof using 29,500 intermediate lemmas. The team used Prove2Me's theorem dependency graph, compilation optimization, and retrieval-based reuse to organize multi-agent collaboration; the result passed Lean checking with verified theorem statements. The work follows an existing proof route, with the main contribution being machine-checkable formalization rather than a new mathematical proof idea.

## Practical use

An engineering reference for large-scale mathematical formalization, especially dependency-graph scheduling, parallel proving, and lemma reuse; it also shows a path for using formal checking to review AI mathematical outputs.

## Evidence and limitations

The result relied on Mathlib, a dedicated collaboration platform, and internal research models, consuming about 6 billion output tokens. Formal checking uses only Lean's standard axioms and cannot substitute for human-understandable exposition, nor does it imply equivalent capability under ordinary configurations.

[Source](https://www.anthropic.com/research/formalizing-fermats-last-theorem)
