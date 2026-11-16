---
article_id: 23c4f130369cb97228de
source_content_hash: 65d770979c5f960c780fbf03bf7b1d739e796905b3d8ac6afb971ffcd01a0e82
source_summary_hash: d2096b4640c8ab5b74adb3e4208140ef80509d55ca4af5a88cc5bf8cf61cc1b3
generated_at: '2026-11-16T07:19:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: an agent searches through thousands of compounds, performs matched
  molecular pair analysis, and proposes
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:20:06+00:00'
  input_hash: ea779721c375cf0a6141a8ee82655a19720663aab2d1a76a298983460ba8a826
---

# Agentic cheminformatics with Google Antigravity

The blog introduces Cheminformatics Skills for Google Antigravity, built on RDKit with connections to ChEMBL and PubChem, where the agent handles orchestration and scientific reasoning while deterministic chemistry tools perform molecular computations. The demo uses the rigidification strategy from the lung cancer TKI drug crizotinib to lorlatinib: the agent retrieved thousands of compounds from literature in minutes, performed matched molecular pair analysis, built and validated activity prediction models (with time-split and scaffold splits), and proposed new rigidified macrocyclic molecules with synthesis routes in about an hour.

## Practical use

Shows how an agent workbench can integrate literature data extraction, MMPA, molecular ML modeling, and synthesis route recommendation to accelerate hypothesis generation and data curation in drug discovery.

## Evidence and limitations

The case uses real lung cancer drug data from public literature, and the efficiency comparison is blog-reported; the blog notes that sparse data, inter-lab assay noise, and narrow dynamic ranges limit model prediction accuracy, and computational designs are only testable hypotheses requiring experimental synthesis and validation.

[Source](https://deepmind.google/blog/agentic-cheminformatics-with-google-antigravity)
