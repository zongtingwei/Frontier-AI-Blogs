---
article_id: 30e81c440338e7584bad
source_content_hash: 2677b6ea4a3571344ce60ef4072b304962b9c054690c59f88637c0d28c8910fb
source_summary_hash: 569aab15cf79b50cecb772f9e18c31d8ceb32f7577504198f88e05bde9bdddeb
generated_at: '2026-12-13T12:42:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: generate attribution graphs, which (partially) reveal the steps a model
  took internally
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:26+00:00'
  input_hash: 02ad5f18e2a3a550343c3c4e50b2dc08c087c21feb96f275af664c1ae19d7979
---

# Open-sourcing circuit tracing tools

Anthropic has open-sourced the circuit tracing methods used in its interpretability research for generating attribution graphs, which partially reveal the internal steps a model took to produce a given output. The released library supports generating attribution graphs on popular open-weight models, and a Neuronpedia frontend allows interactive browsing, annotation, sharing, and editing feature values to test hypotheses. The project was led by participants in Anthropic's Fellows program in collaboration with Decode Research, and the team has used it to study multi-step reasoning and multilingual representations in Gemma-2-2b and Llama-3.2-1b.

## Practical use

Researchers can generate attribution graphs to trace circuits on supported models, visualize and share results via the interactive frontend, and test hypotheses about internal model behavior by modifying feature values; a demo notebook shows concrete usage.

## Evidence and limitations

Attribution graphs only partially reveal a model's internal steps and are not complete explanations. The tools and the Gemma-2-2b and Llama-3.2-1b examples reflect the state at publication, with coverage determined by what the open-source library supports.

[Source](https://www.anthropic.com/research/open-source-circuit-tracing)
