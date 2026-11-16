# Building AlphaFold 3: broader molecular coverage, diffusion generation and disorder distillation

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-07-16

The blog explains how AlphaFold 3 extends protein structure prediction to molecular complexes containing DNA, RNA and ligands by broadening the molecular types in its training data and replacing the custom geometry module in the final structure-generation stage with a diffusion-based generative model. Because disordered protein regions were absent from the training data, the diffusion model incorrectly generated ordered structures, prompting the team to use AlphaFold 2 predictions for distillation training. Google also describes AlphaFold Server, which requires no coding and outputs structures and confidence metrics, and reports that it had generated more than one million structures since launch.

## Practical use

Helps explain architectural changes for jointly modeling multiple biomolecule types and the use of predictions from an existing model as supplementary training signals; it offers methodological reference value for research on molecular binding, chemical modifications and drug design.

## Evidence and limitations

This interview-based technical overview does not provide detailed benchmarks, error distributions or experimental validation protocols. Structure and interaction predictions are computational results; usage volume does not establish accuracy, nor does it directly demonstrate binding affinity, drug efficacy or clinical benefit. Assessment requires confidence metrics and independent experiments.

[Source](https://blog.google/innovation-and-ai/products/how-we-built-alphafold-3)
