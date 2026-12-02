# HyBioBench: Evaluating AI Agents on Real-World Life Science Research

[Tencent Hunyuan blogs](../../../../indexes/en/tencent/README.md) · [Browse by year](../../../../indexes/en/tencent/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-01

Tencent Hunyuan and the Tencent AI for Life Sciences Lab introduce HyBioBench, an agent benchmark built from real research problems in their labs. It contains 19 tasks across five areas (microbiology and genomics, single-cell and spatial omics, protein structure and interactions, genetic variants and clinical medicine, drug and small-molecule modeling), split into 13 end-to-end tasks gated by expert reference solutions (main metric and all biological submetrics must pass simultaneously) and 6 specialist tasks with continuous metrics. All tasks are packaged in the open-source Harbor format, run 5 times per task under a unified Claude Code environment (665 valid runs total); GPT-6 Astra and GPT-6.1 Sol achieve the highest single-run pass rates (78.5% and 72.3%), Hy4 reaches 50.8% at one-fifth to one-twentieth the cost of the GPT-6 series, and case analysis attributes gaps to writing 3D physics algorithms from scratch, cross-donor anatomical localization, and overfitting resistance on small development sets.

## Practical use

Useful for understanding task design and scoring protocols for life-science agent evaluation (R-2σ pass thresholds, low-homology train/test splits) and for comparing seven frontier models, helping choose a research-assistant model and judge which dry-lab steps can be automated, such as ADMET modeling and spatial expression prediction.

## Evidence and limitations

Results are self-reported benchmark scores from an official blog, covering only dry-lab computational tasks with no wet-lab or clinical validation. Tasks come from Tencent's own labs, so pass rates and expert thresholds depend on internal reference solutions, and scores are single-point results under a specific environment and inference setting, subject to run-to-run variance and not directly generalizable to other research scenarios.

[Source](https://hunyuan.tencent.com/hybiobench)
