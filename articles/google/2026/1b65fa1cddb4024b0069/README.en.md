# Checking Scientific Citations with Antigravity

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/77fdcffc318b6acb56bc3ab3dc7f3f31948a4150660ac3aa34c1b37daadc7ef2.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-11-30

A technical report from Google DeepMind describes citation-checker, a skill on the Antigravity platform for verifying citations in scientific literature. The system decomposes verification into five stages: parsing references and attribution claims, checking citation existence and metadata consistency via a cascade of CrossRef, OpenAlex, and web search, retrieving cited-paper full text, using NLI to check each claim sentence-by-sentence against the source, and presenting metadata comparisons, claim verdicts, and evidence snippets interactively in a citation-check-viewer sidebar. On a dataset of 969 citations from 17 ICLR 2025 papers, existence checking (Gemini 4 Argon) achieved 90.2% precision and 70.1% recall; attribution claim identification (Gemini 4 Carbon) reached 74.1% precision and 90.8% recall; claim checking (Gemini 4 Carbon) achieved 95.1% precision, 76.2% recall, and 86% accuracy, approaching human inter-annotator agreement of 85%. The report emphasizes the system is designed for transparency and human review, not to replace human judgment.

## Practical use

Useful for understanding how to engineer automated citation checking: decomposing verification into calibratable atomic steps, mixing deterministic scripts with LLM calls in orchestration, cascaded retrieval to prevent citation hallucination, and evaluation dataset construction with metrics for each component—directly applicable to building literature audit or fact-checking systems.

## Evidence and limitations

Evaluation is limited to ICLR 2025 paper citations and OpenAlex open-access corpora, and varying full-text availability across fields affects checking quality. The system does not assess cited literature quality (citations, journal reputation), handle synthesis of differing conclusions or literature obsolescence, and its reported performance rests on specific model versions and small annotated datasets whose labeling baselines (e.g., worth-flagging thresholds) depend on the use case.

[Source](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf)
