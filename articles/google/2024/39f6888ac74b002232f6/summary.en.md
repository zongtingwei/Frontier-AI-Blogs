---
article_id: 39f6888ac74b002232f6
source_content_hash: 73dc5c005bd7f97a46794160637dca2c26527341c15d9cab687b86b2edc32a20
source_summary_hash: 5f81e40cbb9d8f62afd4637509f744d689011e464230b65a788326fd48723b88
generated_at: '2026-11-16T11:21:23+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: AlphaFold 3 uses a generative model that’s based on diffusion
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:23+00:00'
  input_hash: 33e984580beee979ac97ecbff35ec25bd593fe815b0982f24a917987b1deff74
---

# Building AlphaFold 3: broader molecular coverage, diffusion generation and disorder distillation

The blog explains how AlphaFold 3 extends protein structure prediction to molecular complexes containing DNA, RNA and ligands by broadening the molecular types in its training data and replacing the custom geometry module in the final structure-generation stage with a diffusion-based generative model. Because disordered protein regions were absent from the training data, the diffusion model incorrectly generated ordered structures, prompting the team to use AlphaFold 2 predictions for distillation training. Google also describes AlphaFold Server, which requires no coding and outputs structures and confidence metrics, and reports that it had generated more than one million structures since launch.

## Practical use

Helps explain architectural changes for jointly modeling multiple biomolecule types and the use of predictions from an existing model as supplementary training signals; it offers methodological reference value for research on molecular binding, chemical modifications and drug design.

## Evidence and limitations

This interview-based technical overview does not provide detailed benchmarks, error distributions or experimental validation protocols. Structure and interaction predictions are computational results; usage volume does not establish accuracy, nor does it directly demonstrate binding affinity, drug efficacy or clinical benefit. Assessment requires confidence metrics and independent experiments.

[Source](https://blog.google/innovation-and-ai/products/how-we-built-alphafold-3)
