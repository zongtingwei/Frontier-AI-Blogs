---
article_id: 4009cd96dd7293702503
source_content_hash: 9f6cdaf071f409ac266cd58efefda49b3423ae0ebc034c0ac2347470ace9e56e
source_summary_hash: 0e494dcb7f339306baa213cd1701c13a470660a46e6f8630b094d3730d573b7f
generated_at: '2026-12-16T03:46:54+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: reconstruct density maps from raw microscope movies and build atomic
  models
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:19+00:00'
  input_hash: 3cfaa2c6091c2440b0e79dba4e4223f20d6c2e77d5cdf88b8dab5adbf7f6ab0f
---

# Reconstructing molecular structures with AI: Introducing CryoAnalysisBench for cryo-EM

The post introduces CryoAnalysisBench, a benchmark built by OpenAI and Ligo Biosciences with 100 tasks covering density map reconstruction, atomic model building, local resolution improvement, and full pipeline from raw movies to models. It reports that GPT-6.2 Astra can autonomously write GPU code to perform cryo-EM analysis in an isolated container without specialized software like RELION or Coot and without internet access. On three standard samples it matched published half-map resolutions within 0.1 Å (apoferritin 1.50 Å, β-galactosidase 1.76 Å, 20S proteasome 2.03 Å), completed some datasets within hours, and achieved over 80% of complex backbone Cα lDDT above 0.85 in model building.

## Practical use

Readers learn the benchmark's task composition (50 density map reconstruction, 30 model building, 10 full pipeline, 10 local resolution), its evaluation method (comparison to expert-published structures), and Astra's specific results, useful for gauging the real capability limits of AI agents in cryo-EM data analysis.

## Evidence and limitations

Results come from OpenAI's self-built benchmark and self-reported evaluation, with expert-level performance mainly on easier complexes; in some failure cases Astra's early decisions affected later analysis, so reliability needs improvement. The conclusions reflect benchmark performance only, not independent wet-lab or clinical validation.

[Source](https://openai.com/index/reconstructing-molecular-structures-with-ai)
