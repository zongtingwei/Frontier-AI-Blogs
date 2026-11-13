---
article_id: 30e81c440338e7584bad
source_content_hash: b8b49501c6a3cc41ef73686b9eaa679cbdb6306db133eaab217841cdbe778f4d
source_summary_hash: db44f9844179acaf651a71851affc7fad0e8a108f42d8b00c4f30436fae29762
generated_at: '2026-11-13T10:53:55+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: reveal the steps a model took internally to decide on a particular
  output.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:54:59+00:00'
  input_hash: f33eb9fac285a4097b00dd7e3790bbc20cd4f046525140abb9e85babca8d2d4c
---

# Open-sourcing circuit tracing tools

Anthropic open-sourced the circuit-tracer tool, which generates attribution graphs partially revealing the internal steps by which language models produce particular outputs, alongside an interactive Neuronpedia interface. Researchers can generate, annotate, and share graphs, and perturb feature values to observe output changes and test hypotheses. The team has used these tools to study multi-step reasoning and multilingual representations in Gemma-2-2b and Llama-3.2-1b, and invites community analysis of more unexplained circuits.

## Practical use

Provides reusable tooling for mechanistic interpretability research, supporting progression from observing attribution relations to feature-intervention experiments and collaborative analysis.

## Evidence and limitations

Attribution graphs only partially reveal internal model processes and are not a complete record of the model's reasoning; the tools apply to supported models, and the article's examples do not show conclusions generalize directly to all language models.

[Source](https://www.anthropic.com/research/open-source-circuit-tracing)
