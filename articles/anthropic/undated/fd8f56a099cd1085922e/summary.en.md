---
article_id: fd8f56a099cd1085922e
source_content_hash: 25a92767577b30fced441b7002f6a3547bdaa3bc219dd537c25edc3c3d69c051
source_summary_hash: 5c46f28263b02940f694d3f16686a4168b189b213fd74119d82a9e9b2c9b094c
generated_at: '2026-11-24T06:26:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'Our best AOs match or exceed white-box

  baselines on all four tasks and the best overall baseline on 3 of 4'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:28:10+00:00'
  input_hash: c2530db63dfb22b296a60663ca446047d0871869f017ec763a92801f0f1db6ee
---

# Activation Oracles: Training and Evaluating LLMs as General-Purpose Activation Explainers

This technical report introduces Activation Oracles (AO), LLMs trained via Latent Interpretation Tuning to take a target model's activation vectors as input and answer arbitrary natural-language questions about them. Training uses roughly 1 million samples (~65 million tokens) mixing three task types: system-prompt QA (SPQA, Pan et al. 2024), seven binary classification tasks, and unbounded self-supervised context-prediction tasks; LoRA training takes about 10 H100 hours for Qwen3-8B and 90 H200 hours for Llama-3.3-70B. Injection uses norm-matched additive steering after layer 1, supporting single-token, multi-token, layers at 25%/50%/75% depth, and activation-difference vectors. Evaluations on three open-weight models (Qwen3-8B, Gemma-2-9B-IT, Llama-3.3-70B-Instruct) and Claude Haiku 3.5 show AOs beat all white-box baselines on three confidential-task audits (Taboo 21% vs. best baseline 4%; Secret Side Constraint 59% vs. 52%), match the ADL baseline on emergent-misalignment model-diff audits (both 2/5), and raise PersonaQA open-model accuracy from ~5% to ~14% (Claude reaching 35%); ablations show diversity and volume of training data both help, with 10 of 12 combinations best under the full mixture.

## Practical use

Provides a scaffold-free activation-explanation method for model safety audits: a trained AO can detect hidden goals, misalignment introduced by fine-tuning, or hidden knowledge by extracting activations and asking questions in natural language. The data-construction recipe, injection details (additive norm matching, layer-1 injection), and ablation findings can be reused to replicate or improve similar activation-verbalization training.

## Evidence and limitations

AO is a black-box question-answering interface that offers no mechanistically verifiable explanations, and the models are poorly calibrated, often answering even with low confidence. Evaluation focuses on constructed audit-game benchmarks (narrow fine-tunes, single hidden behaviors); applicability to real post-trained systems is unverified, open-model PersonaQA accuracy remains low with unclear theoretical ceilings, SAE-feature data was not in the final mixture (mixed results), and the hallucination-detection experiments are anecdotal, with a simple prompt baseline performing comparably.

[Source](https://arxiv.org/pdf/2512.15674)
