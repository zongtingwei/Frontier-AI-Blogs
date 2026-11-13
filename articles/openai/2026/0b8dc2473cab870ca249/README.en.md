# Introducing GeneBench-Pro

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-30

The article introduces GeneBench-Pro, a benchmark of 129 synthetic data problems across 10 domains that evaluates whether agents can diagnose flawed data, revise hypotheses, and choose analysis paths in computational biology. Problems are deterministically scored against known data-generating processes; 82 were sent for external expert review and 10 are public. The authors report that GPT-5.6 Sol passed 28.7% of problems at the highest reasoning tier and 31.5% in Pro mode, indicating that despite progress, models still struggle to reliably carry the full pipeline from exploration to final inference.

## Practical use

Useful as a reference for its synthetic data construction, error-analysis ablations, and expert-review design when building evaluations that separate code-execution ability from scientific judgment, and for locating weaknesses in data-quality diagnosis.

## Evidence and limitations

Performance on synthetic problems cannot be directly extrapolated to real research, wet-lab work, or clinical decisions. Human time figures come from expert estimates rather than measured efficiency trials, the possibility of year-end saturation is a prediction, and current pass rates do not support replacing experts.

[Source](https://openai.com/index/introducing-genebench-pro)
