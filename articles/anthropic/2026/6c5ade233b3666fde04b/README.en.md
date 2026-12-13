# Evaluating Claude's bioinformatics research capabilities with BioMysteryBench

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-29

Anthropic introduced BioMysteryBench, a set of 99 bioinformatics questions written by domain experts based on real sequencing and other data, with objective ground-truth answers derived from controllable data properties or orthogonally validated metadata. Claude answered using standard bioinformatics tools, databases, and analysis code in a container; 76 questions had human expert solutions as a baseline and 23 were difficult questions experts failed to solve. Results show rapid capability gains across Claude generations, with the latest model reliably solving most human-solvable questions and Claude Mythos Preview reaching a 30% solve rate on expert-difficult questions, outperforming a panel of five experts on some tasks; model strategies included leveraging internal knowledge and cross-validating with multiple methods under uncertainty.

## Practical use

The benchmark's design—method-agnostic, objective answers, and allowance for superhuman questions—offers a reference for evaluating AI scientific capability; the BioMysteryBench-preview dataset is available on Hugging Face, and the multi-method convergence strategy can inform analysis workflows.

## Evidence and limitations

Results are Anthropic's self-reported benchmark evaluation covering only bioinformatics analysis tasks, not wet-lab validation or clinical outcomes; unsolved expert-difficult questions may simply be unsolvable. CompBioBench results from Genentech and Roche are likewise company-reported, with figures as stated in the original text.

[Source](https://www.anthropic.com/research/Evaluating-Claude-For-Bioinformatics-With-BioMysteryBench)
