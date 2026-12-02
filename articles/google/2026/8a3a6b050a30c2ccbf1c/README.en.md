# Accurate scientific data curation and citation verification with Google Antigravity

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-01

Google Antigravity's scientific workbench adds a Scientific Literature plugin with two features: Dataset Curator, which extracts and structures quantitative and qualitative data from PDFs, figures, and supplementary materials while linking to original sources, and Citation Checker, which verifies reference existence via CrossRef and OpenAlex and checks whether citations support the claims they are attached to. Official benchmarks show Gemini 4 Carbon achieving an average F1 of 0.65 for batch data curation (about $1.05/paper) and Neon 0.63 (about $0.38/paper); Citation Checker with Gemini 4 Argon achieved 90.2% precision and 70.1% recall on 969 references. A companion Paper Finder skill retrieves open-access literature via a scripted pipeline.

## Practical use

The benchmarks help evaluate AI-assisted literature data curation and citation verification and inform model/tool selection; the Curated Dataset Viewer and Citation Check Viewer's provenance tracking and interactive verification workflows offer design patterns for researchers building similar workflows; user cases (e.g., expanding the RefPlantNLR database by 410 records in a week) illustrate typical use cases and workload.

## Evidence and limitations

The data curation F1 figures are officially self-reported benchmark results, and an overall accuracy of 0.65 means roughly one in three extracted items may be wrong, requiring item-by-item human verification; existence-check recall was only 70.1%, claim-support checks depend on open-access full texts, and items flagged 'Inconclusive' need human judgment. User testimonials are individual self-reports without independent verification, and pricing reflects standard public prices as of December 1, 2026, excluding harness fees for tools such as Antigravity.

[Source](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity)
