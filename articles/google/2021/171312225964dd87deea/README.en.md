# Enformer uses Transformers to predict gene expression from DNA

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-10-04

The blog introduces Enformer, which uses Transformer self-attention to integrate 200,000 base pairs of DNA and model interactions over more than five times the distance of previous methods. Contribution scores showed attention to enhancers more than 50,000 base pairs from a gene and learning of insulator elements. The authors reported more accurate predictions of natural and synthetic variant effects, released the model and initial common-variant predictions, and presented disrupted SP1 binding and lower NLRC5 expression as a mechanistic hypothesis for rs11644125.

## Practical use

It can support analysis of noncoding variants, interpretation of genome-wide association findings, and prioritization of enhancer-gene and variant-mechanism hypotheses for experimental testing.

## Evidence and limitations

The evidence consists of computational predictions, contribution scores, and method comparisons rather than wet-lab or clinical validation. Enhancer scores were only comparable to specialized methods, and the NLRC5 mechanism remains a hypothesis, not proof of disease causation or treatment benefit.

[Source](https://deepmind.google/blog/predicting-gene-expression-with-ai)
