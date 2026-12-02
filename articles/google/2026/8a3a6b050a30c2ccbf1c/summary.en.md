---
article_id: 8a3a6b050a30c2ccbf1c
source_content_hash: 80e2ef5a7448eac17db664d5a5f0df7b1194c3b44017dab65aec8f2b747663ea
source_summary_hash: 5a3913cc76fb9d1b25cb8f91997dbcf1336f58b19d21796970d7eb00329e0cc7
generated_at: '2026-12-02T01:36:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Dataset Curator and Citation Checker bring rigorous literature workflows
  to Google Antigravity
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-02T01:37:01+00:00'
  input_hash: 2ebf0bb27d7d64225a4eb002fb8b021bfed62e4acdc4d49605e0ce687b116f0a
---

# Accurate scientific data curation and citation verification with Google Antigravity

Google Antigravity's scientific workbench adds a Scientific Literature plugin with two features: Dataset Curator, which extracts and structures quantitative and qualitative data from PDFs, figures, and supplementary materials while linking to original sources, and Citation Checker, which verifies reference existence via CrossRef and OpenAlex and checks whether citations support the claims they are attached to. Official benchmarks show Gemini 4 Carbon achieving an average F1 of 0.65 for batch data curation (about $1.05/paper) and Neon 0.63 (about $0.38/paper); Citation Checker with Gemini 4 Argon achieved 90.2% precision and 70.1% recall on 969 references. A companion Paper Finder skill retrieves open-access literature via a scripted pipeline.

## Practical use

The benchmarks help evaluate AI-assisted literature data curation and citation verification and inform model/tool selection; the Curated Dataset Viewer and Citation Check Viewer's provenance tracking and interactive verification workflows offer design patterns for researchers building similar workflows; user cases (e.g., expanding the RefPlantNLR database by 410 records in a week) illustrate typical use cases and workload.

## Evidence and limitations

The data curation F1 figures are officially self-reported benchmark results, and an overall accuracy of 0.65 means roughly one in three extracted items may be wrong, requiring item-by-item human verification; existence-check recall was only 70.1%, claim-support checks depend on open-access full texts, and items flagged 'Inconclusive' need human judgment. User testimonials are individual self-reports without independent verification, and pricing reflects standard public prices as of December 1, 2026, excluding harness fees for tools such as Antigravity.

[Source](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity)
