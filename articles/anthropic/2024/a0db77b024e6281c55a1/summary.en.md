---
article_id: a0db77b024e6281c55a1
source_content_hash: 35a032896f6e07ccd51dc291d2c55ac1c723d43384344e980e8cab061508c899
source_summary_hash: d6a5b1bcae6f43d26af7f4407028362161a50dd7243ae163585af61499d402ac
generated_at: '2026-11-13T10:50:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We see some evidence that suggests that we can’t always predict a feature’s
  effects
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:19+00:00'
  input_hash: aea8d668bf8d6dd9560bcf4d07d0bc70a9d9ab56869b989094528b55d7717a6d
---

# Evaluating feature steering: A case study in mitigating social biases

The study steered 29 social-bias-related features in Claude 3 Sonnet and checked effects with bias and capability benchmarks: within a steering range of roughly -5 to 5, capability loss was small, but performance dropped markedly beyond it. Neutrality and multi-perspective features reduced bias scores across nine BBQ dimensions, though some features also caused unintended cross-domain effects, showing intervention outcomes are hard to predict from feature activation context alone.

## Practical use

Provides an evaluation approach for internal model interventions: check targeted bias, off-target effects, and general capability together, rather than treating interpretable feature names as direct behavioral controls.

## Evidence and limitations

Only a small number of features and limited evaluations were studied, with noise from sampling each question 10 times; static multiple-choice tests do not represent fairness in open-ended settings, and the work does not show feature steering is ready for reliable deployment.

[Source](https://www.anthropic.com/research/evaluating-feature-steering)
