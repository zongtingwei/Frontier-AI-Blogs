---
article_id: 171312225964dd87deea
source_content_hash: 1d4a29f4b525d4f2b8142fab86c5cbb4eecb51f9492956587fdaf5b2ac11da51
source_summary_hash: 963687c445180939cf8c20da6e8528093e182be39957b1468e0138e6349fcd8e
generated_at: '2026-11-16T11:12:01+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Enformer is trained to predict functional genomic data including gene
  expression from
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:01+00:00'
  input_hash: 601adff18216815bae143a0b77bce8bbc6186f94fd38ff05b466afdc2a00f5da
---

# Enformer uses Transformers to predict gene expression from DNA

The blog introduces Enformer, which uses Transformer self-attention to integrate 200,000 base pairs of DNA and model interactions over more than five times the distance of previous methods. Contribution scores showed attention to enhancers more than 50,000 base pairs from a gene and learning of insulator elements. The authors reported more accurate predictions of natural and synthetic variant effects, released the model and initial common-variant predictions, and presented disrupted SP1 binding and lower NLRC5 expression as a mechanistic hypothesis for rs11644125.

## Practical use

It can support analysis of noncoding variants, interpretation of genome-wide association findings, and prioritization of enhancer-gene and variant-mechanism hypotheses for experimental testing.

## Evidence and limitations

The evidence consists of computational predictions, contribution scores, and method comparisons rather than wet-lab or clinical validation. Enhancer scores were only comparable to specialized methods, and the NLRC5 mechanism remains a hypothesis, not proof of disease causation or treatment benefit.

[Source](https://deepmind.google/blog/predicting-gene-expression-with-ai)
