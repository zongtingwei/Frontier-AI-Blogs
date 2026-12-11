# Reconstructing molecular structures with AI

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-10

The blog introduces CryoAnalysisBench, a benchmark of 100 tasks built jointly by OpenAI and Ligo Biosciences, covering density map reconstruction, atomic model building, local resolution improvement, and the full pipeline from raw movies to models. Without using specialized software like RELION or Coot, GPT-6.2 Astra wrote its own GPU-accelerated code and completed some dataset analyses within hours: apoferritin at 1.50 Å, beta-galactosidase at 1.76 Å, and 20S proteasome at 2.03 Å, with backbone Cα lDDT of at least 0.85 for over 80% of complexes.

## Practical use

Readers can learn the benchmark's task composition and scoring methodology plus concrete performance data for AI agents in cryo-EM analysis, useful for assessing such agents' reference capability in structural biology workflows and judging which higher-complexity samples still need expert handling.

## Evidence and limitations

The results are vendor-reported benchmark evaluations; the agent mainly achieved expert-level performance on relatively simple complexes, and in some failure cases early decision errors cascaded into later analysis, so reliability still needs improvement. The blog's conclusions are for reference only and do not represent a general replacement in real research settings.

[Source](https://openai.com/index/reconstructing-molecular-structures-with-ai)
