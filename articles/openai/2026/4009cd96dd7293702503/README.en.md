# Reconstructing molecular structures with AI

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-10

OpenAI and Ligo Biosciences released CryoAnalysisBench, a benchmark of 100 tasks covering density map reconstruction, atomic model building, local resolution improvement, and end-to-end pipelines. GPT-6.2 Astra can autonomously reconstruct density maps from raw microscope movies and build atomic models from sequences, writing its own GPU analysis software rather than relying on RELION or Coot; on three standard samples its half-map resolutions came within 0.1 Å of deposited structures (apoferritin 1.50 Å, beta-galactosidase 1.76 Å, 20S proteasome 2.03 Å), with some tasks completed within hours. For model building, over 80% of complexes had backbones matching expert structures (C-alpha lDDT >= 0.85).

## Practical use

Useful for understanding the current capability limits of AI agents in cryo-EM analysis, benchmark task design and evaluation methods, and failure cases (where early decisions affect later analysis), as a reference for assessing automation of structural biology workflows.

## Evidence and limitations

Results are based on the blog's officially reported benchmarks; Astra mainly reaches near-expert performance on relatively simple complexes, and the resolution and lDDT figures are self-reported, not independently peer-reviewed. Failure cases show performance is not fully reliable and it does not replace expert judgment.

[Source](https://openai.com/index/reconstructing-molecular-structures-with-ai)
