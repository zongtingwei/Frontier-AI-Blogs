# Agentic cheminformatics with Google Antigravity

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-03

The blog introduces Cheminformatics Skills for Google Antigravity, built on RDKit with connections to ChEMBL and PubChem, where the agent handles orchestration and scientific reasoning while deterministic chemistry tools perform molecular computations. The demo uses the rigidification strategy from the lung cancer TKI drug crizotinib to lorlatinib: the agent retrieved thousands of compounds from literature in minutes, performed matched molecular pair analysis, built and validated activity prediction models (with time-split and scaffold splits), and proposed new rigidified macrocyclic molecules with synthesis routes in about an hour.

## Practical use

Shows how an agent workbench can integrate literature data extraction, MMPA, molecular ML modeling, and synthesis route recommendation to accelerate hypothesis generation and data curation in drug discovery.

## Evidence and limitations

The case uses real lung cancer drug data from public literature, and the efficiency comparison is blog-reported; the blog notes that sparse data, inter-lab assay noise, and narrow dynamic ranges limit model prediction accuracy, and computational designs are only testable hypotheses requiring experimental synthesis and validation.

[Source](https://deepmind.google/blog/agentic-cheminformatics-with-google-antigravity)
