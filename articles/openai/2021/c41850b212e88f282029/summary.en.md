---
article_id: c41850b212e88f282029
source_content_hash: ae6d8a250f7d63a0d97af61a8903be467060f6b5c3378e887a233e9e46e45d4a
source_summary_hash: 1457df6ac3a5dc1454f1061a2bf6909a07f3783ce3790eddf6ef5b24b5503147
generated_at: '2026-11-13T15:53:28+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We fine-tune GPT models containing up to 12B parameters
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:09+00:00'
  input_hash: 77df21a5cca22cc1ec8606976c8c0551b9f1bfab3cf5742c0527dfeabc5f7d93
---

# Codex Technical Report: Code Training, Functional Correctness Evaluation, and Safety Limitations

The report studies generating standalone Python functions from natural-language docstrings by fine-tuning GPT models with up to 12 billion parameters on 159 GB of filtered public GitHub code for 100 billion tokens, adding dedicated tokens for whitespace runs to shorten code encodings, and then applying supervised fine-tuning on programming-contest problems and function examples extracted from continuous-integration tests to produce Codex-S. Evaluation uses HumanEval's 164 human-written problems, sandboxed unit-test execution to assess functional correctness, and 200 samples per problem to estimate pass@k: reported single-sample pass rates are 28.8% for Codex and 37.7% for Codex-S, while Codex-S finds at least one passing solution among 100 candidates for 77.5% of problems but achieves only 44.5% when selecting one candidate by mean token log probability, revealing a gap between candidate coverage and selection ability. BLEU does not reliably distinguish correct from incorrect programs, long operation chains and variable binding cause failures, and erroneous context increases generated errors; the safety analysis addresses insecure code, bias, and overreliance, proposing human review, output controls, and usage monitoring as mitigation directions.

## Practical use

The report informs code-generation evaluation protocols through execution-based functional testing, unbiased pass@k estimation, and separate reporting of single-sample performance, multiple-candidate coverage, and candidate ranking. Experiments on task-distribution adaptation and supervised fine-tuning also inform training-data design.

## Evidence and limitations

Evidence mainly comes from restricted Python-function and programming-problem evaluations: passing finite unit tests does not establish correctness or safety for every input or directly demonstrate real-world engineering productivity. Some safety analyses concern unfiltered research models rather than production products, and discussion of economic and labor-market effects is preliminary, without causal evidence of actual efficiency gains.

[Source](https://arxiv.org/pdf/2107.03374)
