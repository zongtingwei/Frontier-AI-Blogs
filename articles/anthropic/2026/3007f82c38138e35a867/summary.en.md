---
article_id: 3007f82c38138e35a867
source_content_hash: 80a536f4d4e1b3fdcc71b3c16562dd1a60183f9eab71a32624ab02aae21a545c
source_summary_hash: 98fbb61ad7447ca0ac6d05d02316f36d68af49c99cbf12739f534b6cd12526b6
generated_at: '2026-11-16T06:35:04+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: A good eval also needs to measure both compliance with harmful requests
  and over-refusal of benign requests.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:38:10+00:00'
  input_hash: 2af1bbbc0231330ba80ddc9a0b31bf2a5c490d85cdb04fd800fd17a0b54fb5ea
---

# How to Build Reliable AI Safety Evaluations

Drawing on Anthropic’s evaluation practices, the post recommends defining the safety behavior to measure, distinguishing observational from causal questions, and testing both compliance with harmful requests and over-refusal of benign requests. In its multi-turn evaluations, domain experts design scenarios, a separate model simulates users, and a grading model assesses the entire conversation against risk-specific rules, with any inappropriate turn counted as a failure. It emphasizes calibrating graders against human annotations, preregistering analysis plans, and reporting uncertainty; in an official example, two models had appropriate-response rates of 98% and 94%, but the difference was not statistically significant and therefore did not establish which model was better.

## Practical use

The post can guide safety evaluation design: use multi-turn scenarios to test escalating risks, check agreement between graders and human judgments, and record deployment configurations, classification results, and confidence intervals to support regression checks and reproducibility.

## Evidence and limitations

The recommendations primarily draw on Anthropic’s own practices and system card examples, rather than independent validation of every method’s effectiveness. Simulated users are simpler than real users, results depend on scenario coverage, graders, and runtime configurations, and observational score differences neither establish intervention effects nor demonstrate reduced real-world harm.

[Source](https://www.anthropic.com/research/building-strong-safety-evaluations)
