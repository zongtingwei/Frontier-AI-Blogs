# Using thousands of AI agents to uncover new leads in biological data

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-21

OpenAI, PerturbAI, and Scripps Research distributed an analysis task across thousands of AI agents powered by GPT-Rosalind, analyzing whole-brain CRISPR atlas data from millions of mouse brain cells in 32 minutes. Each agent handled one gene perturbation, combined with literature search to generate reports that were aggregated into a 'reasoning atlas' connecting genes, cellular effects, and literature, now publicly available on GitHub. The team estimates equivalent manual analysis would take months to a year; the agents reproduced human findings and surfaced new leads such as differing cerebellar effects of Tsc1 and Tsc2 and a possible link between Dctn1 perturbation and upregulation of cholesterol synthesis genes.

## Practical use

Researchers can access the public reasoning atlas to compare related genes, review agent-generated testable hypotheses (e.g., around DCTN1 and neuronal cholesterol distribution), and prioritize follow-up wet-lab work; they can also use the observed literature-coverage gap between distributed and single-agent setups (over 700 vs. 11 citations at maximum load) to design similar large-scale analysis pipelines.

## Evidence and limitations

The biological connections (e.g., cholesterol regulation and neurodegeneration) are unverified hypotheses based on mouse CRISPR data and agent literature interpretation, with no wet-lab or clinical validation; the time savings are the team's estimate, and 75% of the blinded expert-preference data is self-reported by the blog.

[Source](https://openai.com/index/scaling-ai-research-for-complex-biological-data)
