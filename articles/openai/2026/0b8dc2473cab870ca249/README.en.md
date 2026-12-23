# Introducing GeneBench-Pro

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-30

OpenAI introduces GeneBench-Pro, a research-grade benchmark testing AI models' ability to handle ambiguity and make higher-order judgments in computational biology, covering genomics, quantitative biology, and translational medicine. It has 129 questions across 10 domains and 21 subfields; questions are synthetically constructed so the organizers know the full causal structure and directly simulate the data-generating process, enabling deterministic scoring of correctness. The strongest model, GPT-5.6 Sol, achieved a 28.7% pass rate at the highest reasoning level (31.5% in Pro mode), far above the sub-5% of earlier GPT-5; reviewers estimated each question would take a human expert roughly 20-40 hours.

## Practical use

Useful for understanding how to evaluate models' research taste (analysis-path choice, hypothesis revision, when results justify decisions) and how to build synthetic benchmarks that avoid common failure modes in multi-step biology tasks; the 10 open representative questions and case studies illustrate question format and failures, e.g., experts noting that most agents are insufficiently cautious about data anomalies like ancestor sample swaps.

## Evidence and limitations

Model results are as officially reported at blog publication, not current; the benchmark was developed and hardened using GPT models, and the blog itself notes possible bias against the GPT family, creating self-evaluation bias risk. The blog says the benchmark may saturate within a year at current progress and that AI agents remain far too unreliable to replace human experts; pass rates and comparisons to expert time and inference cost are self-reported, with no wet-lab or clinical validation involved.

[Source](https://openai.com/index/introducing-genebench-pro)
