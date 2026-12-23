---
article_id: 0b8dc2473cab870ca249
source_content_hash: 4b42b9c473ca6b657cae1188247c712bd3d8529c6effb9b4fef3466f3db37e1b
source_summary_hash: c77127161e6b10e095a6c0489bfbb3d6540cd7fbd219cc391e6085ac3cc2d55c
generated_at: '2026-12-23T01:40:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: GPT‑5.6 Sol, attains a pass rate of 28.7% at the highest reasoning
  level
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:45+00:00'
  input_hash: 13af8b2be9245122c483d7d497ee6b73c378967f65628e7effe3699383c97d4d
---

# Introducing GeneBench-Pro

OpenAI introduces GeneBench-Pro, a research-grade benchmark testing AI models' ability to handle ambiguity and make higher-order judgments in computational biology, covering genomics, quantitative biology, and translational medicine. It has 129 questions across 10 domains and 21 subfields; questions are synthetically constructed so the organizers know the full causal structure and directly simulate the data-generating process, enabling deterministic scoring of correctness. The strongest model, GPT-5.6 Sol, achieved a 28.7% pass rate at the highest reasoning level (31.5% in Pro mode), far above the sub-5% of earlier GPT-5; reviewers estimated each question would take a human expert roughly 20-40 hours.

## Practical use

Useful for understanding how to evaluate models' research taste (analysis-path choice, hypothesis revision, when results justify decisions) and how to build synthetic benchmarks that avoid common failure modes in multi-step biology tasks; the 10 open representative questions and case studies illustrate question format and failures, e.g., experts noting that most agents are insufficiently cautious about data anomalies like ancestor sample swaps.

## Evidence and limitations

Model results are as officially reported at blog publication, not current; the benchmark was developed and hardened using GPT models, and the blog itself notes possible bias against the GPT family, creating self-evaluation bias risk. The blog says the benchmark may saturate within a year at current progress and that AI agents remain far too unreliable to replace human experts; pass rates and comparisons to expert time and inference cost are self-reported, with no wet-lab or clinical validation involved.

[Source](https://openai.com/index/introducing-genebench-pro)
