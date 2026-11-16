---
article_id: 232a72ad4f5f0a65bc39
source_content_hash: ac0bed5607500b362827ef50c7e970a889bdd5fee72f447a0ee1a1a9cd2ed4b5
source_summary_hash: ac19b4ea4fc4ff450cf6747f9a0447978bf1c0c2d6e01abe355fd580dbe9f979
generated_at: '2026-11-16T11:11:59+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: This segmentation process is an essential but time-consuming step when
  planning radiotherapy treatment.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:59+00:00'
  input_hash: 3bb0d6db87d1a0985690d114124e584235977225d80ffbb044b11b4865bd2167
---

# AI-Assisted Segmentation and Planning for Head and Neck Radiotherapy

Early results from DeepMind's partnership with UCLH suggested that AI could segment head-and-neck cancer scans to a standard similar to expert clinicians in a fraction of the time, targeting the radiotherapy-planning task of outlining treatment areas and healthy tissue to avoid. The team also open-sourced a surface-distance metric intended to better reflect clinical processes and a test set of high-quality segmentations from sites unseen by the model; the next phase would use human evaluation to test the algorithms in a clinical environment.

## Practical use

Researchers can reuse the public metric and test set to evaluate automatic segmentation and follow the study's progression from offline generalisation testing towards clinical human evaluation.

## Evidence and limitations

These were early research results: operation in real clinical settings had not been demonstrated, nor had shorter diagnosis-to-treatment waits, support for adaptive radiotherapy, or improved patient outcomes been validated.

[Source](https://deepmind.google/blog/using-ai-to-plan-head-and-neck-cancer-treatments)
