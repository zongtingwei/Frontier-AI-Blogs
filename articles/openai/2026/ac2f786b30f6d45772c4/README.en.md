# GPT-6 models demonstrate intrinsic protein-design capabilities

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-24

OpenAI's GPT-6 series models can design protein structures, sequences, and predict molecular docking using only reasoning and general code, without calling specialized biology models. In computational evaluations, the latest models matched or beat specialized models on most of 14 protein tasks, but full protein structure prediction still lagged clearly (internal models averaged TM-score 0.38 vs ESMFold2's 0.93). In wet-lab experiments with Onava, 35 of 322 minibinders (10.9%) showed binding positivity; sequence-redesigned minibinders reached 85% (75/88) on MDM2, 62% on VEGF-A, and 14% on PD-1; antibody binding-loop redesign showed binding in 128 of 182 cases (70%).

## Practical use

Readers get concrete performance data for a general-purpose model on backbone generation, sequence redesign, motif scaffolding, docking prediction, and mutation-effect ranking, plus details of the wet-lab pipeline (candidate screening aided by specialized models like SolubleMPNN and ProteinMPNN) for translating designs into verifiable lab results.

## Evidence and limitations

The design pipeline still relied on specialized models like Boltz-2 and ESMFold2 for candidate screening, and does not demonstrate end-to-end zero-shot minibinder generation; high scores on sequence-inference benchmarks may partly reflect memorization. Binding evidence is limited to binding positivity—specificity, stability, bioactivity, and therapeutic effect were not verified; some public benchmark data may have appeared in training, and company-reported results and preprint conclusions are for reference only.

[Source](https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities)
