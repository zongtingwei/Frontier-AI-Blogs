# Introducing Hy3

[Tencent Hunyuan blogs](../../../../indexes/en/tencent/README.md) · [Browse by year](../../../../indexes/en/tencent/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-08

Tencent Hunyuan released Hy3, building on the April preview with expanded high-quality post-training data and strengthened RL training; the company claims performance comparable to flagship open-source models with 2-5x more parameters. In blind tests, 270 experts scored Hy3 2.67/4 on real work tasks versus GLM-5.1's 2.51/4. Tencent also reports internal product improvements: hallucination rate dropped from 12.5% to 5.4%, multi-turn test question rate from 17.4% to 7.9%, and WorkBuddy task success rose from 72% to 90% with 34% lower average completion time. The model is open-sourced under Apache 2.0, with API pricing of 1 yuan per million input tokens, 4 yuan output, and 0.25 yuan cached input.

## Practical use

Provides Hy3's officially claimed capabilities, specific benchmark numbers, and pricing for model selection and trialing in code generation, office automation, and customer service. Open weights are available on GitHub, HuggingFace, ModelScope, and AtomGit.

## Evidence and limitations

All figures are Tencent-reported internal evaluations and product statistics, not verified by third parties; benchmark charts are images that cannot be checked against specific values. Comparison targets GLM-5.1/GLM-5.2, scaffolding details, and model parameter sizes are not fully specified.

[Source](https://hunyuan.tencent.com/hy3)
