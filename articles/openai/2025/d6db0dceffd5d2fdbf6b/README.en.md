# GDPval: Evaluating AI Performance on Real-World Economically Valuable Tasks

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/a04cca8451c486d871f8d2c6c57b8bc03b45daf1b5b0269146929bc8bf688dec.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-10-05

GDPval selects 44 occupations across nine industries using US industry value added, occupational pay and the share of digital tasks, and draws on professionals averaging 14 years of experience to construct 1,320 tasks that undergo automated screening and an average of five human reviews, with a curated 220-task subset of requests and reference files released publicly. Occupational experts blindly compare model and human deliverables: Claude Opus 4.1 performs best among models tested at the time, with 47.6% of deliverables rated better than or equal to human work and particular strength in visual layout, while GPT-5 is stronger in accuracy and instruction following; additional reasoning effort, richer context and improved agent execution workflows help, and measures such as prompting models to inspect rendered outputs increase the human-preference win rate by 5 percentage points. An experimental automated grader agrees with experts approximately 66% of the time, below the 71% agreement between experts; scenario estimates that include human review and rework after failures give speed and cost improvement ratios of 1.12 and 1.18 for one GPT-5 attempt followed by human remediation, indicating potential workflow benefits rather than evidence of actual enterprise productivity gains or job replacement.

## Practical use

The public tasks can support comparisons of model deliverable quality for documents, spreadsheets and presentations. Expert pairwise grading, analysis of formatting errors and review-cost models provide references for designing knowledge-work evaluations that require human acceptance.

## Evidence and limitations

Tasks mainly involve one-off digital deliverables with explicitly supplied context, excluding physical work, complex interpersonal collaboration and substantial tacit knowledge; models have different tool configurations, and output style may influence blinded judgments. Efficiency gains come from scenario calculations, human completion times include self-reported estimates, and catastrophic-error costs are excluded; automated grading has preference biases and is inapplicable to 12 of the 220 tasks.

[Source](https://arxiv.org/pdf/2510.04374)
