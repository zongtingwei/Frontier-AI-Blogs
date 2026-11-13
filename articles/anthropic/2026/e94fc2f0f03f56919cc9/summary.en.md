---
article_id: e94fc2f0f03f56919cc9
source_content_hash: 930a79cdfeb4f202d41afca0605931a359ccd9030be7fec813dfbd1323bd2120
source_summary_hash: 8b546e5471768b43eb217251f22009c84bc93515a7e98f8ca9d30b28d25cc5b7
generated_at: '2026-11-13T10:46:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The finished proof was checked by Lean; it uses just Lean’s three standard
  axioms
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:19+00:00'
  input_hash: a28ae1731610aefea2ae3465404c9af85a54eed4cd5da7db9bc65d4cae8f3b93
---

# Formalizing Fermat's Last Theorem

Anthropic reports that Claude, with limited high-level human guidance, completed an end-to-end Lean formalization of Fermat's Last Theorem in 11 days, producing roughly 13 million lines of code with the final proof using 29,500 intermediate lemmas. The team used Prove2Me's theorem dependency graph, compilation optimization, and retrieval-based reuse to organize multi-agent collaboration; the result passed Lean checking with verified theorem statements. The work follows an existing proof route, with the main contribution being machine-checkable formalization rather than a new mathematical proof idea.

## Practical use

An engineering reference for large-scale mathematical formalization, especially dependency-graph scheduling, parallel proving, and lemma reuse; it also shows a path for using formal checking to review AI mathematical outputs.

## Evidence and limitations

The result relied on Mathlib, a dedicated collaboration platform, and internal research models, consuming about 6 billion output tokens. Formal checking uses only Lean's standard axioms and cannot substitute for human-understandable exposition, nor does it imply equivalent capability under ordinary configurations.

[Source](https://www.anthropic.com/research/formalizing-fermats-last-theorem)
