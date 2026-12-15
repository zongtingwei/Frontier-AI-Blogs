---
article_id: 4009cd96dd7293702503
source_content_hash: 2d2155cc442932e01cac69eca377611734da28728bde40396876c2275c4703f0
source_summary_hash: 350b2c5a9e9c9b496632f9d608997ef78c65bd71bafc5582eb23c42927047f8b
generated_at: '2026-12-15T03:54:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Astra can reconstruct density maps from raw microscope movies and build
  atomic models from supplied maps
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-15T03:55:27+00:00'
  input_hash: 6c7a41c7db4981fac0b4b29640233db197633bccef8dcb407387611c11536940
---

# Reconstructing molecular structures with AI

OpenAI and Ligo Biosciences released CryoAnalysisBench, a benchmark of 100 tasks covering density map reconstruction, atomic model building, local resolution improvement, and end-to-end pipelines. GPT-6.2 Astra can autonomously reconstruct density maps from raw microscope movies and build atomic models from sequences, writing its own GPU analysis software rather than relying on RELION or Coot; on three standard samples its half-map resolutions came within 0.1 Å of deposited structures (apoferritin 1.50 Å, beta-galactosidase 1.76 Å, 20S proteasome 2.03 Å), with some tasks completed within hours. For model building, over 80% of complexes had backbones matching expert structures (C-alpha lDDT >= 0.85).

## Practical use

Useful for understanding the current capability limits of AI agents in cryo-EM analysis, benchmark task design and evaluation methods, and failure cases (where early decisions affect later analysis), as a reference for assessing automation of structural biology workflows.

## Evidence and limitations

Results are based on the blog's officially reported benchmarks; Astra mainly reaches near-expert performance on relatively simple complexes, and the resolution and lDDT figures are self-reported, not independently peer-reviewed. Failure cases show performance is not fully reliable and it does not replace expert judgment.

[Source](https://openai.com/index/reconstructing-molecular-structures-with-ai)
