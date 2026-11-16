---
article_id: 8f93170faf71fda6558b
source_content_hash: 316eb8a46439625194aafb6604200ead89cafae1a7f3f606d8c5d824838314e0
source_summary_hash: 1ae01d18ef16990416273a39dc61ed51a97782afaceed263aa185c77954640cd
generated_at: '2026-11-16T07:28:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: ForTy picked the right forest type 90% of the time, and told forest
  apart from non-forest land 95% of the time
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:28:37+00:00'
  input_hash: fef9529374dff6117f0ad0f757893a5b23992b3ba1f62b5dbb6e668a6a71c61d
---

# Beyond tree cover: mapping the world's forest types

Google DeepMind, Google Research, WRI, and IIASA released ForTy 2020, a map classifying every 10-meter patch of land globally into six FAO-defined categories: primary forest, naturally regenerating forest, planted forest, plantation forest, cash crop/agroforestry, and other land. The model was trained on roughly 1.7 million expert-labeled points and AlphaEarth Foundations satellite embeddings, and validated on over 9,000 random sites, achieving 90% accuracy on forest type classification and 95% on forest vs. non-forest distinction. It also includes a year-by-year change time series from 2017 to 2025, revealing hidden transitions such as natural forest being replaced by plantations or farmland.

## Practical use

The maps support EU Deforestation Regulation (EUDR) compliance checks, supply chain deforestation risk screening, conservation funding decisions, and forest change research; both the map and time series are freely available under open licenses on Google Earth Engine, with per-category probability scores so users can adjust thresholds for regional accuracy needs.

## Evidence and limitations

The accuracy figures come from the official validation report; since some classes depend on land use rather than appearance, the model relied on targeted re-checks of labels in difficult areas and may still have local errors. The time series is an early version that officials say will keep improving, and users should verify critical parcels with high-resolution imagery.

[Source](https://deepmind.google/blog/beyond-tree-cover-mapping-the-worlds-forest-types)
