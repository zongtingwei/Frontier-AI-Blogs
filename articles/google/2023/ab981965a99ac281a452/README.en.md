# AlphaMissense classifies 71 million missense mutations

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-09-19

The blog introduces AlphaMissense, a DeepMind AI tool fine-tuned from AlphaFold, which scores all 71 million possible missense variants in human proteins and classified 89% as likely benign (57%) or likely pathogenic (32%), whereas only about 0.1% had previously been confirmed by experts. Model code and all predictions are openly available, integrated with Ensembl VEP via EMBL-EBI, and an evaluation with Genomics England confirmed accuracy.

## Practical use

Researchers can use the free catalogue (including predictions for 216 million single amino acid substitutions across 19,000+ human proteins and per-gene averages) to pre-screen variants, prioritize wet-lab resources, and gauge genes' evolutionary constraint via gene-level scores.

## Evidence and limitations

The blog states predictions are not designed for direct clinical use and should be interpreted with other evidence; the classification threshold yielded about 90% precision on a known-disease database, and the model does not predict mutation-induced structural changes or effects on protein stability.

[Source](https://deepmind.google/blog/a-catalogue-of-genetic-mutations-to-help-pinpoint-the-cause-of-diseases)
