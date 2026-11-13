---
article_id: f5607d7249ff844eff02
source_content_hash: 8a7e7115568ffca149ad9070220df59a97b13580a7ff741a096c4723e4ba7151
source_summary_hash: d2197551c608f62ad2330aa60d9524fe74dbab45d43d1e8372dbf6706719026a
generated_at: '2026-11-13T15:25:37+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: than pruning dense models of comparable pretraining loss
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: 6236f9dea20ef8cecf4c1f2bfaa49ae1f7582e3635fd5ec713cf9a61a73d7c0b
---

# Weight-Sparse Transformers Have Interpretable Circuits: A Technical Report

The report proposes a mechanistic-interpretability approach that pretrains GPT-2-style Transformers on Python code with L0 weight sparsity—approximately one in a thousand weights nonzero in the sparsest model, plus 1/4 activation sparsity—and extracts minimal circuits for 20 handcrafted binary Python prediction tasks, such as closing single or double quotes and counting list-nesting depth, using structured pruning with Heaviside masks and ablating removed nodes to their pretraining-distribution means. At matched pretraining loss, pruned sparse-model circuits are approximately 16 times smaller than dense-model circuits; increasing total parameter count improves the capability–interpretability Pareto frontier, whereas reducing L0 at fixed parameter count trades capability for interpretability, and manual analysis of string-closing, bracket-counting, and variable-type-tracking circuits identifies concepts such as quote detectors and nesting depth, tests necessity and sufficiency through mean ablation, and enables attacks such as context dilution that transfer to dense models of comparable capability. Preliminary experiments also train sparse models computationally coupled to existing dense models using a bridge at each sublayer, implemented as a sparse-autoencoder-style mapping, so perturbations to sparse-circuit nodes yield interpretable interventions in dense models, such as changing quote-type representations; model weights, pruned circuits, and visualization code are publicly released.

## Practical use

The work provides a method for extracting fine-grained, testable circuits through sparse-weight training and structured pruning, with a task suite, pruning algorithm including CARBS tuning details, bridge-based interventions, and open-source code that can be reused in circuit-extraction and visualization experiments. Its adversarial analyses of circuits such as bracket counters illustrate how circuit understanding can predict model failure modes.

## Evidence and limitations

Sparse models require 100–1,000 times more training and inference compute than dense models of comparable capability and do not reach frontier capabilities; findings are limited to small models with no more than tens of millions of nonzero parameters and 20 simple handcrafted tasks, leaving scaling to larger models and complex behaviors uncertain. Circuits are not fully monosemantic, bridging to dense models remains preliminary, mean ablation does not fully meet causal-scrubbing standards for faithfulness, and circuit size is only a proxy for interpretability.

[Source](https://arxiv.org/pdf/2511.13653)
