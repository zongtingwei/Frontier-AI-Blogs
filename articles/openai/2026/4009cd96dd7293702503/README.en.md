# Reconstructing molecular structures with AI: Introducing CryoAnalysisBench for cryo-EM

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-10

The post introduces CryoAnalysisBench, a benchmark built by OpenAI and Ligo Biosciences with 100 tasks covering density map reconstruction, atomic model building, local resolution improvement, and full pipeline from raw movies to models. It reports that GPT-6.2 Astra can autonomously write GPU code to perform cryo-EM analysis in an isolated container without specialized software like RELION or Coot and without internet access. On three standard samples it matched published half-map resolutions within 0.1 Å (apoferritin 1.50 Å, β-galactosidase 1.76 Å, 20S proteasome 2.03 Å), completed some datasets within hours, and achieved over 80% of complex backbone Cα lDDT above 0.85 in model building.

## Practical use

Readers learn the benchmark's task composition (50 density map reconstruction, 30 model building, 10 full pipeline, 10 local resolution), its evaluation method (comparison to expert-published structures), and Astra's specific results, useful for gauging the real capability limits of AI agents in cryo-EM data analysis.

## Evidence and limitations

Results come from OpenAI's self-built benchmark and self-reported evaluation, with expert-level performance mainly on easier complexes; in some failure cases Astra's early decisions affected later analysis, so reliability needs improvement. The conclusions reflect benchmark performance only, not independent wet-lab or clinical validation.

[Source](https://openai.com/index/reconstructing-molecular-structures-with-ai)
