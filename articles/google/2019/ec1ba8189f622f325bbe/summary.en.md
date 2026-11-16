---
article_id: ec1ba8189f622f325bbe
source_content_hash: 69d1286adeee75f15b7cbc3ba42986e0a00e256849f2a5187bec371ad6df08c4
source_summary_hash: 6d3a034e3c2e37c7986b0d0fbd7e5c5f37042359e12525dfa8c0e5eba06a8289
generated_at: '2026-11-16T11:05:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the path G→D→A is causal, whilst the path G→D→A←Q is non causal
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:53+00:00'
  input_hash: 032d1299e7a2064e5ae839cad4fdbcea8fcb5829d120eaa60d339899ef52cc95
---

# Causal Bayesian Networks: A flexible tool to enable fairer machine learning

This blog explains how Causal Bayesian Networks (CBNs) can be used to analyze unfairness in ML decision systems. Using a hypothetical college admission example, CBNs serve as a visual tool to characterize direct and indirect causal paths through which a sensitive attribute (e.g., gender) influences decisions, distinguishing different unfairness scenarios; as a quantitative tool, path-specific (counterfactual) inference can estimate unfairness along specific causal paths and be used to post-process a trained model's decisions so that it satisfies path-specific counterfactual fairness. The post is based on two papers and mentions the fairness debate around the COMPAS risk assessment tool.

## Practical use

Helps researchers and regulators understand when existing fairness criteria (such as statistical parity and equal false positive/negative rates) may wrongly deem a biased model fair or a harmless model unfair, providing an analytical framework for designing and auditing decision systems.

## Evidence and limitations

The blog notes that determining which unfairness scenario underlies a dataset can be difficult or impossible, requiring expert knowledge plus technical and sociological analysis; it is also limited by accurately identifying the CBN, handling confounders, and performing counterfactual inference in complex settings. The admission example is a simplified hypothetical case, and the results are of research reference value.

[Source](https://deepmind.google/blog/causal-bayesian-networks-a-flexible-tool-to-enable-fairer-machine-learning)
