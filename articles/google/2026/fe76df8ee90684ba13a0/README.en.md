# A New Deep Learning Model Maps Global Methane Emissions from Space

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-09

The blog presents MAPL-EMIT, introduced by Google and NASA’s Jet Propulsion Laboratory in a PNAS study. The model uses satellite data from NASA’s EMIT instrument and was trained on 3.6 million physics-simulated methane plumes; Google reports that it detects 50% more plumes than human experts and identifies more than 23,000 additional plumes globally, including 24 of the world’s 25 largest-emitting landfills. Google also released a global plume database and visualization app on Earth Engine, an open-source model on Kaggle, and inference tools on GitHub.

## Practical use

It can support large-scale methane-source screening, emissions verification, climate policymaking, and prioritization of follow-up field mitigation.

## Evidence and limitations

Detection depends on EMIT satellite observations, simulated training data, and model inference; the blog does not describe false positives, missed detections, or emissions-quantity uncertainty for all locations. Identifying a plume does not itself deliver mitigation or demonstrate emissions reductions, so practical use still requires ground or other observational validation.

[Source](https://blog.google/innovation-and-ai/models-and-research/google-research/mapping-global-methane-emissions-from-space)
