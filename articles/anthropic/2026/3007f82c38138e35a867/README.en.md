# How to Build Reliable AI Safety Evaluations

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-13

Drawing on Anthropic’s evaluation practices, the post recommends defining the safety behavior to measure, distinguishing observational from causal questions, and testing both compliance with harmful requests and over-refusal of benign requests. In its multi-turn evaluations, domain experts design scenarios, a separate model simulates users, and a grading model assesses the entire conversation against risk-specific rules, with any inappropriate turn counted as a failure. It emphasizes calibrating graders against human annotations, preregistering analysis plans, and reporting uncertainty; in an official example, two models had appropriate-response rates of 98% and 94%, but the difference was not statistically significant and therefore did not establish which model was better.

## Practical use

The post can guide safety evaluation design: use multi-turn scenarios to test escalating risks, check agreement between graders and human judgments, and record deployment configurations, classification results, and confidence intervals to support regression checks and reproducibility.

## Evidence and limitations

The recommendations primarily draw on Anthropic’s own practices and system card examples, rather than independent validation of every method’s effectiveness. Simulated users are simpler than real users, results depend on scenario coverage, graders, and runtime configurations, and observational score differences neither establish intervention effects nor demonstrate reduced real-world harm.

[Source](https://www.anthropic.com/research/building-strong-safety-evaluations)
