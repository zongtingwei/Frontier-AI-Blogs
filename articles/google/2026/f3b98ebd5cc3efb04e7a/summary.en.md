---
article_id: f3b98ebd5cc3efb04e7a
source_content_hash: 3afe79ccdb1999a885bc73f8d03b7e4a80f3d38f164c4ebcb5766a45bb695191
source_summary_hash: 371f079cf88bb6eb3ea13f1b422bef8df9adeb91f697c9e9ff963686a2f6a907
generated_at: '2026-12-11T03:01:16+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: AlphaFold Kinome predicts how a cell’s signaling enzymes
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-11T03:01:16+00:00'
  input_hash: 2a712e9930b9aa2eb4b7b37eb713167a6cc6e981a5d138b3da5ecd0dc24c6664
---

# AlphaFold Kinome predicts kinase signaling networks

The blog introduces AlphaFold Kinome, built on AlphaFold 3, which jointly models kinases, full-length target proteins, and chemical cofactors; more than 150 million predictions across six species were released with EMBL-EBI. Official evaluations report a typical top-12 rank for a known kinase at tested human sites versus top 33 for wet-lab peptide screens. Trained only on human and mouse data, it achieved a median rank of 4 in fission yeast, and live-cell experiments supported several newly predicted Ark1 targets.

## Practical use

Confidence-scored kinase rankings can narrow laboratory candidate lists and help reconstruct pathways and formulate testable signaling hypotheses.

## Evidence and limitations

Most outputs remain computational predictions and do not establish cellular colocalization or replace experimental confirmation; Very Low trust sites are flagged for abstention. Ark1 live-cell validation covers the tested yeast targets, and the reported metrics do not establish performance in every species or any clinical benefit.

[Source](https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell)
