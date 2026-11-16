---
article_id: e5c1280da3711c1886bc
source_content_hash: 2b8f1834ba804101656c1cd7ffb8643b0a8938d0e7e12137fad90dee66919c3c
source_summary_hash: a92afc42091b6cde2930ca8247284c342fd89b0f9ae31886cf2c505c7527f059
generated_at: '2026-11-16T11:22:39+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: After processing the inputs, AlphaFold 3 assembles its predictions
  using a diffusion network
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:22:39+00:00'
  input_hash: b1b0cc5eb85eea7878d069206454a1bcc17ad71a88e4acf9fcbb66202d6efc09
---

# AlphaFold 3 predicts joint structures and interactions across biomolecule types

The blog introduces AlphaFold 3, published in Nature: given a list of molecules, it combines an improved Evoformer with a diffusion network to predict joint three-dimensional structures involving proteins, DNA, RNA, small molecules and chemical modifications. Google reported accuracy 50% higher than the best traditional methods on the PoseBusters benchmark, without requiring structural information as input. The AlphaFold Server launched at the time was free for non-commercial research; a November 2024 update stated that model code and weights had been released for academic use.

## Practical use

Can provide computational hypotheses for research on complex structures, ligand binding and antibody interactions, helping researchers select directions for experimental validation. Its drug-design applications offer research guidance.

## Evidence and limitations

The accuracy improvement is a structure-prediction benchmark result, not evidence of drug efficacy, clinical success or comprehensive wet-lab validation. The server offered most capabilities at the time, with limited selections of supported ligands, ions and modifications; the stated usage conditions were non-commercial research for the free server and academic use for the code and weights.

[Source](https://blog.google/innovation-and-ai/products/google-deepmind-isomorphic-alphafold-3-ai-model)
