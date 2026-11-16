---
article_id: c0c675701eabbdf64c59
source_content_hash: 0fc991734cf17840c5c0c14f34ea5f09da4d6d6d228803aa47aef682f50675bc
source_summary_hash: 2e5021ab40cd052a389b209625aa87a589786693fab37190f16cc3ae0d7b0652
generated_at: '2026-11-16T11:05:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: these structure predictions have not been experimentally verified
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:33+00:00'
  input_hash: 4d287f5048e41ae4ce67b0e7b9d9b95552768ec4f57f9ec4c3ea71c59638ec78
---

# Computational Predictions of Protein Structures Associated with COVID-19

During the 2020 pandemic, DeepMind used its AlphaFold system to release structure predictions for several understudied SARS-CoV-2 proteins (membrane protein, 3a, Nsp2, Nsp4, Nsp6, and papain-like proteinase C-terminal domain), gaining confidence by matching predictions against the experimentally determined spike protein structure in the PDB, with per-residue confidence scores. Released without peer review under a CC-BY license, the predictions served as a hypothesis-generation tool. An August 2020 update notes that after an experimental ORF3a structure was deposited, their second-ranked model agreed closely with it, prompting release of updated (v3) predictions for five undetermined proteins.

## Practical use

Demonstrates how computational structure prediction can rapidly supply hypotheses during a public health emergency, and how to sanity-check predictions against experimental structures; of historical reference value for structural biologists studying these proteins.

## Evidence and limitations

All predictions were unverified experimentally, with accuracy explicitly uncertain, and focused on proteins lacking suitable templates; in the ORF3a case the top model had partially incorrect topology and only the second-ranked model matched experiments, indicating limited reliability.

[Source](https://deepmind.google/blog/computational-predictions-of-protein-structures-associated-with-covid-19)
