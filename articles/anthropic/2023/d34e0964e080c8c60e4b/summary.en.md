---
article_id: d34e0964e080c8c60e4b
source_content_hash: 7e86f2a7a05a482ab8d3c3f293d510334e63d4a2136f8a17596f80920a6dfcee
source_summary_hash: 8a1ec99e637fe7f57b3a1a2ca89a75229ee0ab79a8d702eb8e1a6454add514f7
generated_at: '2026-11-13T10:50:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We use the Eigenvalue-corrected Kronecker-Factored Approximate Curvature
  (EK-FAC) approximation to scale influence functions
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:21+00:00'
  input_hash: 4ee56348d7fb2fc4683d68e873a34146225ccfcdee31418c77980f993adc14ab
---

# Studying large language model generalization with influence functions

This research summary describes scaling influence functions, using the EK-FAC approximation, to language models with up to 52 billion parameters, to estimate how adding a training sequence would change parameters and outputs. Experiments report that its inverse-Hessian vector product computation is orders of magnitude faster than traditional estimation methods while maintaining similar accuracy, with TF-IDF filtering and query batching explored to reduce gradient computation costs. The study examines multiple generalization phenomena and finds that influence decays to nearly zero when key phrase order is flipped.

## Practical use

A methodological reference for training-data attribution and generalization research, particularly on the computational feasibility of influence estimation for large models and its sensitivity to ordering changes.

## Evidence and limitations

Only a summary is provided, lacking full experimental setups, error analysis, and case studies; influence functions are approximate counterfactual estimates and cannot be equated to results from actually adding or removing data and retraining.

[Source](https://www.anthropic.com/research/studying-large-language-model-generalization-with-influence-functions)
