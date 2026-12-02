---
article_id: 1b65fa1cddb4024b0069
source_content_hash: cb0707c17e749875286b38705e001667918a2a426b4a8fd584d6c11d5b121136
source_summary_hash: 2315470dfddeb62261063cd84cc0bf10745f88d3de000b5855865c4266004aec
generated_at: '2026-12-02T01:48:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we describe a scientific citation checking skill, citation-checker,
  for Antigravity
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-02T01:49:03+00:00'
  input_hash: 5901fc93f97388b5b25d2da70790402e622f811979acc90f2e75c45840995dbe
---

# Checking Scientific Citations with Antigravity

A technical report from Google DeepMind describes citation-checker, a skill on the Antigravity platform for verifying citations in scientific literature. The system decomposes verification into five stages: parsing references and attribution claims, checking citation existence and metadata consistency via a cascade of CrossRef, OpenAlex, and web search, retrieving cited-paper full text, using NLI to check each claim sentence-by-sentence against the source, and presenting metadata comparisons, claim verdicts, and evidence snippets interactively in a citation-check-viewer sidebar. On a dataset of 969 citations from 17 ICLR 2025 papers, existence checking (Gemini 4 Argon) achieved 90.2% precision and 70.1% recall; attribution claim identification (Gemini 4 Carbon) reached 74.1% precision and 90.8% recall; claim checking (Gemini 4 Carbon) achieved 95.1% precision, 76.2% recall, and 86% accuracy, approaching human inter-annotator agreement of 85%. The report emphasizes the system is designed for transparency and human review, not to replace human judgment.

## Practical use

Useful for understanding how to engineer automated citation checking: decomposing verification into calibratable atomic steps, mixing deterministic scripts with LLM calls in orchestration, cascaded retrieval to prevent citation hallucination, and evaluation dataset construction with metrics for each component—directly applicable to building literature audit or fact-checking systems.

## Evidence and limitations

Evaluation is limited to ICLR 2025 paper citations and OpenAlex open-access corpora, and varying full-text availability across fields affects checking quality. The system does not assess cited literature quality (citations, journal reputation), handle synthesis of differing conclusions or literature obsolescence, and its reported performance rests on specific model versions and small annotated datasets whose labeling baselines (e.g., worth-flagging thresholds) depend on the use case.

[Source](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf)
