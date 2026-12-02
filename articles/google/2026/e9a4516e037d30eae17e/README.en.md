# Accurate Scientific Dataset Curation with Gemini

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/6c0b3a10644bdb2a6166bb8e49c0f5f21e2c10c60cfd6f4b619e7c7ac084e1ee.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-12-01

This report introduces dataset-curator, a skill package and interactive spreadsheet viewer running on Google's Antigravity agent platform. It uses collaborative scoping, JSON schema definition, literature search via PubMed/Europe PMC/OpenAlex/arXiv, parsing of PDF/DOCX/XLSX supplementary materials, parallel sub-agent extraction, and deterministic provenance checks to turn literature into analysis-ready tables with per-record citations linking to exact source locations. Across 12 manually curated benchmarks (1,036 open-access papers, 56,714 ground-truth rows), multi-paper batch mode with Gemini 4 Carbon and Claude Fable 5.2 reached 0.65–0.68 F1 and Gemini 4 Neon 0.61–0.63, nearly five times better than Gemini 3.5 Flash (0.12–0.13); the single-paper vs. batch performance gap narrowed from over 40% with 3.5 Flash to about 5% for Carbon/Fable/Astra. Neon cost about $0.22–$0.38 per paper versus $1.05–$1.19 for Carbon and $1.30–$1.71 for Fable. In a case study on six legume gene-association papers curated by Sabaragamuwa University experts in Sri Lanka, the model achieved 0.80–0.91 recall and 0.66–0.78 precision (inter-curator agreement was 0.60 F1); the end-to-end workflow extracted 299 genes (902 association records) from 245 papers, and synteny comparison identified 31 candidate orthologous genes potentially shortening cook time in Bambara groundnut for follow-up causal validation.

## Practical use

Researchers can build Antigravity-based literature curation pipelines for systematic review data extraction and cross-species gene–trait association aggregation; the benchmarks and scoring details (Appendix A) are publicly reproducible for cost-accuracy model selection, and the case-study prompts illustrate reusable extraction patterns like multi-cohort Boolean search and table forward-filling.

## Evidence and limitations

Evaluation was limited to open-access literature and 12 benchmarks with best accuracy around 0.65–0.68 F1, so manual verification remains needed; ontology-inconsistent fields (e.g., agricultural practices) are error-prone and expert ground truth itself contains errors and curator disagreement. The 31 candidate genes are computational prioritization only, without wet-lab or CRISPR causal validation; prices and harness versions were fixed around December 1, 2026 and may change; two models triggered safety refusals without the skill framework, leaving those benchmarks missing.

[Source](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf)
