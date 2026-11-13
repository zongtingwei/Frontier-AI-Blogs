---
article_id: ad94bc9ac99df11414ca
source_content_hash: cc50efcb5be27d284aee093a104b51a25784245c4b5a4ef1a5c15a3a61cb5df2
source_summary_hash: 68e005bbd05f54e8f2f7e15cbd4a85602ef4c772ea093ac181ecbbcc042d0b67
generated_at: '2026-11-13T15:53:34+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Enabling browsing for GPT-4o led to a modest improvement in accuracy
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: b910a994ebd63d1ed5d8431eeba1791b700c64a1d6896cf4c236b36fafd9c654
---

# BrowseComp: A Challenging Information Retrieval Benchmark for Browsing Agents

BrowseComp contains 1,266 human-written factual retrieval questions that describe people, events, or works indirectly through multiple constraints, requiring persistent browsing and changes in search strategy to find short answers whose semantic equivalence to references is judged by a model; construction included checking whether contemporary models could solve questions or simple searches could directly reveal answers, plus time-limited human verification of a subset. Of 1,255 questions attempted by humans, 29.2% were reported solved, with 86.4% of those answers matching the references; accuracy at the time was 0.6% for GPT-4o without browsing, 1.9% with browsing, 9.9% for o1, and 51.5% for Deep Research, although Deep Research had received training for this type of task and browsing models still showed substantial confidence-calibration problems. Increasing computation within individual browsing attempts improved scores, and, with 64 candidate answers per question, Best-of-N selection by highest self-reported confidence outperformed majority and confidence-weighted voting; these results support studying difficult retrieval and computation budgets but do not establish performance on everyday queries, long-form answers, or ambiguity handling.

## Practical use

The benchmark can compare browsing agents' search persistence, strategy adaptation, and reasoning, and measure gains from per-attempt computation budgets, parallel sampling, and answer aggregation. It also highlights the need to report accuracy and confidence reliability separately.

## Evidence and limitations

Questions were screened for difficulty against models available at the time and do not represent real user requests; constructing questions backward from answers cannot ensure that references include every valid answer, and grading relies on model judgments of semantic equivalence. Human participants were not professional investigators, Deep Research's task-specific training complicates cross-model comparisons, and the report separately records removing 21 questions after review for formatting, ambiguity, or answer problems.

[Source](https://cdn.openai.com/pdf/5e10f4ab-d6f7-442e-9508-59515c65e35d/browsecomp.pdf)
