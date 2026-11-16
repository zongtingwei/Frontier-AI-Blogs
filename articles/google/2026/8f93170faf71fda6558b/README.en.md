# Beyond tree cover: mapping the world's forest types

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-22

Google DeepMind, Google Research, WRI, and IIASA released ForTy 2020, a map classifying every 10-meter patch of land globally into six FAO-defined categories: primary forest, naturally regenerating forest, planted forest, plantation forest, cash crop/agroforestry, and other land. The model was trained on roughly 1.7 million expert-labeled points and AlphaEarth Foundations satellite embeddings, and validated on over 9,000 random sites, achieving 90% accuracy on forest type classification and 95% on forest vs. non-forest distinction. It also includes a year-by-year change time series from 2017 to 2025, revealing hidden transitions such as natural forest being replaced by plantations or farmland.

## Practical use

The maps support EU Deforestation Regulation (EUDR) compliance checks, supply chain deforestation risk screening, conservation funding decisions, and forest change research; both the map and time series are freely available under open licenses on Google Earth Engine, with per-category probability scores so users can adjust thresholds for regional accuracy needs.

## Evidence and limitations

The accuracy figures come from the official validation report; since some classes depend on land use rather than appearance, the model relied on targeted re-checks of labels in difficult areas and may still have local errors. The time series is an early version that officials say will keep improving, and users should verify critical parcels with high-resolution imagery.

[Source](https://deepmind.google/blog/beyond-tree-cover-mapping-the-worlds-forest-types)
