# Codex Technical Report: Code Training, Functional Correctness Evaluation, and Safety Limitations

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/ebae72ea0e8a5eb2ecbccdb985aec6cc1254a7c4d29e6d4de7866db1e66c4855.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2021-07-14

The report studies generating standalone Python functions from natural-language docstrings by fine-tuning GPT models with up to 12 billion parameters on 159 GB of filtered public GitHub code for 100 billion tokens, adding dedicated tokens for whitespace runs to shorten code encodings, and then applying supervised fine-tuning on programming-contest problems and function examples extracted from continuous-integration tests to produce Codex-S. Evaluation uses HumanEval's 164 human-written problems, sandboxed unit-test execution to assess functional correctness, and 200 samples per problem to estimate pass@k: reported single-sample pass rates are 28.8% for Codex and 37.7% for Codex-S, while Codex-S finds at least one passing solution among 100 candidates for 77.5% of problems but achieves only 44.5% when selecting one candidate by mean token log probability, revealing a gap between candidate coverage and selection ability. BLEU does not reliably distinguish correct from incorrect programs, long operation chains and variable binding cause failures, and erroneous context increases generated errors; the safety analysis addresses insecure code, bias, and overreliance, proposing human review, output controls, and usage monitoring as mitigation directions.

## Practical use

The report informs code-generation evaluation protocols through execution-based functional testing, unbiased pass@k estimation, and separate reporting of single-sample performance, multiple-candidate coverage, and candidate ranking. Experiments on task-distribution adaptation and supervised fine-tuning also inform training-data design.

## Evidence and limitations

Evidence mainly comes from restricted Python-function and programming-problem evaluations: passing finite unit tests does not establish correctness or safety for every input or directly demonstrate real-world engineering productivity. Some safety analyses concern unfiltered research models rather than production products, and discussion of economic and labor-market effects is preliminary, without causal evidence of actual efficiency gains.

[Source](https://arxiv.org/pdf/2107.03374)
