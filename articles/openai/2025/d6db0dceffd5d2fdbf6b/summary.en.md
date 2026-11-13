---
article_id: d6db0dceffd5d2fdbf6b
source_content_hash: 4e229f001241c6a593bf36dc21ba1f7e354642a4aeaf3fef20c66cee812b293c
source_summary_hash: 0bf1cc8d26ee7d208a6fdadf3a84e4e0e55a637b4833ca7c2c8c562fbd7ac715
generated_at: '2026-11-13T15:45:32+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: To grade the 220 open-sourced gold subset, we conducted blinded expert
  pairwise comparisons,
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: 3467e9a14b30c638917cf5ff6ec6d40361589ea621fbf1852e4e7e7fb72e5ac6
---

# GDPval: Evaluating AI Performance on Real-World Economically Valuable Tasks

GDPval selects 44 occupations across nine industries using US industry value added, occupational pay and the share of digital tasks, and draws on professionals averaging 14 years of experience to construct 1,320 tasks that undergo automated screening and an average of five human reviews, with a curated 220-task subset of requests and reference files released publicly. Occupational experts blindly compare model and human deliverables: Claude Opus 4.1 performs best among models tested at the time, with 47.6% of deliverables rated better than or equal to human work and particular strength in visual layout, while GPT-5 is stronger in accuracy and instruction following; additional reasoning effort, richer context and improved agent execution workflows help, and measures such as prompting models to inspect rendered outputs increase the human-preference win rate by 5 percentage points. An experimental automated grader agrees with experts approximately 66% of the time, below the 71% agreement between experts; scenario estimates that include human review and rework after failures give speed and cost improvement ratios of 1.12 and 1.18 for one GPT-5 attempt followed by human remediation, indicating potential workflow benefits rather than evidence of actual enterprise productivity gains or job replacement.

## Practical use

The public tasks can support comparisons of model deliverable quality for documents, spreadsheets and presentations. Expert pairwise grading, analysis of formatting errors and review-cost models provide references for designing knowledge-work evaluations that require human acceptance.

## Evidence and limitations

Tasks mainly involve one-off digital deliverables with explicitly supplied context, excluding physical work, complex interpersonal collaboration and substantial tacit knowledge; models have different tool configurations, and output style may influence blinded judgments. Efficiency gains come from scenario calculations, human completion times include self-reported estimates, and catastrophic-error costs are excluded; automated grading has preference biases and is inapplicable to 12 of the 220 tasks.

[Source](https://arxiv.org/pdf/2510.04374)
