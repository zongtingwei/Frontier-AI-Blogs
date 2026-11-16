---
article_id: fe76df8ee90684ba13a0
source_content_hash: 63c5f061ce45be1b9169f18442543549058d1224455928144669412bc563e85a
source_summary_hash: a6f803f70074823a1cda3a21366b4c52a2638dbeddde625b817f97fc9817a9a1
generated_at: '2026-11-16T13:05:02+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Google and NASA’s Jet Propulsion Laboratory (JPL) introduced MAPL-EMIT,
  an AI model that tracks methane emissions globally from space
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:05:02+00:00'
  input_hash: e65cbaa406dbe8cfe1b55d9d20cc8235cf5cf1eef9d5124fe2a00630b45a8d88
---

# A New Deep Learning Model Maps Global Methane Emissions from Space

The blog presents MAPL-EMIT, introduced by Google and NASA’s Jet Propulsion Laboratory in a PNAS study. The model uses satellite data from NASA’s EMIT instrument and was trained on 3.6 million physics-simulated methane plumes; Google reports that it detects 50% more plumes than human experts and identifies more than 23,000 additional plumes globally, including 24 of the world’s 25 largest-emitting landfills. Google also released a global plume database and visualization app on Earth Engine, an open-source model on Kaggle, and inference tools on GitHub.

## Practical use

It can support large-scale methane-source screening, emissions verification, climate policymaking, and prioritization of follow-up field mitigation.

## Evidence and limitations

Detection depends on EMIT satellite observations, simulated training data, and model inference; the blog does not describe false positives, missed detections, or emissions-quantity uncertainty for all locations. Identifying a plume does not itself deliver mitigation or demonstrate emissions reductions, so practical use still requires ground or other observational validation.

[Source](https://blog.google/innovation-and-ai/models-and-research/google-research/mapping-global-methane-emissions-from-space)
